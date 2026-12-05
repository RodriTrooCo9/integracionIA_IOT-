"""Offline self-checks for E2E suite helpers, contracts, and marker coverage."""

from __future__ import annotations

import ast
import io
import json
from pathlib import Path
from typing import Dict

import cv2
import httpx
import numpy as np
import pytest
from PIL import Image

from tests_e2e.conftest import (
    CLASES_PAPA,
    NOTEBOOK_SCRATCH,
    NOTEBOOKS_REQUIRED,
    build_ganancias_payload,
    build_microclima_payload,
    build_modo_payload,
    build_setpoints_payload,
    extract_csrf_token,
    find_ml_docker_image,
    inspect_ipynb_dict,
    load_e2e_config,
    login_django_client,
    make_jpeg_bytes,
    make_png_bytes,
    select_ml_image_tag,
    validate_yolo_classes,
)

pytestmark = pytest.mark.selfcheck


def _count_test_cases_in_file(fpath: Path) -> Dict[str, object]:
    """Parse test file AST to count expanded parametrized test cases & F01-F12 counts."""
    tree = ast.parse(fpath.read_text(encoding="utf-8"), filename=str(fpath))
    total_cases = 0
    feature_counts: Dict[str, int] = {}

    for node in tree.body:
        if not isinstance(node, ast.FunctionDef) or not node.name.startswith("test_"):
            continue
        multiplier = 1
        for dec in node.decorator_list:
            if (
                isinstance(dec, ast.Call)
                and isinstance(dec.func, ast.Attribute)
                and dec.func.attr == "parametrize"
                and len(dec.args) >= 2
                and isinstance(dec.args[1], (ast.List, ast.Tuple))
            ):
                multiplier *= len(dec.args[1].elts)

        parts = node.name.split("_")
        if len(parts) >= 2 and parts[1].startswith("f") and parts[1][1:].isdigit():
            fid = parts[1]
            feature_counts[fid] = feature_counts.get(fid, 0) + multiplier
        total_cases += multiplier

    return {"total_cases": total_cases, "feature_counts": feature_counts}


def test_selfcheck_e2e_config_env_precedence_and_defaults(tmp_path: Path, monkeypatch) -> None:
    """Verify E2EConfig loads .env, applies os.environ overrides, and keeps safe defaults."""
    fake_env = tmp_path / ".env"
    fake_env.write_text(
        "API_KEY=from_dotenv_key_123456\n"
        "GRAFANA_PORT=3055\n"
        "MQTT_BROKER_HOST=broker.local\n"
        "SQLITE_DB_PATH=/workspace/data/invernadero_relacional.db\n",
        encoding="utf-8",
    )
    monkeypatch.setenv("API_KEY", "from_os_environ_override")
    monkeypatch.delenv("E2E_GRAFANA_URL", raising=False)

    cfg = load_e2e_config(env_path=fake_env)
    assert cfg.api_key == "from_os_environ_override"
    assert cfg.mqtt_host == "broker.local"
    assert cfg.grafana_url == "http://localhost:3055"
    assert cfg.django_url == "http://localhost:8080"
    assert cfg.fake_telegram_url == "http://localhost:8090"
    assert cfg.fake_camera_url == "http://localhost:8091"
    assert cfg.fake_esp32_url == "http://localhost:8092"
    assert cfg.sqlite_db_path == (cfg.project_root / "data" / "invernadero_relacional.db").resolve()


def test_selfcheck_e2e_config_django_pass_empty_env_and_ml_image(
    tmp_path: Path, monkeypatch
) -> None:
    """Verify E2E_DJANGO_PASS, empty os.environ hygiene, explicit env_overrides, and ML tag matching."""
    fake_env = tmp_path / ".env"
    fake_env.write_text(
        "API_KEY=dotenv_secret_key_999\n"
        "E2E_DJANGO_PASSWORD=from_dotenv_pw\n",
        encoding="utf-8",
    )
    monkeypatch.setenv("API_KEY", "")
    monkeypatch.setenv("E2E_DJANGO_PASS", "M1CustomPass!2026")
    monkeypatch.delenv("E2E_ML_IMAGE", raising=False)

    cfg = load_e2e_config(env_path=fake_env)
    assert cfg.api_key == "dotenv_secret_key_999"
    assert cfg.django_password == "M1CustomPass!2026"

    overridden = load_e2e_config(
        env_path=fake_env,
        env_overrides={"API_KEY": "", "E2E_ML_IMAGE": "custom/ml:dev"},
    )
    assert overridden.api_key == ""
    assert find_ml_docker_image(overridden) == "custom/ml:dev"

    assert select_ml_image_tag(["yaml-tool:latest", "html-builder:1.0", "mlflow:2.0"]) is None
    assert select_ml_image_tag(["integracionia_iot--fastapi_server:latest"]) is None
    assert (
        select_ml_image_tag(
            [
                "yaml-tool:latest",
                "html-builder:1.0",
                "integracionia_iot--fastapi_server:latest",
                "integracionia_iot--ml_runner:latest",
            ]
        )
        == "integracionia_iot--ml_runner:latest"
    )


def _is_time_time_call(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "time"
        and node.func.attr == "time"
    )


def _find_future_timestamp_funcs(fpath: Path) -> list[str]:
    text = fpath.read_text(encoding="utf-8")
    tree = ast.parse(text, filename=str(fpath))
    hits: list[str] = []
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        for sub in ast.walk(node):
            if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Add):
                if _is_time_time_call(sub.left) or _is_time_time_call(sub.right):
                    hits.append(node.name)
                    break
    return hits


def test_selfcheck_no_unintentional_future_timestamps_in_tiers() -> None:
    """Verify Tiers 1/3/4 have zero time.time() + offsets and Tier 2 has only future_climate_timestamp."""
    e2e_dir = Path(__file__).resolve().parent
    for fname in (
        "test_tier1_features.py",
        "test_tier3_cross_feature.py",
        "test_tier4_scenarios.py",
    ):
        fpath = e2e_dir / fname
        assert "time.time() +" not in fpath.read_text(encoding="utf-8")
        assert _find_future_timestamp_funcs(fpath) == []

    t2_path = e2e_dir / "test_tier2_boundaries.py"
    assert _find_future_timestamp_funcs(t2_path) == [
        "test_f11_supervisor_ignores_future_climate_timestamp"
    ]
    assert "time.time() + 25.0" in t2_path.read_text(encoding="utf-8")


def test_selfcheck_synthetic_image_builders_decode_with_pil_and_cv2() -> None:
    """Verify PNG and JPEG builders generate valid PIL & OpenCV decodable images."""
    png_data = make_png_bytes(width=320, height=240)
    jpg_data = make_jpeg_bytes(width=200, height=150)

    for raw, fmt, dims in ((png_data, "PNG", (320, 240)), (jpg_data, "JPEG", (200, 150))):
        assert 100 < len(raw) < 10 * 1024 * 1024
        with Image.open(io.BytesIO(raw)) as im:
            assert im.format == fmt
            assert im.size == dims
        arr = np.frombuffer(raw, dtype=np.uint8)
        decoded = cv2.imdecode(arr, cv2.IMREAD_COLOR)
        assert decoded is not None
        assert decoded.shape[:2] == (dims[1], dims[0])


def test_selfcheck_mqtt_payload_builders_match_contracts() -> None:
    """Verify MQTT payload builders satisfy firmware and SupervisorWorker schema contracts."""
    sp = build_setpoints_payload(sp_temperatura=20.0, sp_humedad=72.0)
    assert 5.0 <= sp["sp_temperatura"] <= 35.0
    assert 30.0 <= sp["sp_humedad"] <= 95.0
    assert sp["expires_at"] > sp["timestamp"]
    assert len(sp["command_id"]) == 32

    gains = build_ganancias_payload(kp=8.0, ki=0.2, kd=2.5)
    assert 0.0 <= gains["kp"] <= 100.0
    assert 0.0 <= gains["ki"] <= 10.0
    assert 0.0 <= gains["kd"] <= 1000.0

    mode = build_modo_payload("AUTO")
    assert mode["modo"] in ("AUTO", "SAFE")

    clima = build_microclima_payload()
    assert clima["sensores_ok"] is True
    assert -20.0 <= clima["temp_aire"] <= 60.0
    assert 0.0 <= clima["hum_aire"] <= 100.0
    assert 0.0 <= clima["vpd_kpa"] <= 10.0


def test_selfcheck_notebook_validator_and_existing_ipynb_files(e2e_config) -> None:
    """Verify notebook JSON inspector distinguishes clean vs error cells and checks repo notebooks."""
    clean_nb = {
        "nbformat": 4,
        "cells": [
            {
                "cell_type": "code",
                "execution_count": 1,
                "outputs": [{"output_type": "stream", "name": "stdout", "text": ["ok"]}],
            }
        ],
    }
    err_nb = {
        "nbformat": 4,
        "cells": [
            {
                "cell_type": "code",
                "execution_count": 1,
                "outputs": [{"output_type": "error", "ename": "ValueError", "evalue": "boom"}],
            }
        ],
    }
    assert inspect_ipynb_dict(clean_nb)["error_outputs"] == []
    assert inspect_ipynb_dict(clean_nb)["cells_with_outputs"] == 1
    assert len(inspect_ipynb_dict(err_nb)["error_outputs"]) == 1

    nb_dir = e2e_config.project_root / "notebooks"
    for fname in (*NOTEBOOKS_REQUIRED, NOTEBOOK_SCRATCH):
        fpath = nb_dir / fname
        assert fpath.is_file(), f"Missing notebook {fpath}"
        parsed = json.loads(fpath.read_text(encoding="utf-8"))
        assert "cells" in parsed and "nbformat" in parsed

    assert validate_yolo_classes(CLASES_PAPA)
    assert validate_yolo_classes([CLASES_PAPA[i] for i in range(6)])
    assert not validate_yolo_classes({0: "wrong"})


def test_selfcheck_marker_and_feature_coverage_audit() -> None:
    """Verify Tier 1 >=60, Tier 2 >=60, Tier 3 >=12, Tier 4 >=6, and all F1-F12 covered."""
    e2e_dir = Path(__file__).resolve().parent
    t1 = _count_test_cases_in_file(e2e_dir / "test_tier1_features.py")
    t2 = _count_test_cases_in_file(e2e_dir / "test_tier2_boundaries.py")
    t3 = _count_test_cases_in_file(e2e_dir / "test_tier3_cross_feature.py")
    t4 = _count_test_cases_in_file(e2e_dir / "test_tier4_scenarios.py")

    expected_features = [f"f{i:02d}" for i in range(1, 13)]
    assert t1["total_cases"] >= 60, f"Tier 1 count {t1['total_cases']} < 60"
    assert t2["total_cases"] >= 60, f"Tier 2 count {t2['total_cases']} < 60"
    assert t3["total_cases"] >= 12, f"Tier 3 count {t3['total_cases']} < 12"
    assert t4["total_cases"] >= 6, f"Tier 4 count {t4['total_cases']} < 6"
    for fid in expected_features:
        assert t1["feature_counts"].get(fid, 0) >= 5, f"Tier 1 {fid} < 5 tests"
        assert t2["feature_counts"].get(fid, 0) >= 5, f"Tier 2 {fid} < 5 tests"


def test_selfcheck_mocked_django_login_csrf_and_fastapi_headers() -> None:
    """Verify login_django_client CSRF extraction & fastapi_headers via httpx.MockTransport."""
    seen_requests = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen_requests.append((request.method, str(request.url), dict(request.headers)))
        if request.method == "GET" and request.url.path == "/accounts/login/":
            html = '<form><input type="hidden" name="csrfmiddlewaretoken" value="tok_abc_123"></form>'
            return httpx.Response(
                200,
                text=html,
                headers={"Set-Cookie": "csrftoken=cookie_xyz_789; Path=/"},
            )
        if request.method == "POST" and request.url.path == "/accounts/login/":
            body = request.content.decode("utf-8")
            assert "csrfmiddlewaretoken=tok_abc_123" in body
            assert "username=operador_iot" in body
            return httpx.Response(302, headers={"Location": "/control-pid/"})
        return httpx.Response(200, json={"ok": True})

    transport = httpx.MockTransport(handler)
    with httpx.Client(transport=transport) as client:
        assert extract_csrf_token('<input value="x" name="csrfmiddlewaretoken">') == "x"
        resp = login_django_client(client, "http://localhost:8080", "operador_iot", "secret")
        assert resp.status_code == 302
        assert client.headers["X-CSRFToken"] == "cookie_xyz_789"
        client.get("http://localhost:8080/api/telemetria/", headers={"X-API-Key": "k123"})
        assert seen_requests[-1][2]["x-api-key"] == "k123"
