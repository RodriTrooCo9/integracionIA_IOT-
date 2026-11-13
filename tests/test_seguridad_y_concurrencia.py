"""Pruebas de seguridad (hardening API/Django/Telegram), concurrencia y compatibilidad."""

import asyncio
import io
import json
import subprocess
import sys
import threading
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import cv2
import joblib
import numpy as np
import pytest
from django.test import Client as DjangoClient
from fastapi.testclient import TestClient
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

from scripts import simulador_esp32_mqtt as sim_mqtt
from server.app.core.config import settings
from server.app.main import app
from server.app.services.database import DatabaseService
from server.app.services.telegram_bot import TelegramService
from server.app.worker import SupervisorWorker

ROOT = Path(__file__).resolve().parent.parent
api_client = TestClient(app)


def _jpeg_bytes(width: int = 32, height: int = 32) -> bytes:
    img = np.full((height, width, 3), (34, 139, 34), dtype=np.uint8)
    ok, encoded = cv2.imencode(".jpg", img)
    assert ok
    return encoded.tobytes()


# ------------------------------------------------------------------------------
# 1. Hardening FastAPI
# ------------------------------------------------------------------------------
def test_fastapi_lfi_ruta_foto_bloqueada_403():
    """ruta_foto fuera de data/ o UPLOAD_DIR debe responder 403 Forbidden."""
    for bad_path in ("/etc/passwd", "../../../etc/shadow", str(ROOT / "server" / "app" / "main.py")):
        resp = api_client.post(
            "/api/v1/telegram/notificar",
            json={"titulo": "Test LFI", "mensaje": "Prueba", "nivel": "ALTO", "ruta_foto": bad_path},
        )
        assert resp.status_code == 403, f"Se esperaba 403 para {bad_path}, obtuvo {resp.status_code}"


def test_fastapi_ruta_foto_permitida_en_upload_dir_200():
    """ruta_foto válida dentro de UPLOAD_DIR es aceptada."""
    upload_dir = Path(settings.UPLOAD_DIR)
    upload_dir.mkdir(parents=True, exist_ok=True)
    foto = upload_dir / "permitida_qa.jpg"
    foto.write_bytes(_jpeg_bytes())
    try:
        resp = api_client.post(
            "/api/v1/telegram/notificar",
            json={"titulo": "Test OK", "mensaje": "Prueba", "nivel": "BAJO", "ruta_foto": str(foto)},
        )
        assert resp.status_code == 200
        assert resp.json()["status"] == "ok"
    finally:
        foto.unlink(missing_ok=True)


def test_fastapi_upload_no_imagen_rechazado_400():
    """Archivos que no son imagen válida (extensión o magic bytes) devuelven 400."""
    cases = [
        ("script.txt", b"#!/bin/sh\necho pwned", "text/plain"),
        ("falsa.jpg", b"not-a-real-jpeg-header-payload", "image/jpeg"),
    ]
    for fname, payload, mime in cases:
        resp = api_client.post(
            "/api/v1/vision/inferir",
            files={"imagen": (fname, io.BytesIO(payload), mime)},
            data={"nodo_camara": "cam_sec", "tipo_origen": "HOJA_FOLLAJE"},
        )
        assert resp.status_code == 400


def test_fastapi_upload_excede_max_upload_mb_413(monkeypatch):
    """Archivos por encima de MAX_UPLOAD_MB devuelven 413 Payload Too Large."""
    monkeypatch.setattr(settings, "MAX_UPLOAD_MB", 0.001)  # ~1 KB
    oversized = b"\xff\xd8\xff\xe0" + (b"\x00" * 4096)
    resp = api_client.post(
        "/api/v1/vision/inferir",
        files={"imagen": ("grande.jpg", io.BytesIO(oversized), "image/jpeg")},
        data={"nodo_camara": "cam_sec", "tipo_origen": "HOJA_FOLLAJE"},
    )
    assert resp.status_code == 413


def test_fastapi_api_auth_token_opt_in(monkeypatch):
    """Cuando API_AUTH_TOKEN está configurado exige token en endpoints protegidos pero deja /health abierto."""
    monkeypatch.setattr(settings, "API_AUTH_TOKEN", "qa-super-secret-token")

    health_resp = api_client.get("/api/v1/health")
    assert health_resp.status_code == 200

    unauth = api_client.get("/api/v1/vision/modelos")
    assert unauth.status_code == 401

    wrong = api_client.get("/api/v1/alertas", headers={"Authorization": "Bearer wrong-token"})
    assert wrong.status_code == 401

    ok_bearer = api_client.get(
        "/api/v1/vision/modelos",
        headers={"Authorization": "Bearer qa-super-secret-token"},
    )
    assert ok_bearer.status_code == 200

    ok_xkey = api_client.post(
        "/api/v1/control/setpoints",
        headers={"X-API-Key": "qa-super-secret-token"},
        json={"sp_temperatura": 19.0, "sp_humedad": 70.0},
    )
    assert ok_xkey.status_code == 200


# ------------------------------------------------------------------------------
# 2. Hardening Django & Telegram
# ------------------------------------------------------------------------------
def test_django_pid_negativo_y_nan_rechazados_400():
    """Django /api/pid/ rechaza ganancias negativas, NaN e Infinity con HTTP 400."""
    dj = DjangoClient()
    for body in (
        json.dumps({"kp": -0.5, "ki": 0.1, "kd": 1.0}),
        json.dumps({"kp": 10.0, "ki": -0.01, "kd": 1.0}),
        '{"kp": NaN, "ki": 0.1, "kd": 1.0}',
        '{"kp": 10.0, "ki": Infinity, "kd": 1.0}',
    ):
        resp = dj.post("/api/pid/", data=body, content_type="application/json")
        assert resp.status_code == 400

    resp_sp = dj.post(
        "/api/setpoints/",
        data='{"sp_temperatura": NaN, "sp_humedad": 75.0}',
        content_type="application/json",
    )
    assert resp_sp.status_code == 400


def test_django_auth_token_opt_in(monkeypatch):
    """Django POST mutantes validan API_AUTH_TOKEN cuando está configurado."""
    monkeypatch.setenv("API_AUTH_TOKEN", "dj-token-2026")
    dj = DjangoClient()

    assert dj.get("/api/telemetria/").status_code == 200
    assert dj.post("/api/pid/", data=json.dumps({"kp": 5.0, "ki": 0.1, "kd": 0.5}),
                   content_type="application/json").status_code == 401
    assert dj.post("/api/pid/", data=json.dumps({"kp": 5.0, "ki": 0.1, "kd": 0.5}),
                   content_type="application/json", HTTP_X_API_KEY="dj-token-2026").status_code == 200


def test_telegram_esta_configurado_token_con_palabra_token():
    """Tokens reales que contienen la subcadena 'token' son válidos; placeholders no."""
    real = TelegramService(token="7123456:AAH_real_token_secret_99", chat_id="123456789")
    assert real.esta_configurado is True

    for placeholder in (
        "",
        "tu_token_de_bot_aqui",
        "your_token_here",
        "changeme",
        "placeholder_123",
        "<TELEGRAM_TOKEN>",
        "none",
    ):
        svc = TelegramService(token=placeholder, chat_id="123456789")
        assert svc.esta_configurado is False

    bad_chat = TelegramService(token="7123456:AAH_real_token_secret_99", chat_id="tu_chat_id_aqui")
    assert bad_chat.esta_configurado is False


# ------------------------------------------------------------------------------
# 3. Worker: Thread-safety, Dual-Publish MQTT y WORKER_USE_XGBOOST opt-in
# ------------------------------------------------------------------------------
def test_worker_thread_safe_bajo_concurrencia():
    """Lecturas y escrituras concurrentes en SupervisorWorker no lanzan excepciones ni corrompen estado."""
    worker = SupervisorWorker(use_xgboost=False)
    errors = []
    scores = []

    def writer(tid: int):
        try:
            for i in range(60):
                clima_msg = SimpleNamespace(
                    topic=settings.TOPIC_TELEMETRIA_CLIMA,
                    payload=json.dumps({
                        "nodo_id": f"esp32_{tid}",
                        "temp_aire": 15.0 + (i % 5),
                        "hum_aire": 70.0 + (i % 25),
                        "vpd_kpa": 0.4 + (i % 4) * 0.1,
                        "lwh_continuo_horas": float(i % 14),
                    }).encode("utf-8"),
                )
                worker._on_message(None, None, clima_msg)
                vis_msg = SimpleNamespace(
                    topic=settings.TOPIC_VISION_DETECCIONES,
                    payload=json.dumps({
                        "severidad_porcentaje": float((i * 2) % 30),
                        "conteo_insectos": i % 10,
                    }).encode("utf-8"),
                )
                worker._on_message(None, None, vis_msg)
        except Exception as exc:
            errors.append(exc)

    def reader():
        try:
            for _ in range(80):
                score, nivel, sp_t, sp_h, _ = worker.calcular_fusion_multimodal()
                assert 0.0 <= score <= 1.0
                assert nivel in {"BAJO", "MEDIO", "ALTO", "CRÍTICO"}
                assert 5.0 <= sp_t <= 35.0
                assert 30.0 <= sp_h <= 95.0
                scores.append(score)
        except Exception as exc:
            errors.append(exc)

    threads = [threading.Thread(target=writer, args=(idx,)) for idx in range(4)]
    threads += [threading.Thread(target=reader) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=10.0)

    assert not errors
    assert len(scores) == 320
    assert len(worker.buffer_clima) <= 48


def test_worker_dual_publish_mqtt_compat_esp32(monkeypatch):
    """Dual-publish envía al tópico legacy invernadero/control/setpoint solo cuando está habilitado."""
    worker = SupervisorWorker(use_xgboost=False)
    published = []
    monkeypatch.setattr(
        worker.client,
        "publish",
        lambda topic, payload, qos=1, retain=True: published.append((topic, json.loads(payload))),
    )

    monkeypatch.delenv("MQTT_COMPAT_ESP32_LEGACY", raising=False)
    monkeypatch.setattr(settings, "MQTT_COMPAT_ESP32_LEGACY", False)
    worker._publicar_setpoints_mqtt(19.5, 65.0)
    assert [t for t, _ in published] == [settings.TOPIC_CONTROL_SETPOINTS]

    published.clear()
    monkeypatch.setenv("MQTT_COMPAT_ESP32_LEGACY", "true")
    worker._publicar_setpoints_mqtt(20.0, 60.0)
    topics = [t for t, _ in published]
    assert topics == [settings.TOPIC_CONTROL_SETPOINTS, "invernadero/control/setpoint"]
    assert published[1][1]["sp_temp"] == 20.0
    assert published[1][1]["sp_hum"] == 60.0


def test_worker_use_xgboost_opt_in(tmp_path, monkeypatch):
    """WORKER_USE_XGBOOST=true carga bundle calibrado y lo usa en calcular_fusion_multimodal."""
    rng = np.random.default_rng(42)
    X_syn = rng.normal(size=(40, 24))
    y_syn = (X_syn[:, 0] > 0).astype(int)
    scaler = StandardScaler().fit(X_syn)
    clf = LogisticRegression(random_state=42).fit(scaler.transform(X_syn), y_syn)
    iso = IsotonicRegression(out_of_bounds="clip").fit(clf.predict_proba(scaler.transform(X_syn))[:, 1], y_syn)

    bundle_path = tmp_path / "xgb_worker_bundle.joblib"
    joblib.dump({"xgb_base": clf, "iso_xgb": iso, "scaler": scaler}, bundle_path)

    monkeypatch.setenv("WORKER_USE_XGBOOST", "true")
    monkeypatch.setenv("RIESGO_MODEL_PATH", str(bundle_path))
    worker = SupervisorWorker()
    assert worker.use_xgboost is True
    assert worker._xgb_bundle is not None

    for idx in range(12):
        worker.buffer_clima.append({
            "temp_in": 17.5 + idx * 0.1,
            "hum_in": 82.0,
            "vpd_kpa": 0.45,
            "lwh": 4.0,
        })
    p_xgb = worker._predecir_p_clima_xgboost(list(worker.buffer_clima))
    assert p_xgb is not None
    assert 0.0 <= p_xgb <= 1.0

    score, _, _, _, _ = worker.calcular_fusion_multimodal()
    assert 0.0 <= score <= 1.0

    # Si no existe el archivo de modelo, cae de forma segura a la heurística
    monkeypatch.setenv("RIESGO_MODEL_PATH", str(tmp_path / "inexistente.joblib"))
    fallback_worker = SupervisorWorker()
    assert fallback_worker.use_xgboost is True
    assert fallback_worker._xgb_bundle is None


# ------------------------------------------------------------------------------
# 4. SQLite WAL + busy_timeout=5000 bajo concurrencia
# ------------------------------------------------------------------------------
@pytest.mark.asyncio
async def test_database_wal_busy_timeout_bajo_concurrencia(tmp_path):
    """DatabaseService activa WAL, busy_timeout=5000 y soporta escrituras/lecturas concurrentes."""
    db_path = tmp_path / "concurrent_wal.db"
    db = DatabaseService(db_path=str(db_path))
    await db.init_db()

    async with db.get_connection() as conn:
        jm = (await (await conn.execute("PRAGMA journal_mode;")).fetchone())[0]
        bt = (await (await conn.execute("PRAGMA busy_timeout;")).fetchone())[0]
        fk = (await (await conn.execute("PRAGMA foreign_keys;")).fetchone())[0]
    assert str(jm).lower() == "wal"
    assert int(bt) == 5000
    assert int(fk) == 1

    async def write_task(idx: int):
        await db.registrar_deteccion(
            nodo_camara=f"cam_{idx % 3}",
            tipo_origen="HOJA_FOLLAJE",
            ruta_original=f"/tmp/orig_{idx}.jpg",
            ruta_anotada=f"/tmp/annot_{idx}.jpg",
            clase_detectada="hoja_sana",
            confianza=0.95,
            bbox_json="[]",
            conteo_insectos=0,
            severidad_porcentaje=0.0,
            tiempo_inferencia_ms=5.0,
        )
        await db.registrar_auditoria_setpoint(
            variable_control="TEMPERATURA_Y_HUMEDAD",
            sp_anterior=18.0,
            sp_nuevo=18.0 + (idx % 3) * 0.5,
            justificacion=f"concurrent_{idx}",
        )
        return await db.obtener_ultimas_detecciones(limit=5)

    results = await asyncio.gather(*(write_task(i) for i in range(20)))
    assert len(results) == 20
    det_total = await db.obtener_ultimas_detecciones(limit=50)
    assert len(det_total) == 20


# ------------------------------------------------------------------------------
# 5. Simulador ESP32 MQTT (--dry-run y firma v2 on_connect)
# ------------------------------------------------------------------------------
def test_simulador_esp32_dry_run_y_on_connect_v2(monkeypatch):
    """simulador_esp32_mqtt --dry-run ejecuta sin broker y on_connect acepta firma v2."""
    proc = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "simulador_esp32_mqtt.py"),
            "--dry-run",
            "--scale-nodos", "2",
            "--max-steps", "2",
            "--interval", "0.01",
        ],
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert "2 nodo(s)" in proc.stdout

    mock_client = MagicMock()
    monkeypatch.setattr(sim_mqtt, "_COMPAT_ESP32", True)
    sim_mqtt.on_connect(mock_client, None, {}, 0, None)
    subscribed = [call.args[0] for call in mock_client.subscribe.call_args_list]
    assert sim_mqtt.TOPIC_CONTROL_SP in subscribed
    assert sim_mqtt.TOPIC_CONTROL_MODO in subscribed
    assert sim_mqtt.TOPIC_CONTROL_SP_LEGACY in subscribed
    assert sim_mqtt.TOPIC_CONTROL_GANANCIAS_LEGACY in subscribed

    # También acepta ReasonCode de paho-mqtt 2.x (objeto con atributo is_failure)
    mock_client_rc = MagicMock()
    reason_ok = SimpleNamespace(is_failure=False)
    sim_mqtt.on_connect(mock_client_rc, None, {}, reason_ok, None)
    assert mock_client_rc.subscribe.called
