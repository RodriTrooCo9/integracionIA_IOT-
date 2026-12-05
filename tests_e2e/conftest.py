"""Self-contained opaque-box fixtures and helpers for IOT-v1 E2E tests."""

from __future__ import annotations

import io
import json
import os
import re
import sqlite3
import subprocess
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Tuple

import httpx
import paho.mqtt.client as mqtt
import pytest
from dotenv import dotenv_values
from PIL import Image

CLASES_PAPA: Dict[int, str] = {
    0: "tizon_tardio",
    1: "tizon_temprano",
    2: "hoja_sana",
    3: "mosca_minadora",
    4: "pulgon",
    5: "polilla_papa",
}

VALID_SCENARIOS = ("NORMAL", "HELADA", "TEMPORAL_NIEBLA", "OLA_CALOR", "PLAGA_PULGON")
VALID_RISK_LEVELS = ("SIN_DATOS", "BAJO", "MEDIO", "ALTO", "CRÍTICO")
NOTEBOOKS_REQUIRED = (
    "01_identificacion_pid_fopdt.ipynb",
    "02_curaduria_dataset_vision.ipynb",
    "03_entrenamiento_comparativa_yolo.ipynb",
    "04_modelo_riesgo_fusion_decision.ipynb",
)
NOTEBOOK_SCRATCH = "00_scratch_pruebas.ipynb"

CORE_SQLITE_TABLES = (
    "nodos_sensores",
    "detecciones_vision",
    "eventos_alarmas",
    "auditoria_control_pid",
    "experimentos_ensayos",
    "seed_fixtures",
    "control_publicado",
)


def pytest_configure(config: pytest.Config) -> None:
    """Register E2E markers even when pytest loads root pytest.ini."""
    markers = (
        "tier1: Tier 1 isolated feature happy-path checks (F1-F12)",
        "tier2: Tier 2 boundary, negative, and error-handling checks (F1-F12)",
        "tier3: Tier 3 pairwise cross-feature integration checks",
        "tier4: Tier 4 full real-world greenhouse end-to-end scenarios",
        "selfcheck: Offline contract, helper, and suite-coverage self-checks",
    )
    for marker in markers:
        config.addinivalue_line("markers", marker)


def _resolve_sqlite_path(raw_path: str, project_root: Path) -> Path:
    if raw_path.startswith("/workspace/"):
        rel = raw_path[len("/workspace/"):]
        return (project_root / rel).resolve()
    candidate = Path(raw_path)
    if candidate.is_absolute():
        return candidate
    return (project_root / candidate).resolve()


@dataclass(frozen=True)
class E2EConfig:
    """Dynamic runtime configuration merged from .env and os.environ."""

    project_root: Path
    fastapi_url: str
    django_url: str
    grafana_url: str
    influx_url: str
    fake_telegram_url: str
    fake_camera_url: str
    fake_esp32_url: str
    mqtt_host: str
    mqtt_port: int
    esp32_mqtt_user: str
    esp32_mqtt_password: str
    backend_mqtt_user: str
    backend_mqtt_password: str
    telegraf_mqtt_user: str
    telegraf_mqtt_password: str
    api_key: str
    influx_token: str
    influx_org: str
    influx_bucket: str
    grafana_user: str
    grafana_password: str
    django_user: str
    django_password: str
    telegram_bot_token: str
    telegram_chat_id: str
    telegram_api_base_url: str
    sqlite_db_path: Path
    ml_image: str = ""


def load_e2e_config(
    env_path: Optional[Path] = None,
    env_overrides: Optional[Mapping[str, str]] = None,
) -> E2EConfig:
    """Load E2E config from .env with non-empty os.environ and explicit overrides precedence."""
    project_root = Path(__file__).resolve().parent.parent
    target_env = env_path if env_path is not None else (project_root / ".env")
    file_vals: Dict[str, str] = {}
    if target_env.exists():
        file_vals = {
            k: v for k, v in dotenv_values(target_env).items() if v is not None
        }

    merged: Dict[str, str] = dict(file_vals)
    for key, val in os.environ.items():
        if val != "":
            merged[key] = val
    if env_overrides:
        merged.update(env_overrides)

    def get(key: str, default: str = "") -> str:
        val = merged.get(key)
        return default if val is None or val == "" else val

    grafana_port = get("GRAFANA_PORT", "3000")
    influx_port = get("INFLUXDB_PORT", "8086")
    raw_sqlite = get("SQLITE_DB_PATH", "data/invernadero_relacional.db")

    return E2EConfig(
        project_root=project_root,
        fastapi_url=get("E2E_FASTAPI_URL", "http://localhost:8000").rstrip("/"),
        django_url=get("E2E_DJANGO_URL", "http://localhost:8080").rstrip("/"),
        grafana_url=get("E2E_GRAFANA_URL", f"http://localhost:{grafana_port}").rstrip("/"),
        influx_url=get("E2E_INFLUX_URL", f"http://localhost:{influx_port}").rstrip("/"),
        fake_telegram_url=get("E2E_FAKE_TELEGRAM_URL", "http://localhost:8090").rstrip("/"),
        fake_camera_url=get("E2E_FAKE_CAMERA_URL", "http://localhost:8091").rstrip("/"),
        fake_esp32_url=get("E2E_FAKE_ESP32_URL", "http://localhost:8092").rstrip("/"),
        mqtt_host=get("MQTT_BROKER_HOST", "localhost"),
        mqtt_port=int(get("MQTT_BROKER_PORT", "1883")),
        esp32_mqtt_user=get("ESP32_MQTT_USERNAME", "esp32_nodo"),
        esp32_mqtt_password=get("ESP32_MQTT_PASSWORD", ""),
        backend_mqtt_user=get("BACKEND_MQTT_USERNAME", get("MQTT_USERNAME", "fastapi_server")),
        backend_mqtt_password=get("BACKEND_MQTT_PASSWORD", get("MQTT_PASSWORD", "")),
        telegraf_mqtt_user=get("TELEGRAF_MQTT_USERNAME", "telegraf_worker"),
        telegraf_mqtt_password=get("TELEGRAF_MQTT_PASSWORD", ""),
        api_key=merged.get("API_KEY", ""),
        influx_token=get("INFLUXDB_TOKEN", ""),
        influx_org=get("INFLUXDB_ORG", "agri_iot_tesis"),
        influx_bucket=get("INFLUXDB_BUCKET", "invernadero_data"),
        grafana_user=get("GRAFANA_ADMIN_USER", "admin"),
        grafana_password=get("GRAFANA_ADMIN_PASSWORD", ""),
        django_user=get("E2E_DJANGO_USER", "operador_iot"),
        django_password=get(
            "E2E_DJANGO_PASS",
            get("E2E_DJANGO_PASSWORD", get("DJANGO_OPERATOR_PASSWORD", "OperadorPapa2026!")),
        ),
        telegram_bot_token=merged.get("TELEGRAM_BOT_TOKEN", ""),
        telegram_chat_id=merged.get("TELEGRAM_CHAT_ID", ""),
        telegram_api_base_url=get("TELEGRAM_API_BASE_URL", "http://localhost:8090").rstrip("/"),
        sqlite_db_path=_resolve_sqlite_path(raw_sqlite, project_root),
        ml_image=get("E2E_ML_IMAGE", ""),
    )


def wait_until(
    predicate: Callable[[], Any],
    timeout: float = 15.0,
    interval: float = 0.25,
    desc: str = "condition",
) -> Any:
    """Poll predicate until truthy or raise AssertionError on timeout."""
    deadline = time.monotonic() + timeout
    last_exc: Optional[Exception] = None
    while time.monotonic() < deadline:
        try:
            result = predicate()
            if result:
                return result
        except Exception as exc:  # pragma: no cover - diagnostic capture
            last_exc = exc
        time.sleep(interval)
    detail = f" (last error: {last_exc})" if last_exc else ""
    raise AssertionError(f"Timeout waiting {timeout}s for {desc}{detail}")


def make_png_bytes(
    width: int = 320,
    height: int = 240,
    color: Tuple[int, int, int] = (45, 135, 55),
    lesion_patch: bool = True,
) -> bytes:
    """Generate an in-memory valid PNG image using Pillow."""
    img = Image.new("RGB", (width, height), color)
    if lesion_patch and width >= 40 and height >= 40:
        for x in range(width // 4, width // 2):
            for y in range(height // 4, height // 2):
                img.putpixel((x, y), (110, 65, 35))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def make_jpeg_bytes(
    width: int = 320,
    height: int = 240,
    color: Tuple[int, int, int] = (235, 200, 40),
    spots: bool = True,
) -> bytes:
    """Generate an in-memory valid JPEG image using Pillow."""
    img = Image.new("RGB", (width, height), color)
    if spots and width >= 40 and height >= 40:
        for dx in range(20, 32):
            for dy in range(20, 32):
                img.putpixel((dx, dy), (30, 30, 30))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=90)
    return buf.getvalue()


def build_setpoints_payload(
    sp_temperatura: float = 20.0,
    sp_humedad: float = 70.0,
    usuario_origen: str = "E2E_TEST",
    command_id: Optional[str] = None,
    timestamp: Optional[float] = None,
    expires_at: Optional[int] = None,
    ttl: int = 120,
) -> Dict[str, Any]:
    """Build MQTT setpoints payload matching firmware & FastAPI contract."""
    now = time.time() if timestamp is None else timestamp
    return {
        "sp_temperatura": sp_temperatura,
        "sp_humedad": sp_humedad,
        "usuario_origen": usuario_origen,
        "command_id": command_id or uuid.uuid4().hex,
        "timestamp": now,
        "expires_at": int(now) + ttl if expires_at is None else expires_at,
    }


def build_ganancias_payload(
    kp: float = 6.0,
    ki: float = 0.08,
    kd: float = 1.2,
    usuario_origen: str = "E2E_TEST",
    command_id: Optional[str] = None,
    timestamp: Optional[float] = None,
    expires_at: Optional[int] = None,
    ttl: int = 120,
) -> Dict[str, Any]:
    """Build MQTT PID gains payload matching firmware & Django contract."""
    now = time.time() if timestamp is None else timestamp
    return {
        "kp": kp,
        "ki": ki,
        "kd": kd,
        "usuario_origen": usuario_origen,
        "command_id": command_id or uuid.uuid4().hex,
        "timestamp": now,
        "expires_at": int(now) + ttl if expires_at is None else expires_at,
    }


def build_modo_payload(
    modo: str = "AUTO",
    command_id: Optional[str] = None,
    timestamp: Optional[float] = None,
    expires_at: Optional[int] = None,
    ttl: int = 120,
) -> Dict[str, Any]:
    """Build MQTT control mode payload matching firmware contract."""
    now = time.time() if timestamp is None else timestamp
    return {
        "modo": modo,
        "command_id": command_id or uuid.uuid4().hex,
        "timestamp": now,
        "expires_at": int(now) + ttl if expires_at is None else expires_at,
    }


def build_microclima_payload(
    nodo_id: str = "esp32_e2e_test",
    zona: str = "zona_a",
    timestamp: Optional[float] = None,
    temp_aire: float = 19.2,
    hum_aire: float = 74.0,
    temp_suelo: float = 16.5,
    hum_suelo: float = 65.0,
    luz_lux: float = 18500.0,
    co2_ppm: float = 420.0,
    vpd_kpa: float = 0.58,
    punto_rocio: float = 14.4,
    sensores_ok: bool = True,
) -> Dict[str, Any]:
    """Build MQTT microclima payload matching PROJECT.md and SupervisorWorker."""
    return {
        "nodo_id": nodo_id,
        "zona": zona,
        "timestamp": time.time() if timestamp is None else timestamp,
        "temp_aire": temp_aire,
        "hum_aire": hum_aire,
        "temp_suelo": temp_suelo,
        "hum_suelo": hum_suelo,
        "luz_lux": luz_lux,
        "co2_ppm": co2_ppm,
        "vpd_kpa": vpd_kpa,
        "punto_rocio": punto_rocio,
        "sensores_ok": sensores_ok,
    }


def inspect_ipynb_dict(nb: Mapping[str, Any]) -> Dict[str, Any]:
    """Inspect a parsed nbformat JSON dict for execution outputs and errors."""
    cells = nb.get("cells")
    if not isinstance(cells, list) or "nbformat" not in nb:
        return {
            "valid": False,
            "cell_count": 0,
            "code_cells": 0,
            "cells_with_outputs": 0,
            "executed_code_cells": 0,
            "error_outputs": ["Invalid nbformat structure"],
        }

    code_cells = 0
    cells_with_outputs = 0
    executed_code_cells = 0
    error_outputs: List[str] = []

    for idx, cell in enumerate(cells):
        if not isinstance(cell, Mapping) or cell.get("cell_type") != "code":
            continue
        code_cells += 1
        if cell.get("execution_count") is not None:
            executed_code_cells += 1
        outputs = cell.get("outputs") or []
        if outputs:
            cells_with_outputs += 1
        for out in outputs:
            if not isinstance(out, Mapping):
                continue
            if out.get("output_type") == "error":
                ename = out.get("ename", "Error")
                evalue = out.get("evalue", "")
                error_outputs.append(f"cell[{idx}] {ename}: {evalue}")
            elif out.get("output_type") == "stream" and out.get("name") == "stderr":
                text = "".join(out.get("text", []))
                if "Traceback (most recent call last)" in text:
                    error_outputs.append(f"cell[{idx}] stderr traceback: {text[:160]}")

    return {
        "valid": True,
        "cell_count": len(cells),
        "code_cells": code_cells,
        "cells_with_outputs": cells_with_outputs,
        "executed_code_cells": executed_code_cells,
        "error_outputs": error_outputs,
    }


def inspect_ipynb_file(path: Path) -> Dict[str, Any]:
    """Read and inspect an .ipynb file as JSON."""
    raw = json.loads(path.read_text(encoding="utf-8"))
    return inspect_ipynb_dict(raw)


def validate_yolo_classes(
    names_obj: Any,
    expected: Mapping[int, str] = CLASES_PAPA,
) -> bool:
    """Verify YOLO class mapping matches CLASES_PAPA regardless of int/str keys or list."""
    if isinstance(names_obj, list):
        normalized = {idx: str(name) for idx, name in enumerate(names_obj)}
    elif isinstance(names_obj, Mapping):
        try:
            normalized = {int(k): str(v) for k, v in names_obj.items()}
        except (TypeError, ValueError):
            return False
    else:
        return False
    return normalized == dict(expected)


def extract_csrf_token(html_text: str) -> Optional[str]:
    """Extract csrfmiddlewaretoken value from a Django HTML form."""
    patterns = (
        r'name=["\']csrfmiddlewaretoken["\']\s+value=["\']([^"\']+)["\']',
        r'value=["\']([^"\']+)["\']\s+name=["\']csrfmiddlewaretoken["\']',
    )
    for pattern in patterns:
        match = re.search(pattern, html_text)
        if match:
            return match.group(1)
    return None


def login_django_client(
    client: httpx.Client,
    django_url: str,
    username: str,
    password: str,
    next_path: str = "/control-pid/",
) -> httpx.Response:
    """Authenticate an httpx.Client against Django /accounts/login/ with CSRF."""
    login_url = f"{django_url.rstrip('/')}/accounts/login/"
    get_resp = client.get(login_url)
    if get_resp.status_code != 200:
        raise AssertionError(f"GET {login_url} returned {get_resp.status_code}")

    csrf_form = extract_csrf_token(get_resp.text)
    if not csrf_form:
        raise AssertionError("CSRF token not found in Django login form")

    post_resp = client.post(
        login_url,
        data={
            "username": username,
            "password": password,
            "csrfmiddlewaretoken": csrf_form,
            "next": next_path,
        },
        headers={"Referer": login_url},
        follow_redirects=False,
    )
    csrftoken = client.cookies.get("csrftoken")
    if csrftoken:
        client.headers["X-CSRFToken"] = csrftoken
    client.headers["Referer"] = f"{django_url.rstrip('/')}/"
    return post_resp


def run_docker_cmd(args: Iterable[str], timeout: float = 30.0) -> subprocess.CompletedProcess:
    """Run a docker CLI command and return CompletedProcess."""
    return subprocess.run(
        ["docker", *args],
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )


def select_ml_image_tag(image_tags: Iterable[str]) -> Optional[str]:
    """Select project-specific ML/Jupyter image tag, ignoring generic substrings like html/yaml/mlflow."""
    project_tokens = ("iot", "invernadero", "papa")
    ml_tokens = ("ml_runner", "ml-runner", "dockerfile.ml", "jupyter", "notebook")
    ml_word_re = re.compile(r"(?:^|[^a-z0-9])ml(?:$|[^a-z0-9])")

    preferred: List[str] = []
    fallback: List[str] = []
    for raw in image_tags:
        tag = raw.strip()
        if not tag or tag == "<none>:<none>":
            continue
        low = tag.lower()
        if "mlflow" in low:
            continue
        is_ml = any(tok in low for tok in ml_tokens) or bool(ml_word_re.search(low))
        if not is_ml:
            continue
        if any(proj in low for proj in project_tokens):
            preferred.append(tag)
        else:
            fallback.append(tag)
    if preferred:
        return preferred[0]
    return fallback[0] if fallback else None


def find_ml_docker_image(config: Optional[E2EConfig] = None) -> Optional[str]:
    """Find built ML/Jupyter Docker image tag via config override or docker images."""
    if config is not None and config.ml_image:
        return config.ml_image
    env_img = os.environ.get("E2E_ML_IMAGE", "").strip()
    if env_img:
        return env_img
    proc = run_docker_cmd(["images", "--format", "{{.Repository}}:{{.Tag}}"])
    if proc.returncode != 0:
        return None
    return select_ml_image_tag(proc.stdout.splitlines())


def publish_clean_vision(
    mqtt_client_factory: Callable[..., mqtt.Client],
    nodo_camara: str = "cam_e2e_reset",
) -> None:
    """Reset SupervisorWorker vision cache to healthy zero-severity detection."""
    pub = mqtt_client_factory(
        role="backend",
        client_id=f"e2e_vis_clean_{uuid.uuid4().hex[:8]}",
    )
    payload = {
        "nodo_camara": nodo_camara,
        "tipo_origen": "HOJA_FOLLAJE",
        "clase_dominante": "hoja_sana",
        "confianza": 0.99,
        "severidad_porcentaje": 0.0,
        "conteo_insectos": 0,
        "simulado": False,
        "timestamp": time.time(),
    }
    pub.publish("invernadero/vision/detecciones", json.dumps(payload), qos=1).wait_for_publish(
        timeout=5.0
    )


def restore_nominal_esp32(
    http_client: httpx.Client,
    e2e_config: E2EConfig,
    mqtt_client_factory: Optional[Callable[..., mqtt.Client]] = None,
    restore_setpoints: bool = True,
    restore_gains: bool = False,
) -> None:
    """Restore Fake ESP32 NORMAL scenario and nominal control baseline."""
    try:
        http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})
    except Exception:
        pass
    if mqtt_client_factory is None:
        return
    if restore_setpoints:
        try:
            sp_id = uuid.uuid4().hex
            mqtt_publish_and_wait_ack(
                mqtt_client_factory,
                topic_pub="invernadero/control/setpoints",
                payload=build_setpoints_payload(
                    sp_temperatura=20.0, sp_humedad=75.0, usuario_origen="E2E_RESTORE", command_id=sp_id
                ),
                command_id=sp_id,
                timeout=6.0,
            )
        except Exception:
            pass
    if restore_gains:
        try:
            g_id = uuid.uuid4().hex
            mqtt_publish_and_wait_ack(
                mqtt_client_factory,
                topic_pub="invernadero/control/ganancias",
                payload=build_ganancias_payload(
                    kp=6.0, ki=0.08, kd=1.2, usuario_origen="E2E_RESTORE", command_id=g_id
                ),
                command_id=g_id,
                timeout=6.0,
            )
        except Exception:
            pass


def clean_telegram_token(config: E2EConfig) -> str:
    """Return a Telegram bot token safe for Fake Telegram API (no 'tu_' or 'token')."""
    tok = config.telegram_bot_token
    low = tok.lower()
    if tok and "tu_" not in low and "token" not in low and low != "none":
        return tok
    return "123456789:e2e_bot_secret_key"


def mqtt_publish_and_wait_ack(
    mqtt_client_factory: Callable[..., mqtt.Client],
    topic_pub: str,
    payload: Dict[str, Any],
    command_id: str,
    topic_ack: str = "invernadero/control/estado",
    timeout: float = 10.0,
) -> Dict[str, Any]:
    """Subscribe to ACK topic, publish MQTT command, and await matching command_id ACK."""
    received: List[Dict[str, Any]] = []
    sub_ready = {"ok": False}

    def on_subscribe(client, userdata, mid, reason_code_list, properties=None):
        sub_ready["ok"] = True

    def on_message(client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode("utf-8"))
            if data.get("command_id") == command_id:
                received.append(data)
        except Exception:
            pass

    sub_client = mqtt_client_factory(
        role="backend",
        client_id=f"e2e_ack_sub_{uuid.uuid4().hex[:8]}",
        on_message=on_message,
        on_subscribe=on_subscribe,
    )
    sub_client.subscribe(topic_ack, qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, interval=0.05, desc=f"subscribe {topic_ack}")

    pub_client = mqtt_client_factory(
        role="backend",
        client_id=f"e2e_cmd_pub_{uuid.uuid4().hex[:8]}",
    )
    info = pub_client.publish(topic_pub, json.dumps(payload), qos=1)
    info.wait_for_publish(timeout=5.0)

    wait_until(lambda: received[0] if received else None, timeout=timeout, interval=0.1, desc=f"ACK for {command_id}")
    return received[0]


@pytest.fixture(scope="session")
def e2e_config() -> E2EConfig:
    """Session-scoped runtime E2E configuration."""
    return load_e2e_config()


@pytest.fixture()
def http_client() -> Iterable[httpx.Client]:
    """Synchronous httpx.Client with sane timeouts."""
    with httpx.Client(timeout=20.0) as client:
        yield client


@pytest.fixture(scope="session")
def fastapi_headers(e2e_config: E2EConfig) -> Dict[str, str]:
    """FastAPI X-API-Key header dictionary."""
    return {"X-API-Key": e2e_config.api_key}


@pytest.fixture()
def django_session(e2e_config: E2EConfig) -> Iterable[httpx.Client]:
    """Authenticated Django httpx.Client with staff session and CSRF header."""
    with httpx.Client(timeout=20.0) as client:
        resp = login_django_client(
            client,
            e2e_config.django_url,
            e2e_config.django_user,
            e2e_config.django_password,
        )
        if resp.status_code not in (302, 303):
            raise AssertionError(
                f"Django login failed for {e2e_config.django_user}: status={resp.status_code}"
            )
        yield client


@pytest.fixture()
def mqtt_client_factory(e2e_config: E2EConfig) -> Iterable[Callable[..., mqtt.Client]]:
    """Factory creating connected paho-mqtt v2 clients with automatic cleanup."""
    clients: List[mqtt.Client] = []

    def _create(
        role: str = "backend",
        username: Optional[str] = None,
        password: Optional[str] = None,
        client_id: Optional[str] = None,
        on_message: Optional[Callable[..., None]] = None,
        on_subscribe: Optional[Callable[..., None]] = None,
        connect: bool = True,
    ) -> mqtt.Client:
        role_creds = {
            "esp32": (e2e_config.esp32_mqtt_user, e2e_config.esp32_mqtt_password),
            "backend": (e2e_config.backend_mqtt_user, e2e_config.backend_mqtt_password),
            "telegraf": (e2e_config.telegraf_mqtt_user, e2e_config.telegraf_mqtt_password),
        }
        default_user, default_pass = role_creds.get(role, ("", ""))
        user = default_user if username is None else username
        pwd = default_pass if password is None else password

        cid = client_id or f"e2e_{role}_{uuid.uuid4().hex[:8]}"
        client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=cid)
        if user:
            client.username_pw_set(user, pwd)
        connected_flag = {"ok": False, "rc": None}

        def _on_connect(cl, userdata, flags, rc, properties=None):
            connected_flag["rc"] = rc
            connected_flag["ok"] = (rc == 0)

        client.on_connect = _on_connect
        if on_message is not None:
            client.on_message = on_message
        if on_subscribe is not None:
            client.on_subscribe = on_subscribe

        clients.append(client)
        if connect:
            client.connect(e2e_config.mqtt_host, e2e_config.mqtt_port, keepalive=30)
            client.loop_start()
            wait_until(
                lambda: connected_flag["rc"] is not None,
                timeout=8.0,
                interval=0.05,
                desc=f"MQTT connect ({user or 'anonymous'})",
            )
            if not connected_flag["ok"]:
                raise ConnectionError(f"MQTT connection refused with rc={connected_flag['rc']}")
        return client

    yield _create

    for client in clients:
        try:
            client.loop_stop()
        except Exception:
            pass
        try:
            client.disconnect()
        except Exception:
            pass


@pytest.fixture()
def influx_query_api(e2e_config: E2EConfig):
    """InfluxDB v2 QueryApi connected to live InfluxDB."""
    from influxdb_client import InfluxDBClient

    client = InfluxDBClient(
        url=e2e_config.influx_url,
        token=e2e_config.influx_token,
        org=e2e_config.influx_org,
        timeout=10_000,
    )
    try:
        yield client.query_api()
    finally:
        client.close()


@pytest.fixture()
def sqlite_ro(e2e_config: E2EConfig) -> Iterable[sqlite3.Connection]:
    """Read-only SQLite connection to data/invernadero_relacional.db."""
    db_path = e2e_config.sqlite_db_path
    if not db_path.exists():
        raise FileNotFoundError(f"SQLite DB not found: {db_path}")
    uri = f"file:{db_path.as_posix()}?mode=ro"
    conn = sqlite3.connect(uri, uri=True, timeout=5.0)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()
