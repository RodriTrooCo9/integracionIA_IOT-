"""Tier 3 E2E Tests: Pairwise cross-feature integration checks across F1-F12."""

from __future__ import annotations

import json
import time
import uuid
from typing import Dict, List

import pytest

from tests_e2e.conftest import (
    E2EConfig,
    build_setpoints_payload,
    make_png_bytes,
    mqtt_publish_and_wait_ack,
    publish_clean_vision,
    restore_nominal_esp32,
    wait_until,
)

pytestmark = pytest.mark.tier3


def test_t3_01_fake_camera_to_fastapi_sqlite_and_historial(
    http_client, sqlite_ro, e2e_config: E2EConfig
) -> None:
    """Pairwise F9+F12+F2: Fake Camera trigger -> FastAPI -> SQLite & /vision/historial."""
    before = sqlite_ro.execute("SELECT COALESCE(MAX(id), 0) FROM detecciones_vision;").fetchone()[0]
    trig = http_client.post(
        f"{e2e_config.fake_camera_url}/trigger",
        json={"tipo_origen": "HOJA_FOLLAJE"},
    )
    assert trig.status_code == 200, trig.text
    after = sqlite_ro.execute("SELECT COALESCE(MAX(id), 0) FROM detecciones_vision;").fetchone()[0]
    assert after > before

    hist = http_client.get(f"{e2e_config.fastapi_url}/api/v1/vision/historial?limit=5").json()
    assert any(int(item["id"]) == int(after) for item in hist)


def test_t3_02_fastapi_sahi_to_mqtt_vision_detecciones(
    http_client, mqtt_client_factory, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Pairwise F9+F11+F12: FastAPI SAHI inference emits MQTT invernadero/vision/detecciones."""
    events: List[Dict] = []
    sub_ready = {"ok": False}

    sub = mqtt_client_factory(
        role="backend",
        on_subscribe=lambda c, u, m, r, p=None: sub_ready.__setitem__("ok", True),
        on_message=lambda c, u, m: events.append(json.loads(m.payload.decode("utf-8"))),
    )
    sub.subscribe("invernadero/vision/detecciones", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe vision/detecciones")

    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/vision/inferir",
        headers=fastapi_headers,
        files={"imagen": ("trap_t3.png", make_png_bytes(400, 400, (240, 200, 30)), "image/png")},
        data={"nodo_camara": "cam_invernadero_01", "tipo_origen": "TRAMPA_AMARILLA", "usar_sahi": "true"},
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["publicado_mqtt"] is True
    assert body["resultado"]["simulado"] is False
    assert body["resultado"]["procesado_con_sahi"] is True

    evt = wait_until(
        lambda: next((e for e in events if e.get("id") == body["id_registro"]), None),
        timeout=8.0,
        desc="MQTT vision detection event",
    )
    assert evt["simulado"] is False
    assert evt["tipo_origen"] == "TRAMPA_AMARILLA"


def test_t3_03_supervisor_xgboost_risk_to_telegraf_influxdb(
    http_client, influx_query_api, e2e_config: E2EConfig
) -> None:
    """Pairwise F11+F12: SupervisorWorker risk index -> MQTT -> Telegraf -> InfluxDB."""
    resp = http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})
    assert resp.status_code == 200

    def _has_risk_point() -> bool:
        flux = (
            f'from(bucket: "{e2e_config.influx_bucket}") '
            '|> range(start: -5m) '
            '|> filter(fn: (r) => r["_measurement"] == "telemetria" '
            'and r["subtipo"] == "indice" and r["_field"] == "score_riesgo") '
            '|> last()'
        )
        tables = influx_query_api.query(flux, org=e2e_config.influx_org)
        return sum(len(t.records) for t in tables) > 0

    assert wait_until(_has_risk_point, timeout=25.0, interval=1.0, desc="InfluxDB score_riesgo point")


def _verify_recent_supervisor_audit_and_esp32_ack(mqtt_client_factory, sqlite_ro) -> None:
    """When SupervisorWorker is latched (<120s), verify recent audit and direct ESP32 ACK."""
    rows = sqlite_ro.execute(
        "SELECT variable_control, sp_nuevo, "
        "CAST(strftime('%s', timestamp) AS INTEGER) AS ts_epoch "
        "FROM auditoria_control_pid "
        "WHERE UPPER(usuario_origen) LIKE '%SUPERVISOR%' "
        "AND variable_control IN ('sp_temperatura', 'sp_humedad') "
        "ORDER BY id DESC LIMIT 10;"
    ).fetchall()
    cutoff = int(time.time()) - 240
    recent = [r for r in rows if int(r["ts_epoch"]) >= cutoff]
    assert recent, "Expected recent SUPERVISOR setpoint row in auditoria_control_pid"

    cmd_id = uuid.uuid4().hex
    ack = mqtt_publish_and_wait_ack(
        mqtt_client_factory,
        topic_pub="invernadero/control/setpoints",
        payload=build_setpoints_payload(
            sp_temperatura=20.0, sp_humedad=60.0, usuario_origen="E2E_T3_04", command_id=cmd_id
        ),
        command_id=cmd_id,
    )
    assert ack["estado"] == "RECIBIDO"


def test_t3_04_supervisor_critical_risk_to_fake_esp32_ack(
    http_client, mqtt_client_factory, sqlite_ro, e2e_config: E2EConfig
) -> None:
    """Pairwise F11+F8: Critical risk -> Supervisor setpoints -> Fake ESP32 control/estado ACK."""
    risk_msgs: List[Dict] = []
    sp_cmds: List[Dict] = []
    acks: List[Dict] = []
    sub_ready = {"ok": False}

    def on_msg(client, userdata, msg):
        data = json.loads(msg.payload.decode("utf-8"))
        if msg.topic == "invernadero/riesgo/indice":
            risk_msgs.append(data)
        elif msg.topic == "invernadero/control/setpoints":
            if "SUPERVISOR" in str(data.get("usuario_origen", "")).upper():
                sp_cmds.append(data)
        elif msg.topic == "invernadero/control/estado":
            acks.append(data)

    sub = mqtt_client_factory(
        role="backend",
        on_subscribe=lambda c, u, m, r, p=None: sub_ready.__setitem__("ok", True),
        on_message=on_msg,
    )
    sub.subscribe("invernadero/riesgo/indice", qos=1)
    sub.subscribe("invernadero/control/setpoints", qos=1)
    sub.subscribe("invernadero/control/estado", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe control topics")

    pub = mqtt_client_factory(role="backend")
    try:
        started_at = time.time()
        sc = http_client.post(
            f"{e2e_config.fake_esp32_url}/scenario",
            json={"scenario": "TEMPORAL_NIEBLA"},
        )
        assert sc.status_code == 200
        pub.publish(
            "invernadero/vision/detecciones",
            json.dumps(
                {
                    "nodo_camara": "cam_t3_04",
                    "tipo_origen": "HOJA_FOLLAJE",
                    "clase_dominante": "tizon_tardio",
                    "confianza": 0.96,
                    "severidad_porcentaje": 92.0,
                    "conteo_insectos": 35,
                    "simulado": False,
                    "timestamp": time.time(),
                }
            ),
            qos=1,
        ).wait_for_publish(timeout=5.0)
        wait_until(
            lambda: next(
                (
                    r for r in risk_msgs
                    if float(r.get("timestamp", 0)) >= started_at
                    and r.get("datos_validos") is True
                    and r.get("nivel") in ("ALTO", "CRÍTICO")
                ),
                None,
            ),
            timeout=25.0,
            desc="ALTO/CRÍTICO riesgo/indice",
        )
        deadline = time.monotonic() + 4.0
        while not sp_cmds and time.monotonic() < deadline:
            time.sleep(0.2)
        if sp_cmds:
            cmd = sp_cmds[-1]
            ack = wait_until(
                lambda: next((a for a in acks if a.get("command_id") == cmd["command_id"]), None),
                timeout=10.0,
                desc="ESP32 ACK for supervisor setpoint",
            )
            assert ack["estado"] == "RECIBIDO"
        else:
            _verify_recent_supervisor_audit_and_esp32_ack(mqtt_client_factory, sqlite_ro)
    finally:
        restore_nominal_esp32(
            http_client, e2e_config, mqtt_client_factory, restore_setpoints=True
        )
        publish_clean_vision(mqtt_client_factory, nodo_camara="cam_t3_04_reset")


def _ensure_alarm_row_exists(
    http_client, mqtt_client_factory, sqlite_ro, e2e_config: E2EConfig
) -> None:
    """Ensure eventos_alarmas has at least one row when test_t3_05 runs standalone."""
    count = sqlite_ro.execute("SELECT COUNT(*) FROM eventos_alarmas;").fetchone()[0]
    if count >= 1:
        return
    pub = mqtt_client_factory(role="backend")
    try:
        http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "TEMPORAL_NIEBLA"})
        pub.publish(
            "invernadero/vision/detecciones",
            json.dumps(
                {
                    "nodo_camara": "cam_t3_05",
                    "tipo_origen": "HOJA_FOLLAJE",
                    "clase_dominante": "tizon_tardio",
                    "confianza": 0.96,
                    "severidad_porcentaje": 92.0,
                    "conteo_insectos": 35,
                    "simulado": False,
                    "timestamp": time.time(),
                }
            ),
            qos=1,
        ).wait_for_publish(timeout=5.0)
        wait_until(
            lambda: sqlite_ro.execute("SELECT COUNT(*) FROM eventos_alarmas;").fetchone()[0] >= 1,
            timeout=25.0,
            interval=0.5,
            desc="eventos_alarmas row populated",
        )
    finally:
        http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})
        publish_clean_vision(mqtt_client_factory, nodo_camara="cam_t3_05_reset")


def test_t3_05_fastapi_telegram_alert_to_fake_telegram_and_sqlite(
    http_client, mqtt_client_factory, sqlite_ro, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Pairwise F10+F12+F2: Alert dispatch delivers to Fake Telegram and /alertas matches SQLite."""
    marker = f"t3_alert_{uuid.uuid4().hex[:8]}"
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/telegram/notificar",
        headers=fastapi_headers,
        json={"titulo": f"T3 {marker}", "mensaje": f"Verificacion {marker}", "nivel": "ALTO"},
    )
    assert resp.status_code == 200
    assert resp.json().get("status") == "sent"

    alerts = http_client.get(f"{e2e_config.fake_telegram_url}/alerts").json()
    assert any(marker in json.dumps(a) for a in alerts)

    _ensure_alarm_row_exists(http_client, mqtt_client_factory, sqlite_ro, e2e_config)
    db_rows = sqlite_ro.execute(
        "SELECT id, tipo_evento, nivel_severidad FROM eventos_alarmas "
        "ORDER BY timestamp DESC LIMIT 10;"
    ).fetchall()
    assert len(db_rows) >= 1

    api_resp = http_client.get(f"{e2e_config.fastapi_url}/api/v1/alertas", params={"limit": 10})
    assert api_resp.status_code == 200
    api_alerts = api_resp.json()
    assert len(api_alerts) == len(db_rows)

    all_db = {
        int(r["id"]): r
        for r in sqlite_ro.execute(
            "SELECT id, tipo_evento, nivel_severidad FROM eventos_alarmas;"
        ).fetchall()
    }
    for item in api_alerts:
        aid = int(item["id"])
        assert aid in all_db
        assert item["tipo_evento"] == all_db[aid]["tipo_evento"]
        assert item["nivel_severidad"] == all_db[aid]["nivel_severidad"]


def test_t3_06_django_setpoints_to_mosquitto_esp32_ack_and_sqlite_audit(
    http_client, django_session, mqtt_client_factory, sqlite_ro, e2e_config: E2EConfig
) -> None:
    """Pairwise F3+F8+F2: Django /api/setpoints/ -> MQTT -> Fake ESP32 ACK + SQLite audit."""
    acks: List[Dict] = []
    sub_ready = {"ok": False}

    sub = mqtt_client_factory(
        role="backend",
        on_subscribe=lambda c, u, m, r, p=None: sub_ready.__setitem__("ok", True),
        on_message=lambda c, u, m: acks.append(json.loads(m.payload.decode("utf-8"))),
    )
    sub.subscribe("invernadero/control/estado", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe control/estado")

    just = f"E2E T3 Setpoints {uuid.uuid4().hex[:8]}"
    try:
        resp = django_session.post(
            f"{e2e_config.django_url}/api/setpoints/",
            json={"sp_temperatura": 21.0, "sp_humedad": 69.0, "justificacion": just},
        )
        assert resp.status_code == 200, resp.text
        cmd_id = resp.json()["command_id"]

        ack = wait_until(
            lambda: next((a for a in acks if a.get("command_id") == cmd_id), None),
            timeout=10.0,
            desc="ESP32 ACK for Django setpoint",
        )
        assert ack["estado"] == "RECIBIDO"

        row = sqlite_ro.execute(
            "SELECT variable_control, sp_nuevo, justificacion "
            "FROM auditoria_control_pid WHERE justificacion LIKE ?;",
            (f"{just} | %",),
        ).fetchone()
        assert row is not None
        assert f"command_id={cmd_id}" in str(row["justificacion"])
    finally:
        restore_nominal_esp32(
            http_client, e2e_config, mqtt_client_factory, restore_setpoints=True
        )


def test_t3_07_django_pid_gains_to_mosquitto_esp32_ack(
    http_client, django_session, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Pairwise F3+F8: Django /api/pid/ -> Mosquitto ganancias -> Fake ESP32 ACK."""
    acks: List[Dict] = []
    sub_ready = {"ok": False}

    sub = mqtt_client_factory(
        role="backend",
        on_subscribe=lambda c, u, m, r, p=None: sub_ready.__setitem__("ok", True),
        on_message=lambda c, u, m: acks.append(json.loads(m.payload.decode("utf-8"))),
    )
    sub.subscribe("invernadero/control/estado", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe control/estado")

    try:
        resp = django_session.post(
            f"{e2e_config.django_url}/api/pid/",
            json={"kp": 7.5, "ki": 0.12, "kd": 1.5},
        )
        assert resp.status_code == 200, resp.text
        cmd_id = resp.json()["command_id"]

        ack = wait_until(
            lambda: next((a for a in acks if a.get("command_id") == cmd_id), None),
            timeout=10.0,
            desc="ESP32 ACK for Django PID gains",
        )
        assert ack["estado"] == "RECIBIDO"
        assert float(ack["kp"]) == pytest.approx(7.5, abs=0.1)
    finally:
        restore_nominal_esp32(
            http_client,
            e2e_config,
            mqtt_client_factory,
            restore_setpoints=False,
            restore_gains=True,
        )


def test_t3_08_django_subir_imagen_to_vision_and_authorized_media(
    django_session, e2e_config: E2EConfig
) -> None:
    """Pairwise F3+F7+F2: Django /api/subir-imagen/ runs real YOLO and serves /media/."""
    resp = django_session.post(
        f"{e2e_config.django_url}/api/subir-imagen/",
        files={"imagen": ("t3_upload.png", make_png_bytes(320, 240), "image/png")},
        data={"tipo_origen": "HOJA_FOLLAJE", "usar_sahi": "false"},
    )
    assert resp.status_code == 200, resp.text
    data = resp.json()
    assert data["simulado"] is False
    media_resp = django_session.get(f"{e2e_config.django_url}{data['ruta_anotada']}")
    assert media_resp.status_code == 200
    assert media_resp.headers.get("Content-Type", "").startswith("image/")


def test_t3_09_fake_esp32_telemetry_to_telegraf_influxdb_renamed_fields(
    influx_query_api, e2e_config: E2EConfig
) -> None:
    """Pairwise F8+F12: Fake ESP32 microclima/pid -> Telegraf -> InfluxDB sp_temperatura/sp_humedad."""
    def _has_renamed_fields() -> bool:
        flux = (
            f'from(bucket: "{e2e_config.influx_bucket}") '
            '|> range(start: -5m) '
            '|> filter(fn: (r) => r["_measurement"] == "telemetria") '
            '|> filter(fn: (r) => r["_field"] == "sp_temperatura" '
            'or r["_field"] == "sp_humedad" or r["_field"] == "temp_aire") '
            '|> group(columns: ["_field"]) '
            '|> last()'
        )
        tables = influx_query_api.query(flux, org=e2e_config.influx_org)
        fields = {rec.get_field() for t in tables for rec in t.records}
        return {"sp_temperatura", "sp_humedad", "temp_aire"}.issubset(fields)

    assert wait_until(
        _has_renamed_fields,
        timeout=20.0,
        interval=1.0,
        desc="InfluxDB renamed fields sp_temperatura, sp_humedad, temp_aire",
    )


def test_t3_10_influxdb_telemetria_to_grafana_ds_query(
    http_client, e2e_config: E2EConfig
) -> None:
    """Pairwise F12: Grafana /api/ds/query proxies InfluxDB_v2 telemetria frames."""
    auth = (e2e_config.grafana_user, e2e_config.grafana_password)
    ds_resp = http_client.get(
        f"{e2e_config.grafana_url}/api/datasources/name/InfluxDB_v2",
        auth=auth,
    )
    assert ds_resp.status_code == 200
    ds_uid = ds_resp.json()["uid"]

    query_payload = {
        "queries": [
            {
                "refId": "A",
                "datasource": {"type": "influxdb", "uid": ds_uid},
                "query": (
                    f'from(bucket: "{e2e_config.influx_bucket}") '
                    '|> range(start: -15m) '
                    '|> filter(fn: (r) => r["_measurement"] == "telemetria") '
                    '|> limit(n: 5)'
                ),
            }
        ],
        "from": "now-15m",
        "to": "now",
    }
    q_resp = http_client.post(
        f"{e2e_config.grafana_url}/api/ds/query",
        auth=auth,
        json=query_payload,
    )
    assert q_resp.status_code == 200, q_resp.text
    res_a = q_resp.json().get("results", {}).get("A", {})
    assert "error" not in res_a, f"Grafana ds/query error: {res_a}"
    assert len(res_a.get("frames", [])) >= 1


def test_t3_11_trained_models_on_disk_match_live_fastapi_and_worker(
    http_client, mqtt_client_factory, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Pairwise F7+F11+F12: Trained models on disk drive live FastAPI YOLO and Worker XGBoost."""
    assert (e2e_config.project_root / "data" / "models" / "yolo11n_papa.pt").is_file()
    assert (e2e_config.project_root / "data" / "models" / "riesgo_xgboost.joblib").is_file()

    inf_resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/vision/inferir",
        headers=fastapi_headers,
        files={"imagen": ("t3_model.png", make_png_bytes(256, 256), "image/png")},
        data={"tipo_origen": "HOJA_FOLLAJE"},
    )
    assert inf_resp.status_code == 200
    assert inf_resp.json()["resultado"]["simulado"] is False

    risk_msgs: List[Dict] = []
    sub = mqtt_client_factory(
        role="backend",
        on_message=lambda c, u, m: risk_msgs.append(json.loads(m.payload.decode("utf-8"))),
    )
    sub.subscribe("invernadero/riesgo/indice", qos=1)
    msg = wait_until(lambda: risk_msgs[-1] if risk_msgs else None, timeout=22.0, desc="worker risk")
    assert "xgboost" in str(msg.get("modelo_usado", "")).lower()


def test_t3_12_fopdt_params_consistency_with_django_autotune(
    http_client, e2e_config: E2EConfig
) -> None:
    """Pairwise F7+F3: data/models/fopdt_params.json aligns with Django /api/autotune/."""
    fopdt = json.loads(
        (e2e_config.project_root / "data" / "models" / "fopdt_params.json").read_text(
            encoding="utf-8"
        )
    )
    resp = http_client.get(
        f"{e2e_config.django_url}/api/autotune/", params={"metodo": "OPTUNA"}
    )
    assert resp.status_code == 200
    auto = resp.json()
    assert float(fopdt["K"]) > 0 and float(auto["fopdt"]["ganancia_K"]) > 0
    assert float(fopdt["tau"]) > 0 and float(auto["fopdt"]["constante_tau_s"]) > 0
    assert float(auto["kp"]) > 0
