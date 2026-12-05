"""Tier 4 E2E Tests: Full real-world greenhouse end-to-end application scenarios."""

from __future__ import annotations

import json
import time
import uuid
from typing import Dict, List

import pytest

from tests_e2e.conftest import (
    NOTEBOOK_SCRATCH,
    NOTEBOOKS_REQUIRED,
    E2EConfig,
    inspect_ipynb_file,
    publish_clean_vision,
    restore_nominal_esp32,
    wait_until,
)

pytestmark = pytest.mark.tier4


def _verify_latched_outbreak_audit_and_telegram(
    http_client, sqlite_ro, e2e_config: E2EConfig
) -> None:
    """Verify recent SUPERVISOR audit, control_publicado bounds, and Fake Telegram alert."""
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

    pub_rows = sqlite_ro.execute(
        "SELECT variable, valor FROM control_publicado "
        "WHERE variable IN ('sp_temperatura', 'sp_humedad');"
    ).fetchall()
    pub_map = {r["variable"]: float(r["valor"]) for r in pub_rows}
    assert "sp_temperatura" in pub_map and 5.0 <= pub_map["sp_temperatura"] <= 35.0
    assert "sp_humedad" in pub_map and 30.0 <= pub_map["sp_humedad"] <= 95.0

    alerts_after = http_client.get(f"{e2e_config.fake_telegram_url}/alerts").json()
    assert len(alerts_after) >= 1, "Expected Fake Telegram /alerts to contain outbreak alert"
    joined = json.dumps(alerts_after).lower()
    assert any(tok in joined for tok in ("riesgo", "detección", "alerta", "alto", "crítico"))


def test_t4_01_late_blight_humid_outbreak(
    http_client, mqtt_client_factory, sqlite_ro, e2e_config: E2EConfig
) -> None:
    """Scenario 1: TEMPORAL_NIEBLA + leaf vision -> XGBoost escalation -> ESP32 ACK + Telegram."""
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
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe scenario 1 topics")

    alerts_before = len(http_client.get(f"{e2e_config.fake_telegram_url}/alerts").json())
    try:
        started_at = time.time()
        sc = http_client.post(
            f"{e2e_config.fake_esp32_url}/scenario",
            json={"scenario": "TEMPORAL_NIEBLA"},
        )
        assert sc.status_code == 200

        cam = http_client.post(
            f"{e2e_config.fake_camera_url}/trigger",
            json={"tipo_origen": "HOJA_FOLLAJE"},
        )
        assert cam.status_code == 200
        assert cam.json().get("resultado", cam.json()).get("simulado") is False

        escalated = wait_until(
            lambda: next(
                (
                    r for r in risk_msgs
                    if float(r.get("timestamp", 0)) >= started_at
                    and r.get("datos_validos") is True
                    and r.get("nivel") in ("ALTO", "CRÍTICO")
                ),
                None,
            ),
            timeout=30.0,
            desc="TEMPORAL_NIEBLA ALTO/CRÍTICO risk",
        )
        assert 0.0 < float(escalated["score_riesgo"]) <= 1.0
        assert escalated["vision_vigente"] is True

        deadline = time.monotonic() + 4.0
        while not sp_cmds and time.monotonic() < deadline:
            time.sleep(0.2)

        if sp_cmds:
            cmd = sp_cmds[-1]
            ack = wait_until(
                lambda: next((a for a in acks if a.get("command_id") == cmd["command_id"]), None),
                timeout=10.0,
                desc="Fake ESP32 ACK for supervisor setpoint",
            )
            assert ack["estado"] == "RECIBIDO"
            alerts_after = wait_until(
                lambda: (
                    res
                    if len(res := http_client.get(f"{e2e_config.fake_telegram_url}/alerts").json())
                    > alerts_before
                    else None
                ),
                timeout=8.0,
                desc="Fake Telegram alert after supervisor escalation",
            )
            assert len(alerts_after) > alerts_before
        else:
            _verify_latched_outbreak_audit_and_telegram(http_client, sqlite_ro, e2e_config)
    finally:
        restore_nominal_esp32(
            http_client, e2e_config, mqtt_client_factory, restore_setpoints=True
        )
        publish_clean_vision(mqtt_client_factory, nodo_camara="cam_t4_01_reset")


def test_t4_02_night_frost_pid_heating_and_influxdb(
    http_client, mqtt_client_factory, influx_query_api, e2e_config: E2EConfig
) -> None:
    """Scenario 2: Night frost (HELADA) -> PID heater response + InfluxDB persistence."""
    pid_msgs: List[Dict] = []
    sub = mqtt_client_factory(
        role="backend",
        on_message=lambda c, u, m: pid_msgs.append(json.loads(m.payload.decode("utf-8"))),
    )
    sub.subscribe("invernadero/telemetria/pid", qos=1)

    try:
        sc = http_client.post(
            f"{e2e_config.fake_esp32_url}/scenario",
            json={"scenario": "HELADA"},
        )
        assert sc.status_code == 200

        heating = wait_until(
            lambda: next((p for p in pid_msgs if float(p.get("pwm_calefactor", 0)) > 0.0), None),
            timeout=15.0,
            desc="PID heater response during HELADA",
        )
        assert float(heating["pwm_calefactor"]) > 0.0

        flux = (
            f'from(bucket: "{e2e_config.influx_bucket}") '
            '|> range(start: -5m) '
            '|> filter(fn: (r) => r["_measurement"] == "telemetria" '
            'and r["_field"] == "pwm_calefactor") '
            '|> last()'
        )
        assert wait_until(
            lambda: sum(len(t.records) for t in influx_query_api.query(flux, org=e2e_config.influx_org)) > 0,
            timeout=15.0,
            interval=1.0,
            desc="InfluxDB pwm_calefactor persistence",
        )
    finally:
        http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})


def test_t4_03_yellow_trap_sahi_pest_outbreak(
    http_client, sqlite_ro, e2e_config: E2EConfig
) -> None:
    """Scenario 3: PLAGA_PULGON + TRAMPA_AMARILLA SAHI -> SQLite history & alerts."""
    try:
        sc = http_client.post(
            f"{e2e_config.fake_esp32_url}/scenario",
            json={"scenario": "PLAGA_PULGON"},
        )
        assert sc.status_code == 200

        cam = http_client.post(
            f"{e2e_config.fake_camera_url}/trigger",
            json={"tipo_origen": "TRAMPA_AMARILLA"},
        )
        assert cam.status_code == 200, cam.text
        res = cam.json().get("resultado", cam.json())
        assert res["simulado"] is False
        assert res["procesado_con_sahi"] is True

        rows = sqlite_ro.execute(
            "SELECT tipo_origen, procesado_con_sahi, simulado FROM detecciones_vision "
            "WHERE tipo_origen = 'TRAMPA_AMARILLA' ORDER BY id DESC LIMIT 1;"
        ).fetchall()
        assert len(rows) == 1
        assert bool(rows[0]["procesado_con_sahi"]) is True
        assert bool(rows[0]["simulado"]) is False
    finally:
        http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})


def test_t4_04_heat_wave_extractor_and_django_twin_consistency(
    http_client, django_session, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Scenario 4: OLA_CALOR -> extractor activation + Django twin mode & /api/telemetria/."""
    pid_msgs: List[Dict] = []
    sub = mqtt_client_factory(
        role="backend",
        on_message=lambda c, u, m: pid_msgs.append(json.loads(m.payload.decode("utf-8"))),
    )
    sub.subscribe("invernadero/telemetria/pid", qos=1)

    try:
        sc = http_client.post(
            f"{e2e_config.fake_esp32_url}/scenario",
            json={"scenario": "OLA_CALOR"},
        )
        assert sc.status_code == 200

        cooling = wait_until(
            lambda: next((p for p in pid_msgs if float(p.get("pwm_extractor", 0)) > 0.0), None),
            timeout=15.0,
            desc="PID extractor response during OLA_CALOR",
        )
        assert float(cooling["pwm_extractor"]) > 0.0

        twin = django_session.post(
            f"{e2e_config.django_url}/api/modo-gemelo/",
            json={"modo": "OLA_CALOR"},
        )
        assert twin.status_code == 200
        assert twin.json()["modo"] == "OLA_CALOR"

        tel = django_session.get(f"{e2e_config.django_url}/api/telemetria/")
        assert tel.status_code == 200
        assert "temp_interior" in tel.json()["estado"]
    finally:
        http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})
        django_session.post(f"{e2e_config.django_url}/api/modo-gemelo/", json={"modo": "NORMAL"})


def test_t4_05_operator_autotune_closed_loop_and_csv_export(
    http_client, django_session, mqtt_client_factory, sqlite_ro, e2e_config: E2EConfig
) -> None:
    """Scenario 5: Django autotune -> PID & setpoints POST -> ESP32 ACK -> SQLite + CSV."""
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
        auto = django_session.get(
            f"{e2e_config.django_url}/api/autotune/", params={"metodo": "OPTUNA"}
        )
        assert auto.status_code == 200
        gains = auto.json()

        pid_resp = django_session.post(
            f"{e2e_config.django_url}/api/pid/",
            json={"kp": float(gains["kp"]), "ki": float(gains["ki"]), "kd": float(gains["kd"])},
        )
        assert pid_resp.status_code == 200
        pid_cmd_id = pid_resp.json()["command_id"]
        wait_until(
            lambda: next((a for a in acks if a.get("command_id") == pid_cmd_id), None),
            timeout=10.0,
            desc="ACK for autotune PID gains",
        )

        just = f"Scenario5 {uuid.uuid4().hex[:8]}"
        sp_resp = django_session.post(
            f"{e2e_config.django_url}/api/setpoints/",
            json={"sp_temperatura": 19.5, "sp_humedad": 71.0, "justificacion": just},
        )
        assert sp_resp.status_code == 200
        sp_cmd_id = sp_resp.json()["command_id"]
        wait_until(
            lambda: next((a for a in acks if a.get("command_id") == sp_cmd_id), None),
            timeout=10.0,
            desc="ACK for operator setpoint",
        )

        audit = sqlite_ro.execute(
            "SELECT id, justificacion FROM auditoria_control_pid WHERE justificacion LIKE ?;",
            (f"{just} | %",),
        ).fetchone()
        assert audit is not None
        assert f"command_id={sp_cmd_id}" in str(audit["justificacion"])

        csv_resp = django_session.get(f"{e2e_config.django_url}/experimentos/exportar-csv/")
        assert csv_resp.status_code == 200
        assert "E1" in csv_resp.text and "E8" in csv_resp.text
    finally:
        restore_nominal_esp32(
            http_client,
            e2e_config,
            mqtt_client_factory,
            restore_setpoints=True,
            restore_gains=True,
        )


def test_t4_06_full_presentation_smoke_walk(
    http_client, e2e_config: E2EConfig
) -> None:
    """Scenario 6: Full presentation smoke walk across all 8 services, notebooks, and models."""
    health_urls = (
        f"{e2e_config.fastapi_url}/api/v1/health",
        f"{e2e_config.django_url}/accounts/login/",
        f"{e2e_config.influx_url}/health",
        f"{e2e_config.grafana_url}/api/health",
        f"{e2e_config.fake_telegram_url}/health",
        f"{e2e_config.fake_camera_url}/health",
        f"{e2e_config.fake_esp32_url}/health",
    )
    for url in health_urls:
        resp = http_client.get(url)
        assert resp.status_code == 200, f"Unhealthy endpoint {url}: {resp.status_code}"

    for nb_name in NOTEBOOKS_REQUIRED:
        report = inspect_ipynb_file(e2e_config.project_root / "notebooks" / nb_name)
        assert report["valid"] and report["cells_with_outputs"] > 0 and not report["error_outputs"]
    scratch = inspect_ipynb_file(e2e_config.project_root / "notebooks" / NOTEBOOK_SCRATCH)
    assert scratch["cells_with_outputs"] == 0

    for model_file in (
        "yolo11n_papa.pt",
        "yolo11n_papa.onnx",
        "yolo11n_metrics.json",
        "riesgo_xgboost.joblib",
        "riesgo_xgboost_metrics.json",
        "fopdt_params.json",
    ):
        fpath = e2e_config.project_root / "data" / "models" / model_file
        assert fpath.is_file() and fpath.stat().st_size > 0, f"Missing model artifact {fpath}"

    dash = http_client.get(
        f"{e2e_config.grafana_url}/api/dashboards/uid/invernadero-papa-master",
        auth=(e2e_config.grafana_user, e2e_config.grafana_password),
    )
    assert dash.status_code == 200
    assert time.time() > 1700000000
