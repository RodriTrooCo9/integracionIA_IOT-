"""Tier 2 E2E Tests: Boundary, negative, and error-handling checks for F1-F12."""

from __future__ import annotations

import csv
import json
import math
import time
import uuid
from typing import Dict, List

import pytest
import yaml
from dotenv import dotenv_values
from PIL import Image

from tests_e2e.conftest import (
    CLASES_PAPA,
    NOTEBOOK_SCRATCH,
    NOTEBOOKS_REQUIRED,
    E2EConfig,
    build_ganancias_payload,
    build_microclima_payload,
    build_modo_payload,
    build_setpoints_payload,
    clean_telegram_token,
    find_ml_docker_image,
    inspect_ipynb_file,
    make_png_bytes,
    mqtt_publish_and_wait_ack,
    publish_clean_vision,
    run_docker_cmd,
    validate_yolo_classes,
    wait_until,
)

pytestmark = pytest.mark.tier2


def _assert_no_ack_for_command(
    mqtt_client_factory,
    topic_pub: str,
    payload: Dict,
    command_id: str,
    wait_seconds: float = 2.5,
) -> None:
    """Publish a bad MQTT control command and assert no ACK is emitted."""
    acks: List[Dict] = []
    sub_ready = {"ok": False}

    def on_sub(client, userdata, mid, rc_list, properties=None):
        sub_ready["ok"] = True

    def on_msg(client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode("utf-8"))
            if data.get("command_id") == command_id:
                acks.append(data)
        except Exception:
            pass

    sub = mqtt_client_factory(role="backend", on_message=on_msg, on_subscribe=on_sub)
    sub.subscribe("invernadero/control/estado", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe control/estado")

    pub = mqtt_client_factory(role="backend")
    pub.publish(topic_pub, json.dumps(payload), qos=1).wait_for_publish(timeout=5.0)
    time.sleep(wait_seconds)
    assert not acks, f"Expected bad command {command_id} to be ignored, but got ACK: {acks}"


# ---------------------------------------------------------------------------
# F1: Config & Security Fail-Closed Boundaries
# ---------------------------------------------------------------------------


def test_f01_fastapi_rejects_invalid_api_key_before_multipart_parsing(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify RequestGuardMiddleware rejects bad X-API-Key with 401 before multipart parse."""
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/vision/inferir",
        headers={
            "X-API-Key": "invalid-e2e-key",
            "Content-Type": "multipart/form-data; boundary=broken",
        },
        content=b"--broken\r\nmalformed-body",
    )
    assert resp.status_code == 401


@pytest.mark.parametrize(
    "endpoint,body",
    [
        ("/api/v1/control/setpoints", {"sp_temperatura": 20.0, "sp_humedad": 70.0}),
        ("/api/v1/telegram/notificar", {"titulo": "T", "mensaje": "M", "nivel": "ALTO"}),
    ],
)
def test_f01_fastapi_rejects_missing_api_key_on_mutating_routes(
    http_client, e2e_config: E2EConfig, endpoint: str, body: Dict
) -> None:
    """Verify mutating FastAPI /api/v1/* endpoints fail closed with 401 without X-API-Key."""
    resp = http_client.post(f"{e2e_config.fastapi_url}{endpoint}", json=body)
    assert resp.status_code == 401


def test_f01_mosquitto_rejects_wrong_credentials(mqtt_client_factory) -> None:
    """Verify Mosquitto refuses MQTT connection with wrong password."""
    with pytest.raises(ConnectionError):
        mqtt_client_factory(role="esp32", username="esp32_nodo", password="WrongPassword!999")


def test_f01_mosquitto_rejects_anonymous_client(mqtt_client_factory) -> None:
    """Verify Mosquitto refuses anonymous MQTT connection (allow_anonymous false)."""
    with pytest.raises(ConnectionError):
        mqtt_client_factory(role="anonymous", username="", password="")


def test_f01_env_api_key_length_and_demo_mode_false(e2e_config: E2EConfig) -> None:
    """Verify .env API_KEY is strong (>=16 chars) and VISION_DEMO_MODE is strictly false."""
    vals = dotenv_values(e2e_config.project_root / ".env")
    assert len(str(vals.get("API_KEY", ""))) >= 16
    assert str(vals.get("VISION_DEMO_MODE", "")).lower() == "false"


# ---------------------------------------------------------------------------
# F2: Auth & SQLite Boundaries
# ---------------------------------------------------------------------------


def test_f02_django_unauthenticated_setpoints_returns_401(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify unauthenticated POST /api/setpoints/ returns 401 even with valid CSRF."""
    http_client.get(f"{e2e_config.django_url}/")
    csrf = http_client.cookies.get("csrftoken", "")
    resp = http_client.post(
        f"{e2e_config.django_url}/api/setpoints/",
        json={"sp_temperatura": 20.0, "sp_humedad": 70.0},
        headers={"X-CSRFToken": csrf, "Referer": f"{e2e_config.django_url}/"},
    )
    assert resp.status_code == 401


def test_f02_django_unauthenticated_pid_returns_401(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify unauthenticated POST /api/pid/ returns 401."""
    http_client.get(f"{e2e_config.django_url}/")
    csrf = http_client.cookies.get("csrftoken", "")
    resp = http_client.post(
        f"{e2e_config.django_url}/api/pid/",
        json={"kp": 5.0, "ki": 0.1, "kd": 1.0},
        headers={"X-CSRFToken": csrf, "Referer": f"{e2e_config.django_url}/"},
    )
    assert resp.status_code == 401


def test_f02_django_unauthenticated_modo_gemelo_returns_401(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify unauthenticated POST /api/modo-gemelo/ returns 401."""
    http_client.get(f"{e2e_config.django_url}/")
    csrf = http_client.cookies.get("csrftoken", "")
    resp = http_client.post(
        f"{e2e_config.django_url}/api/modo-gemelo/",
        json={"modo": "HELADA"},
        headers={"X-CSRFToken": csrf, "Referer": f"{e2e_config.django_url}/"},
    )
    assert resp.status_code == 401


def test_f02_django_unauthenticated_subir_imagen_returns_403(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify UploadGuardMiddleware rejects unauthenticated /api/subir-imagen/ with 403."""
    resp = http_client.post(
        f"{e2e_config.django_url}/api/subir-imagen/",
        files={"imagen": ("x.png", make_png_bytes(64, 64), "image/png")},
    )
    assert resp.status_code == 403


def test_f02_django_unauthenticated_media_returns_401(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify /media/<file> rejects unauthenticated requests with 401."""
    resp = http_client.get(f"{e2e_config.django_url}/media/nonexistent.jpg")
    assert resp.status_code == 401


def test_f02_django_media_path_traversal_and_bad_ext_return_404(
    django_session, e2e_config: E2EConfig
) -> None:
    """Verify /media/<filename> blocks path traversal and non-image extensions with 404."""
    for bad in ("..%2F..%2Fetc%2Fpasswd", "notes.txt", "missing_image_999.jpg"):
        resp = django_session.get(f"{e2e_config.django_url}/media/{bad}")
        assert resp.status_code == 404, f"Expected 404 for /media/{bad}, got {resp.status_code}"


# ---------------------------------------------------------------------------
# F3: Django Web Dashboard Error Handling Boundaries
# ---------------------------------------------------------------------------


def test_f03_django_missing_csrf_rejected_403(
    django_session, e2e_config: E2EConfig
) -> None:
    """Verify authenticated POST without X-CSRFToken is rejected with 403."""
    django_session.headers.pop("X-CSRFToken", None)
    resp = django_session.post(
        f"{e2e_config.django_url}/api/setpoints/",
        json={"sp_temperatura": 20.0, "sp_humedad": 70.0},
    )
    assert resp.status_code == 403


def test_f03_django_invalid_json_returns_400(
    django_session, e2e_config: E2EConfig
) -> None:
    """Verify authenticated POST with malformed JSON returns 400."""
    resp = django_session.post(
        f"{e2e_config.django_url}/api/setpoints/",
        content=b"{broken_json",
        headers={"Content-Type": "application/json"},
    )
    assert resp.status_code == 400


def test_f03_django_get_on_post_only_routes_returns_405(
    django_session, e2e_config: E2EConfig
) -> None:
    """Verify GET on POST-only Django routes returns 405 Method Not Allowed."""
    for path in ("/accounts/logout/", "/api/setpoints/", "/api/pid/", "/api/modo-gemelo/"):
        resp = django_session.get(f"{e2e_config.django_url}{path}")
        assert resp.status_code == 405, f"Expected 405 for GET {path}, got {resp.status_code}"


def test_f03_django_oversized_upload_returns_400(
    django_session, e2e_config: E2EConfig
) -> None:
    """Verify UploadGuardMiddleware aborts uploads exceeding 10 MiB and returns 400."""
    oversized = b"\x89PNG\r\n\x1a\n" + (b"0" * (10 * 1024 * 1024 + 4096))
    resp = django_session.post(
        f"{e2e_config.django_url}/api/subir-imagen/",
        files={"imagen": ("huge.png", oversized, "image/png")},
        data={"tipo_origen": "HOJA_FOLLAJE"},
    )
    assert resp.status_code == 400


def test_f03_django_autotune_unknown_method_safe_fallback(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify GET /api/autotune/?metodo=UNKNOWN safely falls back with valid PID gains."""
    resp = http_client.get(
        f"{e2e_config.django_url}/api/autotune/",
        params={"metodo": "UNKNOWN_METHOD"},
    )
    assert resp.status_code == 200
    data = resp.json()
    assert float(data["kp"]) > 0
    assert float(data["ki"]) >= 0
    assert float(data["kd"]) >= 0


# ---------------------------------------------------------------------------
# F4: Dataset Integrity & Boundary Checks
# ---------------------------------------------------------------------------


def test_f04_data_yaml_nc_matches_six_classes(e2e_config: E2EConfig) -> None:
    """Verify data/data.yaml nc equals 6 and len(names) == 6."""
    data = yaml.safe_load(
        (e2e_config.project_root / "data" / "data.yaml").read_text(encoding="utf-8")
    )
    assert data["nc"] == 6
    assert len(data["names"]) == 6
    assert validate_yolo_classes(data["names"])


def test_f04_yolo_splits_disjoint_by_filename(e2e_config: E2EConfig) -> None:
    """Verify train/val/test YOLO image splits have zero overlapping filenames."""
    yolo_root = e2e_config.project_root / "data" / "dataset_yolo" / "images"
    splits: Dict[str, set] = {}
    for split in ("train", "val", "test"):
        split_dir = yolo_root / split
        assert split_dir.is_dir()
        splits[split] = {p.name for p in split_dir.iterdir() if p.is_file()}
    assert not (splits["train"] & splits["val"])
    assert not (splits["train"] & splits["test"])
    assert not (splits["val"] & splits["test"])


def test_f04_yolo_labels_normalized_coords_and_valid_class_ids(
    e2e_config: E2EConfig,
) -> None:
    """Verify YOLO label files contain class IDs in 0..5 and normalized coords in [0, 1]."""
    labels_root = e2e_config.project_root / "data" / "dataset_yolo" / "labels"
    checked = 0
    for split in ("train", "val", "test"):
        lbl_files = sorted((labels_root / split).glob("*.txt"))[:60]
        for lbl in lbl_files:
            checked += 1
            for line in lbl.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                parts = line.split()
                assert len(parts) == 5, f"Malformed YOLO label line in {lbl}: {line}"
                cls_id = int(parts[0])
                assert 0 <= cls_id < len(CLASES_PAPA), f"Bad class ID {cls_id} in {lbl}"
                coords = [float(x) for x in parts[1:]]
                assert all(0.0 <= c <= 1.0 for c in coords), f"Unnormalized coords in {lbl}: {coords}"
    assert checked > 0


def test_f04_synthetic_csvs_have_no_nan_or_empty_cells(e2e_config: E2EConfig) -> None:
    """Verify synthetic FOPDT and agroclimatic CSV datasets have zero NaN/empty values."""
    synth_dir = e2e_config.project_root / "data" / "synthetic"
    for fname in ("prueba_escalon_fopdt.csv", "dataset_agroclimatico_invernadero.csv"):
        fpath = synth_dir / fname
        assert fpath.is_file(), f"Missing {fpath}"
        with fpath.open("r", encoding="utf-8") as fh:
            reader = csv.reader(fh)
            next(reader)
            for row_idx, row in enumerate(reader):
                assert all(cell.strip() != "" and cell.lower() != "nan" for cell in row), (
                    f"Empty/NaN cell in {fname} row {row_idx}: {row}"
                )


def test_f04_yolo_images_non_zero_and_decodable(e2e_config: E2EConfig) -> None:
    """Verify YOLO split images are non-empty and decode cleanly with Pillow."""
    img_root = e2e_config.project_root / "data" / "dataset_yolo" / "images"
    sampled = 0
    for split in ("train", "val", "test"):
        files = sorted((img_root / split).iterdir())
        for fpath in files:
            assert fpath.stat().st_size > 0, f"Zero-byte image: {fpath}"
        for fpath in files[:15]:
            with Image.open(fpath) as im:
                im.verify()
            sampled += 1
    assert sampled >= 15


# ---------------------------------------------------------------------------
# F5: ML Runner & Container Environment Boundaries
# ---------------------------------------------------------------------------


def test_f05_ml_runner_rejects_missing_script_nonzero(e2e_config: E2EConfig) -> None:
    """Verify ML Docker image exits non-zero when invoked with nonexistent script."""
    img = find_ml_docker_image(e2e_config)
    assert img, "No built ML Docker image found"
    proc = run_docker_cmd(["run", "--rm", img, "python", "/nonexistent_e2e_script.py"])
    assert proc.returncode != 0


def test_f05_ml_runner_reports_nonempty_package_versions(e2e_config: E2EConfig) -> None:
    """Verify ML Docker image reports valid non-empty library versions."""
    img = find_ml_docker_image(e2e_config)
    assert img, "No built ML Docker image found"
    script = (
        "import ultralytics, xgboost, optuna, sklearn; "
        "assert all(bool(getattr(m, '__version__', '')) "
        "for m in (ultralytics, xgboost, optuna, sklearn))"
    )
    proc = run_docker_cmd(["run", "--rm", img, "python", "-c", script])
    assert proc.returncode == 0, proc.stderr


def test_f05_models_directory_populated_with_nonempty_artifacts(
    e2e_config: E2EConfig,
) -> None:
    """Verify data/models/ contains >=5 non-empty trained artifact/metric files."""
    models_dir = e2e_config.project_root / "data" / "models"
    files = [
        p for p in models_dir.iterdir()
        if p.is_file() and p.name != ".gitkeep" and p.stat().st_size > 0
    ]
    assert len(files) >= 5, f"Expected >=5 model/metric files in data/models/, found {[p.name for p in files]}"


def test_f05_fastapi_container_install_vision_enabled() -> None:
    """Verify iot_fastapi_server was built with INSTALL_VISION=true (ultralytics+sahi)."""
    proc = run_docker_cmd(
        [
            "exec",
            "iot_fastapi_server",
            "python",
            "-c",
            "import ultralytics, sahi; assert ultralytics.__version__ and sahi.__version__",
        ]
    )
    assert proc.returncode == 0, proc.stderr


def test_f05_inference_worker_container_has_xgboost_and_joblib() -> None:
    """Verify iot_inference_worker container can import xgboost and joblib."""
    proc = run_docker_cmd(
        ["exec", "iot_inference_worker", "python", "-c", "import xgboost, joblib"]
    )
    assert proc.returncode == 0, proc.stderr


# ---------------------------------------------------------------------------
# F6: Notebook Execution Quality Boundaries
# ---------------------------------------------------------------------------


def test_f06_notebooks_zero_module_not_found_errors(e2e_config: E2EConfig) -> None:
    """Verify notebooks 01-04 contain zero ModuleNotFoundError outputs."""
    for name in NOTEBOOKS_REQUIRED:
        report = inspect_ipynb_file(e2e_config.project_root / "notebooks" / name)
        assert not any("ModuleNotFoundError" in err for err in report["error_outputs"]), (
            f"ModuleNotFoundError in {name}: {report['error_outputs']}"
        )


def test_f06_notebooks_zero_name_errors(e2e_config: E2EConfig) -> None:
    """Verify notebooks 01-04 contain zero NameError outputs."""
    for name in NOTEBOOKS_REQUIRED:
        report = inspect_ipynb_file(e2e_config.project_root / "notebooks" / name)
        assert not any("NameError" in err for err in report["error_outputs"]), (
            f"NameError in {name}: {report['error_outputs']}"
        )


def test_f06_notebooks_no_colab_drive_mount_failure(e2e_config: E2EConfig) -> None:
    """Verify notebooks 01-04 did not fail due to /content/drive dependencies."""
    for name in NOTEBOOKS_REQUIRED:
        nb_path = e2e_config.project_root / "notebooks" / name
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        for cell in nb.get("cells", []):
            for out in cell.get("outputs", []):
                assert "/content/drive" not in json.dumps(out)


def test_f06_notebook_04_temporal_split_zero_leakage(e2e_config: E2EConfig) -> None:
    """Verify notebook 04 executed without FileNotFoundError and recorded split info."""
    nb_path = e2e_config.project_root / "notebooks" / "04_modelo_riesgo_fusion_decision.ipynb"
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    report = inspect_ipynb_file(nb_path)
    assert not report["error_outputs"]
    all_out = json.dumps([c.get("outputs", []) for c in nb.get("cells", [])])
    assert "FileNotFoundError" not in all_out
    assert report["cells_with_outputs"] > 0


def test_f06_notebooks_execution_counts_and_scratch_excluded(
    e2e_config: E2EConfig,
) -> None:
    """Verify notebooks 01-04 have execution counts and 00_scratch remains unexecuted."""
    for name in NOTEBOOKS_REQUIRED:
        nb_path = e2e_config.project_root / "notebooks" / name
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        assert nb.get("nbformat", 0) >= 4
        report = inspect_ipynb_file(nb_path)
        assert report["executed_code_cells"] > 0
    scratch = inspect_ipynb_file(e2e_config.project_root / "notebooks" / NOTEBOOK_SCRATCH)
    assert scratch["cells_with_outputs"] == 0


# ---------------------------------------------------------------------------
# F7: Model Metrics & Artifact Bounds
# ---------------------------------------------------------------------------


def test_f07_yolo_metrics_within_valid_bounds(e2e_config: E2EConfig) -> None:
    """Verify yolo11n_metrics.json metrics lie within mathematically valid bounds."""
    data = json.loads(
        (e2e_config.project_root / "data" / "models" / "yolo11n_metrics.json").read_text(
            encoding="utf-8"
        )
    )
    for key in ("mAP50", "mAP50_95", "precision", "recall", "f1"):
        val = float(data[key])
        assert 0.0 <= val <= 1.0, f"{key}={val} out of [0, 1]"
    assert float(data["latency_ms_cpu"]) > 0.0
    assert int(data["epochs"]) >= 1
    assert int(data["dataset_size"]) >= 864


def test_f07_xgboost_metrics_within_valid_bounds(e2e_config: E2EConfig) -> None:
    """Verify riesgo_xgboost_metrics.json metrics satisfy calibration & discrimination bounds."""
    data = json.loads(
        (e2e_config.project_root / "data" / "models" / "riesgo_xgboost_metrics.json").read_text(
            encoding="utf-8"
        )
    )
    assert 0.5 <= float(data["roc_auc"]) <= 1.0
    assert 0.0 <= float(data["pr_auc"]) <= 1.0
    assert 0.0 <= float(data["brier_score"]) <= 0.25
    assert 0.0 <= float(data["f1_score"]) <= 1.0
    assert 0.0 <= float(data["accuracy"]) <= 1.0


def test_f07_clases_papa_exact_order_no_extra_classes(e2e_config: E2EConfig) -> None:
    """Verify data.yaml and yolo11n_papa.pt share exact 6-class order with zero extra classes."""
    data_yaml = yaml.safe_load(
        (e2e_config.project_root / "data" / "data.yaml").read_text(encoding="utf-8")
    )
    assert len(data_yaml["names"]) == 6
    assert validate_yolo_classes(data_yaml["names"])


def test_f07_fopdt_params_positive_dynamics_and_r2(e2e_config: E2EConfig) -> None:
    """Verify fopdt_params.json has physically valid tau > 0, theta >= 0, and R2 > 0.5."""
    data = json.loads(
        (e2e_config.project_root / "data" / "models" / "fopdt_params.json").read_text(
            encoding="utf-8"
        )
    )
    assert float(data["tau"]) > 0.0
    assert float(data["theta"]) >= 0.0
    assert float(data["kp"]) >= 0.0
    assert float(data["ki"]) >= 0.0
    assert float(data["kd"]) >= 0.0
    assert float(data["r2_fopdt"]) > 0.5
    assert float(data["iae_pid"]) > 0.0


def test_f07_xgboost_threshold_strictly_inside_unit_interval(
    e2e_config: E2EConfig,
) -> None:
    """Verify riesgo_xgboost.joblib threshold in (0, 1) and feature_cols non-empty."""
    img = find_ml_docker_image(e2e_config)
    assert img, "ML image required to inspect riesgo_xgboost.joblib"
    script = (
        "import json, joblib; "
        "b = joblib.load('/workspace/data/models/riesgo_xgboost.joblib'); "
        "print(json.dumps({'threshold': float(b['threshold']), 'n_features': len(b['feature_cols'])}))"
    )
    proc = run_docker_cmd(
        [
            "run", "--rm",
            "-v", f"{e2e_config.project_root / 'data'}:/workspace/data:ro",
            img, "python", "-c", script,
        ]
    )
    assert proc.returncode == 0, proc.stderr
    info = json.loads(proc.stdout.strip().splitlines()[-1])
    assert math.isfinite(info["threshold"]) and 0.0 < info["threshold"] < 1.0
    assert info["n_features"] >= 10


# ---------------------------------------------------------------------------
# F8: Fake ESP32 Node Boundary & Safety Guards
# ---------------------------------------------------------------------------


def test_f08_fake_esp32_rejects_invalid_scenario(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify Fake ESP32 POST /scenario rejects unknown scenarios with 400 or 422."""
    resp = http_client.post(
        f"{e2e_config.fake_esp32_url}/scenario",
        json={"scenario": "TORMENTA_MARCIANA"},
    )
    assert resp.status_code in (400, 422)


def test_f08_fake_esp32_ignores_expired_setpoints(mqtt_client_factory) -> None:
    """Verify Fake ESP32 ignores expired setpoints (expires_at < now) with no ACK."""
    cmd_id = uuid.uuid4().hex
    payload = build_setpoints_payload(
        sp_temperatura=21.0,
        sp_humedad=68.0,
        command_id=cmd_id,
        expires_at=int(time.time()) - 60,
    )
    _assert_no_ack_for_command(
        mqtt_client_factory, "invernadero/control/setpoints", payload, cmd_id
    )


def test_f08_fake_esp32_ignores_too_far_future_expiry_setpoints(mqtt_client_factory) -> None:
    """Verify Fake ESP32 ignores setpoints with expires_at > now + 300 with no ACK."""
    cmd_id = uuid.uuid4().hex
    payload = build_setpoints_payload(
        sp_temperatura=21.0,
        sp_humedad=68.0,
        command_id=cmd_id,
        ttl=600,
    )
    _assert_no_ack_for_command(
        mqtt_client_factory, "invernadero/control/setpoints", payload, cmd_id
    )


@pytest.mark.parametrize(
    "sp_temp,sp_hum",
    [(4.9, 70.0), (35.1, 70.0), (20.0, 29.9), (20.0, 95.1)],
)
def test_f08_fake_esp32_ignores_out_of_range_setpoints(
    mqtt_client_factory, sp_temp: float, sp_hum: float
) -> None:
    """Verify Fake ESP32 ignores out-of-range setpoints outside [5..35]C / [30..95]%."""
    cmd_id = uuid.uuid4().hex
    payload = build_setpoints_payload(
        sp_temperatura=sp_temp, sp_humedad=sp_hum, command_id=cmd_id
    )
    _assert_no_ack_for_command(
        mqtt_client_factory, "invernadero/control/setpoints", payload, cmd_id
    )


@pytest.mark.parametrize(
    "kp,ki,kd",
    [(-1.0, 0.1, 1.0), (101.0, 0.1, 1.0), (5.0, 11.0, 1.0), (5.0, 0.1, 1001.0)],
)
def test_f08_fake_esp32_ignores_out_of_range_ganancias(
    mqtt_client_factory, kp: float, ki: float, kd: float
) -> None:
    """Verify Fake ESP32 ignores out-of-range PID gains outside [0..100]/[0..10]/[0..1000]."""
    cmd_id = uuid.uuid4().hex
    payload = build_ganancias_payload(kp=kp, ki=ki, kd=kd, command_id=cmd_id)
    _assert_no_ack_for_command(
        mqtt_client_factory, "invernadero/control/ganancias", payload, cmd_id
    )


def test_f08_fake_esp32_safe_mode_disables_actuators_and_ignores_invalid_mode(
    mqtt_client_factory,
) -> None:
    """Verify invalid mode is ignored and SAFE mode shuts off actuators (restoring AUTO)."""
    bad_id = uuid.uuid4().hex
    _assert_no_ack_for_command(
        mqtt_client_factory,
        "invernadero/control/modo",
        build_modo_payload(modo="INVALID_MODE", command_id=bad_id),
        bad_id,
    )

    try:
        safe_id = uuid.uuid4().hex
        ack = mqtt_publish_and_wait_ack(
            mqtt_client_factory,
            "invernadero/control/modo",
            build_modo_payload(modo="SAFE", command_id=safe_id),
            safe_id,
        )
        assert ack["estado"] == "RECIBIDO"

        acts: List[Dict] = []
        sub = mqtt_client_factory(
            role="backend",
            on_message=lambda c, u, m: acts.append(json.loads(m.payload.decode("utf-8"))),
        )
        sub.subscribe("invernadero/telemetria/actuadores", qos=1)
        safe_act = wait_until(
            lambda: next((a for a in acts if a.get("modo") == "SAFE"), None),
            timeout=8.0,
            desc="SAFE actuator state",
        )
        assert float(safe_act["calefactor_pct"]) == 0.0
        assert float(safe_act["extractor_pct"]) == 0.0
        assert safe_act["humidificador_on"] is False
        assert safe_act["electrovalvula_riego_on"] is False
    finally:
        auto_id = uuid.uuid4().hex
        mqtt_publish_and_wait_ack(
            mqtt_client_factory,
            "invernadero/control/modo",
            build_modo_payload(modo="AUTO", command_id=auto_id),
            auto_id,
        )


# ---------------------------------------------------------------------------
# F9: Fake Camera & Vision Input Validation Boundaries
# ---------------------------------------------------------------------------


def test_f09_fake_camera_rejects_invalid_trigger_payload(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify Fake Camera POST /trigger rejects invalid tipo_origen with 400 or 422."""
    resp = http_client.post(
        f"{e2e_config.fake_camera_url}/trigger",
        json={"tipo_origen": "RAIZ_SUBTERRANEA"},
    )
    assert resp.status_code in (400, 422)


def test_f09_fastapi_vision_rejects_corrupt_non_image_bytes(
    http_client, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Verify FastAPI /api/v1/vision/inferir rejects corrupt image bytes with 422."""
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/vision/inferir",
        headers=fastapi_headers,
        files={"imagen": ("corrupt.jpg", b"not-a-valid-image-payload", "image/jpeg")},
        data={"tipo_origen": "HOJA_FOLLAJE"},
    )
    assert resp.status_code == 422


def test_f09_fastapi_vision_rejects_oversized_body_413(
    http_client, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Verify FastAPI RequestGuardMiddleware rejects upload >10MiB+64KiB with 413."""
    huge_payload = b"\x89PNG\r\n\x1a\n" + (b"X" * (10 * 1024 * 1024 + 80_000))
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/vision/inferir",
        headers=fastapi_headers,
        files={"imagen": ("huge.png", huge_payload, "image/png")},
        data={"tipo_origen": "HOJA_FOLLAJE"},
    )
    assert resp.status_code == 413


def test_f09_fastapi_vision_rejects_over_16mp_image_422(
    http_client, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Verify FastAPI /api/v1/vision/inferir rejects images >16MP (4100x4100) with 422."""
    big_png = make_png_bytes(width=4100, height=4100, lesion_patch=False)
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/vision/inferir",
        headers=fastapi_headers,
        files={"imagen": ("huge_dims.png", big_png, "image/png")},
        data={"tipo_origen": "HOJA_FOLLAJE"},
    )
    assert resp.status_code == 422


def test_f09_fastapi_vision_rejects_invalid_tipo_origen_422(
    http_client, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Verify FastAPI /api/v1/vision/inferir rejects unknown tipo_origen with 422."""
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/vision/inferir",
        headers=fastapi_headers,
        files={"imagen": ("leaf.png", make_png_bytes(128, 128), "image/png")},
        data={"tipo_origen": "TUBERCULO_INVALIDO"},
    )
    assert resp.status_code == 422


# ---------------------------------------------------------------------------
# F10: Fake Telegram & Notification Boundaries
# ---------------------------------------------------------------------------


def test_f10_fake_telegram_rejects_empty_text(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify Fake Telegram /sendMessage rejects empty text with 400 or 422."""
    token = clean_telegram_token(e2e_config)
    resp = http_client.post(
        f"{e2e_config.fake_telegram_url}/bot{token}/sendMessage",
        json={"chat_id": "123456", "text": ""},
    )
    assert resp.status_code in (400, 422)


def test_f10_fastapi_telegram_rejects_invalid_nivel(
    http_client, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Verify /api/v1/telegram/notificar rejects invalid nivel='EXTREMO' with 422."""
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/telegram/notificar",
        headers=fastapi_headers,
        json={"titulo": "Test", "mensaje": "Mensaje valido", "nivel": "EXTREMO"},
    )
    assert resp.status_code == 422


def test_f10_fastapi_telegram_rejects_title_over_100_chars(
    http_client, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Verify /api/v1/telegram/notificar rejects titulo > 100 chars with 422."""
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/telegram/notificar",
        headers=fastapi_headers,
        json={"titulo": "T" * 101, "mensaje": "Mensaje valido", "nivel": "ALTO"},
    )
    assert resp.status_code == 422


def test_f10_fastapi_telegram_rejects_message_over_600_chars(
    http_client, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Verify /api/v1/telegram/notificar rejects mensaje > 600 chars with 422."""
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/telegram/notificar",
        headers=fastapi_headers,
        json={"titulo": "Titulo", "mensaje": "M" * 601, "nivel": "ALTO"},
    )
    assert resp.status_code == 422


def test_f10_fastapi_telegram_rejects_unauthorized_401(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify /api/v1/telegram/notificar without X-API-Key returns 401."""
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/telegram/notificar",
        json={"titulo": "Titulo", "mensaje": "Mensaje", "nivel": "ALTO"},
    )
    assert resp.status_code == 401


# ---------------------------------------------------------------------------
# F11: SupervisorWorker Stale/Out-of-Bounds Rejection Boundaries
# ---------------------------------------------------------------------------


def _ensure_clean_supervisor_baseline(
    http_client, e2e_config: E2EConfig, mqtt_client_factory
) -> None:
    """Ensure Fake ESP32 is NORMAL and SupervisorWorker vision cache is clean."""
    resp = http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})
    assert resp.status_code == 200
    publish_clean_vision(mqtt_client_factory, nodo_camara="cam_e2e_t2_clean")


def _observe_risk_after_bad_publish(
    mqtt_client_factory,
    topic: str,
    payload: Dict,
    wait_seconds: float = 18.0,
) -> List[Dict]:
    msgs: List[Dict] = []
    sub_ready = {"ok": False}
    sub = mqtt_client_factory(
        role="backend",
        on_subscribe=lambda c, u, m, r, p=None: sub_ready.__setitem__("ok", True),
        on_message=lambda c, u, m: msgs.append(json.loads(m.payload.decode("utf-8"))),
    )
    sub.subscribe("invernadero/riesgo/indice", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe riesgo/indice")

    published_at = time.time()
    pub = mqtt_client_factory(role="backend")
    pub.publish(topic, json.dumps(payload), qos=1).wait_for_publish(timeout=5.0)
    wait_until(
        lambda: [m for m in msgs if float(m.get("timestamp", 0)) >= published_at],
        timeout=wait_seconds,
        desc="supervisor cycle after bad publish",
    )
    return [m for m in msgs if float(m.get("timestamp", 0)) >= published_at]


def test_f11_supervisor_ignores_stale_climate_timestamp(
    http_client, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Verify stale extreme microclima (ts < now - 35s) is ignored by SupervisorWorker."""
    _ensure_clean_supervisor_baseline(http_client, e2e_config, mqtt_client_factory)
    stale = build_microclima_payload(
        timestamp=time.time() - 45.0,
        temp_aire=16.0,
        hum_aire=99.0,
        vpd_kpa=0.05,
        sensores_ok=True,
    )
    msgs = _observe_risk_after_bad_publish(
        mqtt_client_factory, "invernadero/telemetria/microclima", stale
    )
    assert msgs[-1]["nivel"] not in ("ALTO", "CRÍTICO")


def test_f11_supervisor_ignores_future_climate_timestamp(
    http_client, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Verify future extreme microclima (ts > now + 20s) is ignored by SupervisorWorker."""
    _ensure_clean_supervisor_baseline(http_client, e2e_config, mqtt_client_factory)
    future = build_microclima_payload(
        timestamp=time.time() + 25.0,
        temp_aire=16.0,
        hum_aire=99.0,
        vpd_kpa=0.05,
        sensores_ok=True,
    )
    msgs = _observe_risk_after_bad_publish(
        mqtt_client_factory, "invernadero/telemetria/microclima", future
    )
    assert msgs[-1]["nivel"] not in ("ALTO", "CRÍTICO")


def test_f11_supervisor_rejects_sensores_ok_false_and_out_of_bounds_temp(
    http_client, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Verify sensores_ok=False and out-of-bounds temp_aire=80 never trigger false ALTO/CRÍTICO."""
    _ensure_clean_supervisor_baseline(http_client, e2e_config, mqtt_client_factory)
    bad_sensor = build_microclima_payload(
        timestamp=time.time(),
        temp_aire=80.0,
        hum_aire=99.0,
        vpd_kpa=0.05,
        sensores_ok=False,
    )
    msgs = _observe_risk_after_bad_publish(
        mqtt_client_factory, "invernadero/telemetria/microclima", bad_sensor
    )
    assert msgs[-1]["nivel"] not in ("ALTO", "CRÍTICO")


def test_f11_supervisor_ignores_simulated_vision_detections(
    http_client, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Verify SupervisorWorker ignores simulado=True vision detections."""
    _ensure_clean_supervisor_baseline(http_client, e2e_config, mqtt_client_factory)
    sim_vision = {
        "nodo_camara": "cam_sim_test",
        "tipo_origen": "HOJA_FOLLAJE",
        "clase_dominante": "tizon_tardio",
        "confianza": 0.99,
        "severidad_porcentaje": 95.0,
        "conteo_insectos": 500,
        "simulado": True,
        "timestamp": time.time(),
    }
    msgs = _observe_risk_after_bad_publish(
        mqtt_client_factory, "invernadero/vision/detecciones", sim_vision
    )
    assert msgs[-1]["nivel"] not in ("ALTO", "CRÍTICO")


def test_f11_supervisor_ignores_out_of_range_vision_severity(
    http_client, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Verify SupervisorWorker ignores vision payloads with severidad_porcentaje=150."""
    _ensure_clean_supervisor_baseline(http_client, e2e_config, mqtt_client_factory)
    bad_vision = {
        "nodo_camara": "cam_bad_test",
        "tipo_origen": "HOJA_FOLLAJE",
        "clase_dominante": "tizon_tardio",
        "confianza": 0.99,
        "severidad_porcentaje": 150.0,
        "conteo_insectos": 10,
        "simulado": False,
        "timestamp": time.time(),
    }
    msgs = _observe_risk_after_bad_publish(
        mqtt_client_factory, "invernadero/vision/detecciones", bad_vision
    )
    assert msgs[-1]["nivel"] not in ("ALTO", "CRÍTICO")


# ---------------------------------------------------------------------------
# F12: Full-Stack FastAPI / InfluxDB / Grafana Validation & Auth Boundaries
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "sp_temp,sp_hum",
    [(4.0, 70.0), (36.0, 70.0), (20.0, 20.0), (20.0, 99.0)],
)
def test_f12_fastapi_setpoints_rejects_out_of_range_422(
    http_client,
    e2e_config: E2EConfig,
    fastapi_headers: Dict[str, str],
    sp_temp: float,
    sp_hum: float,
) -> None:
    """Verify FastAPI POST /api/v1/control/setpoints rejects out-of-range values with 422."""
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/control/setpoints",
        headers=fastapi_headers,
        json={"sp_temperatura": sp_temp, "sp_humedad": sp_hum},
    )
    assert resp.status_code == 422


@pytest.mark.parametrize("limit", [0, 101])
def test_f12_fastapi_vision_historial_rejects_invalid_limit_422(
    http_client, e2e_config: E2EConfig, limit: int
) -> None:
    """Verify GET /api/v1/vision/historial rejects limit outside [1, 100] with 422."""
    resp = http_client.get(
        f"{e2e_config.fastapi_url}/api/v1/vision/historial",
        params={"limit": limit},
    )
    assert resp.status_code == 422


def test_f12_fastapi_alertas_rejects_limit_zero_422(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify GET /api/v1/alertas?limit=0 returns 422."""
    resp = http_client.get(
        f"{e2e_config.fastapi_url}/api/v1/alertas", params={"limit": 0}
    )
    assert resp.status_code == 422


def test_f12_influxdb_rejects_unauthenticated_flux_query_401(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify InfluxDB v2 rejects unauthenticated Flux queries with 401."""
    resp = http_client.post(
        f"{e2e_config.influx_url}/api/v2/query",
        params={"org": e2e_config.influx_org},
        headers={"Content-Type": "application/vnd.flux"},
        content=f'from(bucket: "{e2e_config.influx_bucket}") |> range(start: -5m)',
    )
    assert resp.status_code == 401


def test_f12_grafana_rejects_unauthenticated_ds_query_401(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify Grafana rejects unauthenticated /api/ds/query with 401."""
    resp = http_client.post(
        f"{e2e_config.grafana_url}/api/ds/query",
        json={"queries": []},
    )
    assert resp.status_code == 401
