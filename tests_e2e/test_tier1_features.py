"""Tier 1 E2E Tests: Isolated happy-path feature verification for F1-F12."""

from __future__ import annotations

import csv
import json
import time
import uuid
from pathlib import Path
from typing import Dict, List

import pytest
import yaml
from dotenv import dotenv_values
from PIL import Image

from tests_e2e.conftest import (
    CLASES_PAPA,
    CORE_SQLITE_TABLES,
    NOTEBOOK_SCRATCH,
    VALID_RISK_LEVELS,
    E2EConfig,
    build_setpoints_payload,
    clean_telegram_token,
    find_ml_docker_image,
    inspect_ipynb_file,
    login_django_client,
    make_jpeg_bytes,
    make_png_bytes,
    mqtt_publish_and_wait_ack,
    publish_clean_vision,
    restore_nominal_esp32,
    run_docker_cmd,
    validate_yolo_classes,
    wait_until,
)

pytestmark = pytest.mark.tier1


def _resolve_data_yaml_dir(project_root: Path, raw_path: str) -> Path:
    data_yaml_dir = project_root / "data"
    candidate_rel = (data_yaml_dir / raw_path).resolve()
    if candidate_rel.exists():
        return candidate_rel
    return (project_root / raw_path).resolve()


# ---------------------------------------------------------------------------
# F1: Path Portability & Config Hygiene
# ---------------------------------------------------------------------------


def test_f01_env_hygiene_required_keys(e2e_config: E2EConfig) -> None:
    """Verify .env defines non-empty security keys, demo=false, and Telegram base URL."""
    env_file = e2e_config.project_root / ".env"
    assert env_file.is_file(), f"Missing .env file at {env_file}"
    vals = dotenv_values(env_file)
    assert vals.get("API_KEY"), "API_KEY must be non-empty in .env"
    assert vals.get("DJANGO_SECRET_KEY"), "DJANGO_SECRET_KEY must be non-empty in .env"
    assert str(vals.get("VISION_DEMO_MODE", "")).lower() == "false"
    assert vals.get("TELEGRAM_API_BASE_URL"), "TELEGRAM_API_BASE_URL must be configured in .env"


def test_f01_data_yaml_portable_and_six_classes(e2e_config: E2EConfig) -> None:
    """Verify data/data.yaml uses portable relative path and exact 6-class CLASES_PAPA."""
    yaml_path = e2e_config.project_root / "data" / "data.yaml"
    assert yaml_path.is_file(), f"Missing {yaml_path}"
    data = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))
    raw_path = str(data.get("path", ""))
    assert raw_path, "data.yaml 'path' must not be empty"
    assert not raw_path.startswith("/home/"), f"Non-portable path in data.yaml: {raw_path}"
    assert data.get("nc") == 6
    assert validate_yolo_classes(data.get("names"))


def test_f01_no_legacy_hardcoded_paths_in_active_files(e2e_config: E2EConfig) -> None:
    """Verify legacy /home/rodrigo/Desktop/IOTtesis path is absent from active files."""
    legacy = "/home/rodrigo/Desktop/IOTtesis"
    scan_roots = [
        e2e_config.project_root / "scripts",
        e2e_config.project_root / "config",
        e2e_config.project_root / "server",
        e2e_config.project_root / "web",
        e2e_config.project_root / "data" / "data.yaml",
        e2e_config.project_root / "docker-compose.yml",
        e2e_config.project_root / "Makefile",
    ]
    offenders: List[str] = []
    for target in scan_roots:
        files = [target] if target.is_file() else list(target.rglob("*"))
        for fpath in files:
            if not fpath.is_file() or "__pycache__" in fpath.parts:
                continue
            if fpath.suffix.lower() in {".png", ".jpg", ".db", ".pt", ".onnx", ".joblib"}:
                continue
            text = fpath.read_text(encoding="utf-8", errors="ignore")
            if legacy in text:
                offenders.append(str(fpath.relative_to(e2e_config.project_root)))
    assert not offenders, f"Legacy hardcoded paths found in: {offenders}"


def test_f01_docker_compose_config_valid(e2e_config: E2EConfig) -> None:
    """Verify docker compose configuration parses cleanly."""
    import subprocess

    proc = subprocess.run(
        ["docker", "compose", "config", "--quiet"],
        cwd=e2e_config.project_root,
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    assert proc.returncode == 0, f"docker compose config failed: {proc.stderr}"


def test_f01_core_service_urls_reachable(http_client, e2e_config: E2EConfig) -> None:
    """Verify core service URLs (FastAPI, Django, InfluxDB, Grafana) respond over HTTP."""
    checks = [
        f"{e2e_config.fastapi_url}/api/v1/health",
        f"{e2e_config.django_url}/accounts/login/",
        f"{e2e_config.influx_url}/health",
        f"{e2e_config.grafana_url}/api/health",
    ]
    for url in checks:
        resp = http_client.get(url)
        assert resp.status_code == 200, f"Expected 200 from {url}, got {resp.status_code}"


# ---------------------------------------------------------------------------
# F2: Auth & SQLite Readiness
# ---------------------------------------------------------------------------


def test_f02_sqlite_exists_and_wal_mode_active(sqlite_ro, e2e_config: E2EConfig) -> None:
    """Verify SQLite database file exists and operates in WAL journal mode."""
    assert e2e_config.sqlite_db_path.is_file()
    mode = sqlite_ro.execute("PRAGMA journal_mode;").fetchone()[0]
    assert str(mode).lower() == "wal"


def test_f02_sqlite_core_tables_present(sqlite_ro) -> None:
    """Verify all 7 core relational application tables exist in SQLite."""
    rows = sqlite_ro.execute(
        "SELECT name FROM sqlite_master WHERE type='table';"
    ).fetchall()
    tables = {row[0] for row in rows}
    missing = [tbl for tbl in CORE_SQLITE_TABLES if tbl not in tables]
    assert not missing, f"Missing SQLite tables: {missing}"


def test_f02_sqlite_experimentos_e1_to_e8_seeded(sqlite_ro) -> None:
    """Verify experimentos_ensayos contains seeded experiments E1 through E8."""
    rows = sqlite_ro.execute(
        "SELECT DISTINCT codigo_experimento FROM experimentos_ensayos;"
    ).fetchall()
    codes = {row[0] for row in rows}
    expected = {f"E{i}" for i in range(1, 9)}
    assert expected.issubset(codes), f"Missing experiments: {sorted(expected - codes)}"


def test_f02_sqlite_operador_iot_staff_active(sqlite_ro, e2e_config: E2EConfig) -> None:
    """Verify auth_user has active staff operator account (operador_iot)."""
    row = sqlite_ro.execute(
        "SELECT username, is_active, is_staff FROM auth_user WHERE username = ?;",
        (e2e_config.django_user,),
    ).fetchone()
    assert row is not None, f"User {e2e_config.django_user} not found in auth_user"
    assert row["is_active"] == 1
    assert row["is_staff"] == 1


def test_f02_django_operador_iot_login_succeeds(http_client, e2e_config: E2EConfig) -> None:
    """Verify operator login via /accounts/login/ succeeds with 302 -> /control-pid/."""
    resp = login_django_client(
        http_client,
        e2e_config.django_url,
        e2e_config.django_user,
        e2e_config.django_password,
    )
    assert resp.status_code in (302, 303)
    assert "/control-pid/" in resp.headers.get("Location", "")


# ---------------------------------------------------------------------------
# F3: Django Web Dashboard Bring-Up (:8080)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "path,expected_text",
    [
        ("/", "AgriControl IoT"),
        ("/control-pid/", "Control PID"),
        ("/vision/", "YOLO11n"),
        ("/gemelo-digital/", "Gemelo Digital"),
        ("/experimentos/", "E1"),
    ],
)
def test_f03_public_dashboard_pages_render(
    http_client, e2e_config: E2EConfig, path: str, expected_text: str
) -> None:
    """Verify all 5 Django dashboard pages return HTTP 200 with expected content."""
    resp = http_client.get(f"{e2e_config.django_url}{path}")
    assert resp.status_code == 200
    assert expected_text in resp.text


def test_f03_experimentos_exportar_csv(http_client, e2e_config: E2EConfig) -> None:
    """Verify /experimentos/exportar-csv/ returns text/csv with E1-E8 rows."""
    resp = http_client.get(f"{e2e_config.django_url}/experimentos/exportar-csv/")
    assert resp.status_code == 200
    assert "text/csv" in resp.headers.get("Content-Type", "")
    assert "Codigo,Nombre Ensayo,Tratamiento" in resp.text
    assert "E1" in resp.text
    assert "E8" in resp.text


def test_f03_api_telemetria_returns_valid_json(http_client, e2e_config: E2EConfig) -> None:
    """Verify Django /api/telemetria/ returns timestamp, estado, and explicacion JSON."""
    resp = http_client.get(f"{e2e_config.django_url}/api/telemetria/")
    assert resp.status_code == 200
    data = resp.json()
    assert "timestamp" in data
    assert "temp_interior" in data["estado"]
    assert "vpd_kpa" in data["estado"]
    assert "score_riesgo" in data["explicacion"]


@pytest.mark.parametrize("metodo", ["OPTUNA", "COHEN_COON", "IMC"])
def test_f03_api_autotune_methods(http_client, e2e_config: E2EConfig, metodo: str) -> None:
    """Verify Django /api/autotune/ returns FOPDT and PID gains for each tuning method."""
    resp = http_client.get(
        f"{e2e_config.django_url}/api/autotune/",
        params={"metodo": metodo},
    )
    assert resp.status_code == 200
    data = resp.json()
    expected_substr = {"OPTUNA": "optuna", "COHEN_COON": "cohen-coon", "IMC": "imc"}[metodo]
    assert expected_substr in str(data.get("metodo", "")).lower()
    for key in ("kp", "ki", "kd", "fopdt"):
        assert key in data
    assert "ganancia_K" in data["fopdt"]
    assert "constante_tau_s" in data["fopdt"]
    assert "retardo_theta_s" in data["fopdt"]


def test_f03_authenticated_media_serves_annotated_image(
    django_session, e2e_config: E2EConfig
) -> None:
    """Verify authenticated /api/subir-imagen/ produces a fetchable /media/<file> image."""
    img_bytes = make_png_bytes(width=256, height=256)
    resp = django_session.post(
        f"{e2e_config.django_url}/api/subir-imagen/",
        files={"imagen": ("leaf_e2e.png", img_bytes, "image/png")},
        data={"tipo_origen": "HOJA_FOLLAJE", "usar_sahi": "false"},
    )
    assert resp.status_code == 200, f"Upload failed: {resp.status_code} {resp.text}"
    payload = resp.json()
    media_rel = payload["ruta_anotada"]
    assert media_rel.startswith("/media/")
    media_resp = django_session.get(f"{e2e_config.django_url}{media_rel}")
    assert media_resp.status_code == 200
    assert media_resp.headers.get("Content-Type", "").startswith("image/")
    assert len(media_resp.content) > 100


# ---------------------------------------------------------------------------
# F4: Dataset Generation & Vision Curation
# ---------------------------------------------------------------------------


def test_f04_fopdt_step_csv_exists_and_schema_valid(e2e_config: E2EConfig) -> None:
    """Verify data/synthetic/prueba_escalon_fopdt.csv exists with required columns."""
    csv_path = e2e_config.project_root / "data" / "synthetic" / "prueba_escalon_fopdt.csv"
    assert csv_path.is_file(), f"Missing {csv_path}"
    with csv_path.open("r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        cols = set(reader.fieldnames or [])
        rows = list(reader)
    assert {"tiempo_segundos", "control_u_pct", "temperatura_medida_c"}.issubset(cols)
    assert len(rows) >= 50


def test_f04_agroclimatic_dataset_exists_and_has_min_rows(e2e_config: E2EConfig) -> None:
    """Verify data/synthetic/dataset_agroclimatico_invernadero.csv has >=2000 rows."""
    csv_path = (
        e2e_config.project_root / "data" / "synthetic" / "dataset_agroclimatico_invernadero.csv"
    )
    assert csv_path.is_file(), f"Missing {csv_path}"
    with csv_path.open("r", encoding="utf-8") as fh:
        reader = csv.reader(fh)
        header = next(reader, [])
        row_count = sum(1 for _ in reader)
    assert len(header) >= 5
    assert row_count >= 2000, f"Expected >=2000 rows, got {row_count}"


def test_f04_yolo_dataset_splits_populated_864_plus(e2e_config: E2EConfig) -> None:
    """Verify data/raw exists and data/dataset_yolo splits have >=864 images."""
    assert (e2e_config.project_root / "data" / "raw").is_dir(), "Missing data/raw directory"
    yolo_root = e2e_config.project_root / "data" / "dataset_yolo"
    total_images = 0
    for split in ("train", "val", "test"):
        img_dir = yolo_root / "images" / split
        lbl_dir = yolo_root / "labels" / split
        assert img_dir.is_dir(), f"Missing {img_dir}"
        assert lbl_dir.is_dir(), f"Missing {lbl_dir}"
        imgs = [p for p in img_dir.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png"}]
        lbls = [p for p in lbl_dir.iterdir() if p.suffix.lower() == ".txt"]
        assert len(imgs) > 0, f"Empty images/{split}"
        assert len(lbls) > 0, f"Empty labels/{split}"
        total_images += len(imgs)
    assert total_images >= 864, f"Expected >=864 YOLO images, got {total_images}"


def test_f04_distribucion_clases_csv_valid(e2e_config: E2EConfig) -> None:
    """Verify data/distribucion_clases_dataset.csv exists and is a non-empty valid CSV."""
    csv_path = e2e_config.project_root / "data" / "distribucion_clases_dataset.csv"
    assert csv_path.is_file(), f"Missing {csv_path}"
    with csv_path.open("r", encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    assert len(rows) >= 2


def test_f04_data_yaml_splits_resolve_and_match_classes(e2e_config: E2EConfig) -> None:
    """Verify data/data.yaml splits resolve to existing populated directories."""
    yaml_path = e2e_config.project_root / "data" / "data.yaml"
    data = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))
    base = _resolve_data_yaml_dir(e2e_config.project_root, str(data["path"]))
    for split_key in ("train", "val", "test"):
        split_dir = base / str(data[split_key])
        assert split_dir.is_dir(), f"Resolved split dir missing: {split_dir}"
        assert any(split_dir.iterdir()), f"Resolved split dir empty: {split_dir}"
    assert validate_yolo_classes(data.get("names"))


# ---------------------------------------------------------------------------
# F5: Python 3.11 ML & Jupyter Runner
# ---------------------------------------------------------------------------


def test_f05_dockerfile_ml_exists_with_python_311(e2e_config: E2EConfig) -> None:
    """Verify docker/Dockerfile.ml exists and targets Python 3.11."""
    dockerfile = e2e_config.project_root / "docker" / "Dockerfile.ml"
    assert dockerfile.is_file(), f"Missing {dockerfile}"
    text = dockerfile.read_text(encoding="utf-8")
    assert "3.11" in text


def test_f05_ml_docker_image_built_and_runnable(e2e_config: E2EConfig) -> None:
    """Verify ML Docker image is built and runs Python 3.11."""
    img = find_ml_docker_image(e2e_config)
    assert img, "No built ML/Jupyter Docker image found via `docker images`"
    proc = run_docker_cmd(["run", "--rm", img, "python", "--version"])
    assert proc.returncode == 0, proc.stderr
    assert "3.11" in (proc.stdout + proc.stderr)


def test_f05_ml_image_imports_vision_and_tuning_libs(e2e_config: E2EConfig) -> None:
    """Verify ML Docker image can import ultralytics, sahi, optuna, onnxruntime."""
    img = find_ml_docker_image(e2e_config)
    assert img, "No built ML/Jupyter Docker image found"
    proc = run_docker_cmd(
        ["run", "--rm", img, "python", "-c", "import ultralytics, sahi, optuna, onnxruntime"]
    )
    assert proc.returncode == 0, f"ML vision/tuning import failed: {proc.stderr}"


def test_f05_ml_image_imports_risk_and_notebook_libs(e2e_config: E2EConfig) -> None:
    """Verify ML Docker image can import xgboost, shap, sklearn, joblib, nbconvert."""
    img = find_ml_docker_image(e2e_config)
    assert img, "No built ML/Jupyter Docker image found"
    proc = run_docker_cmd(
        ["run", "--rm", img, "python", "-c", "import xgboost, shap, sklearn, joblib, nbconvert"]
    )
    assert proc.returncode == 0, f"ML risk/notebook import failed: {proc.stderr}"


def test_f05_fastapi_container_has_vision_packages() -> None:
    """Verify live iot_fastapi_server container has ultralytics and sahi installed."""
    proc = run_docker_cmd(
        ["exec", "iot_fastapi_server", "python", "-c", "import ultralytics, sahi"]
    )
    assert proc.returncode == 0, f"FastAPI container lacks vision libs: {proc.stderr}"


# ---------------------------------------------------------------------------
# F6: Colab Notebooks Execution 01-04
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "nb_name",
    [
        "01_identificacion_pid_fopdt.ipynb",
        "02_curaduria_dataset_vision.ipynb",
        "03_entrenamiento_comparativa_yolo.ipynb",
        "04_modelo_riesgo_fusion_decision.ipynb",
    ],
)
def test_f06_notebooks_01_to_04_executed_without_errors(
    e2e_config: E2EConfig, nb_name: str
) -> None:
    """Verify each project notebook 01-04 is executed with outputs and zero error cells."""
    nb_path = e2e_config.project_root / "notebooks" / nb_name
    assert nb_path.is_file(), f"Missing notebook: {nb_path}"
    report = inspect_ipynb_file(nb_path)
    assert report["valid"], f"{nb_name} is invalid nbformat JSON"
    assert report["cells_with_outputs"] > 0, f"{nb_name} has no executed outputs"
    assert not report["error_outputs"], f"{nb_name} has errors: {report['error_outputs']}"


def test_f06_scratch_notebook_remains_excluded_untouched(e2e_config: E2EConfig) -> None:
    """Verify 00_scratch_pruebas.ipynb remains excluded/unexecuted."""
    nb_path = e2e_config.project_root / "notebooks" / NOTEBOOK_SCRATCH
    assert nb_path.is_file(), f"Missing scratch notebook: {nb_path}"
    report = inspect_ipynb_file(nb_path)
    assert report["valid"]
    assert report["cells_with_outputs"] == 0


def test_f06_notebook_generated_artifacts_exist(e2e_config: E2EConfig) -> None:
    """Verify executed notebooks produced expected CSVs and plots."""
    root = e2e_config.project_root
    assert (root / "data" / "distribucion_clases_dataset.csv").is_file()
    assert (root / "data" / "synthetic" / "metricas_experimentos_e1_e2_e3.csv").is_file()

    fopdt_artifacts = (
        "fig_fopdt_ajuste_escalon.png",
        "fig_comparativa_onoff_vs_pid.png",
        "tabla_comparativa_controladores.csv",
    )
    for fname in fopdt_artifacts:
        candidates = [
            root / fname,
            root / "notebooks" / fname,
            root / "data" / "synthetic" / fname,
            root / "data" / "processed" / fname,
        ]
        assert any(p.is_file() and p.stat().st_size > 0 for p in candidates), (
            f"Missing notebook artifact {fname} in root/notebooks/data"
        )


# ---------------------------------------------------------------------------
# F7: Trained Vision & Risk Models + Metrics
# ---------------------------------------------------------------------------


def test_f07_yolo_pt_weights_exist_and_match_clases_papa(e2e_config: E2EConfig) -> None:
    """Verify yolo11n_papa.pt exists and YOLO model.names matches CLASES_PAPA."""
    pt_path = e2e_config.project_root / "data" / "models" / "yolo11n_papa.pt"
    assert pt_path.is_file() and pt_path.stat().st_size > 100_000
    script = (
        "import json; from ultralytics import YOLO; "
        "m = YOLO('/workspace/data/models/yolo11n_papa.pt'); "
        "print(json.dumps({str(k): v for k, v in m.names.items()}))"
    )
    proc = run_docker_cmd(["exec", "iot_fastapi_server", "python", "-c", script], timeout=45)
    assert proc.returncode == 0, f"YOLO inspect failed: {proc.stderr}"
    names = json.loads(proc.stdout.strip().splitlines()[-1])
    assert validate_yolo_classes(names), f"Unexpected model.names: {names}"


def test_f07_yolo_onnx_model_exists(e2e_config: E2EConfig) -> None:
    """Verify exported ONNX vision model exists and is non-empty."""
    onnx_path = e2e_config.project_root / "data" / "models" / "yolo11n_papa.onnx"
    assert onnx_path.is_file() and onnx_path.stat().st_size > 100_000


def test_f07_yolo_metrics_json_has_required_fields(e2e_config: E2EConfig) -> None:
    """Verify data/models/yolo11n_metrics.json records objective training metrics."""
    metrics_path = e2e_config.project_root / "data" / "models" / "yolo11n_metrics.json"
    assert metrics_path.is_file(), f"Missing {metrics_path}"
    data = json.loads(metrics_path.read_text(encoding="utf-8"))
    required = ("mAP50", "mAP50_95", "precision", "recall", "f1", "epochs", "dataset_size", "latency_ms_cpu")
    for key in required:
        assert key in data, f"Missing {key} in yolo11n_metrics.json"


def test_f07_xgboost_joblib_bundle_and_metrics_valid(e2e_config: E2EConfig) -> None:
    """Verify riesgo_xgboost.joblib bundle keys and riesgo_xgboost_metrics.json."""
    models_dir = e2e_config.project_root / "data" / "models"
    joblib_path = models_dir / "riesgo_xgboost.joblib"
    metrics_path = models_dir / "riesgo_xgboost_metrics.json"
    assert joblib_path.is_file() and joblib_path.stat().st_size > 1000
    assert metrics_path.is_file()

    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    for key in ("roc_auc", "pr_auc", "brier_score", "f1_score", "accuracy"):
        assert key in metrics, f"Missing {key} in riesgo_xgboost_metrics.json"

    img = find_ml_docker_image(e2e_config)
    assert img, "ML image required to inspect joblib bundle"
    script = (
        "import json, joblib; "
        "b = joblib.load('/workspace/data/models/riesgo_xgboost.joblib'); "
        "print(json.dumps({'keys': sorted(b.keys()), 'version': b.get('version')}))"
    )
    proc = run_docker_cmd(
        [
            "run", "--rm",
            "-v", f"{e2e_config.project_root / 'data'}:/workspace/data:ro",
            img, "python", "-c", script,
        ]
    )
    assert proc.returncode == 0, f"Joblib inspect failed: {proc.stderr}"
    info = json.loads(proc.stdout.strip().splitlines()[-1])
    for key in ("model", "calibrator", "scaler", "feature_cols", "threshold", "version"):
        assert key in info["keys"], f"Missing key {key} in riesgo_xgboost.joblib"


def test_f07_fopdt_params_json_valid(e2e_config: E2EConfig) -> None:
    """Verify data/models/fopdt_params.json contains identified FOPDT & Optuna PID params."""
    fopdt_path = e2e_config.project_root / "data" / "models" / "fopdt_params.json"
    assert fopdt_path.is_file(), f"Missing {fopdt_path}"
    data = json.loads(fopdt_path.read_text(encoding="utf-8"))
    for key in ("K", "tau", "theta", "kp", "ki", "kd", "method", "r2_fopdt", "iae_pid"):
        assert key in data, f"Missing {key} in fopdt_params.json"


# ---------------------------------------------------------------------------
# F8: Fake ESP32 Node w/ Full MQTT + FOPDT/Optuna
# ---------------------------------------------------------------------------


def test_f08_fake_esp32_health_endpoint(http_client, e2e_config: E2EConfig) -> None:
    """Verify Fake ESP32 HTTP /health responds 200 OK."""
    resp = http_client.get(f"{e2e_config.fake_esp32_url}/health")
    assert resp.status_code == 200
    assert resp.json().get("status") in ("ok", "online", "healthy")


def test_f08_fake_esp32_publishes_microclima_telemetry(mqtt_client_factory) -> None:
    """Verify Fake ESP32 publishes valid fresh microclima telemetry over MQTT."""
    msgs: List[Dict] = []

    def on_message(client, userdata, msg):
        msgs.append(json.loads(msg.payload.decode("utf-8")))

    client = mqtt_client_factory(role="backend", on_message=on_message)
    client.subscribe("invernadero/telemetria/microclima", qos=1)
    sample = wait_until(lambda: msgs[0] if msgs else None, timeout=8.0, desc="microclima telemetry")
    assert sample["sensores_ok"] is True
    assert abs(time.time() - float(sample["timestamp"])) <= 30.0
    for field in ("temp_aire", "hum_aire", "vpd_kpa", "punto_rocio"):
        assert field in sample


def test_f08_fake_esp32_publishes_pid_and_actuadores(mqtt_client_factory) -> None:
    """Verify Fake ESP32 publishes PID (including sp_hum) and actuators telemetry."""
    pid_msgs: List[Dict] = []
    act_msgs: List[Dict] = []

    def on_message(client, userdata, msg):
        data = json.loads(msg.payload.decode("utf-8"))
        if msg.topic == "invernadero/telemetria/pid":
            pid_msgs.append(data)
        elif msg.topic == "invernadero/telemetria/actuadores":
            act_msgs.append(data)

    client = mqtt_client_factory(role="backend", on_message=on_message)
    client.subscribe("invernadero/telemetria/pid", qos=1)
    client.subscribe("invernadero/telemetria/actuadores", qos=1)
    pid = wait_until(lambda: pid_msgs[0] if pid_msgs else None, timeout=8.0, desc="PID telemetry")
    act = wait_until(lambda: act_msgs[0] if act_msgs else None, timeout=8.0, desc="actuators telemetry")
    assert "sp_hum" in pid
    assert "sp_temp" in pid
    assert "pwm_calefactor" in pid
    assert "calefactor_pct" in act
    assert "extractor_pct" in act


def test_f08_fake_esp32_acks_setpoints_with_command_id(
    http_client, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Verify Fake ESP32 emits control/estado RECIBIDO ACK matching command_id and restores nominal."""
    cmd_id = uuid.uuid4().hex
    payload = build_setpoints_payload(sp_temperatura=20.5, sp_humedad=72.0, command_id=cmd_id)
    try:
        ack = mqtt_publish_and_wait_ack(
            mqtt_client_factory,
            topic_pub="invernadero/control/setpoints",
            payload=payload,
            command_id=cmd_id,
        )
        assert ack["estado"] == "RECIBIDO"
        assert ack["command_id"] == cmd_id
        assert float(ack["sp_temperatura"]) == pytest.approx(20.5, abs=0.1)
    finally:
        restore_nominal_esp32(
            http_client, e2e_config, mqtt_client_factory, restore_setpoints=True
        )


def test_f08_fake_esp32_emits_alerta_on_disturbance_scenario(
    http_client, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Verify Fake ESP32 publishes invernadero/alerta when HELADA disturbance is triggered."""
    alerts: List[Dict] = []
    sub_ready = {"ok": False}

    sub = mqtt_client_factory(
        role="backend",
        on_subscribe=lambda c, u, m, r, p=None: sub_ready.__setitem__("ok", True),
        on_message=lambda c, u, m: alerts.append(json.loads(m.payload.decode("utf-8"))),
    )
    sub.subscribe("invernadero/alerta", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe invernadero/alerta")

    try:
        resp = http_client.post(
            f"{e2e_config.fake_esp32_url}/scenario",
            json={"scenario": "HELADA"},
        )
        assert resp.status_code == 200
        alert = wait_until(
            lambda: alerts[-1] if alerts else None,
            timeout=15.0,
            desc="invernadero/alerta emission on HELADA",
        )
        for key in ("tipo", "severidad", "mensaje", "timestamp"):
            assert key in alert, f"Missing {key} in invernadero/alerta payload: {alert}"
        assert str(alert["tipo"]).strip()
        assert str(alert["severidad"]).strip()
        assert str(alert["mensaje"]).strip()
        assert float(alert["timestamp"]) > 0
    finally:
        http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})


def test_f08_fake_esp32_scenario_switching_all_modes(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify Fake ESP32 /scenario supports NORMAL, HELADA, TEMPORAL_NIEBLA, OLA_CALOR, PLAGA_PULGON."""
    try:
        for mode in ("HELADA", "TEMPORAL_NIEBLA", "OLA_CALOR", "PLAGA_PULGON", "NORMAL"):
            resp = http_client.post(
                f"{e2e_config.fake_esp32_url}/scenario",
                json={"scenario": mode},
            )
            assert resp.status_code == 200, f"Scenario {mode} failed: {resp.status_code} {resp.text}"
    finally:
        http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})


# ---------------------------------------------------------------------------
# F9: Fake Camera / Vision Producer Service
# ---------------------------------------------------------------------------


def test_f09_fake_camera_health_endpoint(http_client, e2e_config: E2EConfig) -> None:
    """Verify Fake Camera HTTP /health responds 200 OK."""
    resp = http_client.get(f"{e2e_config.fake_camera_url}/health")
    assert resp.status_code == 200
    assert resp.json().get("status") in ("ok", "online", "healthy")


def test_f09_fake_camera_trigger_hoja_follaje_real_inference(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify Fake Camera POST /trigger (HOJA_FOLLAJE) performs real non-simulated YOLO inference."""
    resp = http_client.post(
        f"{e2e_config.fake_camera_url}/trigger",
        json={"tipo_origen": "HOJA_FOLLAJE"},
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    res = body.get("resultado", body)
    assert res.get("simulado") is False


def test_f09_fake_camera_trigger_trampa_amarilla_uses_sahi(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify Fake Camera POST /trigger (TRAMPA_AMARILLA) invokes SAHI inference."""
    resp = http_client.post(
        f"{e2e_config.fake_camera_url}/trigger",
        json={"tipo_origen": "TRAMPA_AMARILLA"},
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    res = body.get("resultado", body)
    assert res.get("simulado") is False
    assert res.get("procesado_con_sahi") is True


def test_f09_trigger_records_detection_in_fastapi_history(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify triggered camera detection appears in FastAPI /api/v1/vision/historial."""
    trig = http_client.post(
        f"{e2e_config.fake_camera_url}/trigger",
        json={"tipo_origen": "HOJA_FOLLAJE"},
    )
    assert trig.status_code == 200
    hist = http_client.get(f"{e2e_config.fastapi_url}/api/v1/vision/historial?limit=5")
    assert hist.status_code == 200
    items = hist.json()
    assert len(items) >= 1
    assert any(not bool(item.get("simulado")) for item in items)


def test_f09_fake_camera_trigger_returns_valid_class_and_confidence(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify camera detection returns valid potato taxonomy class and bounded confidence."""
    resp = http_client.post(
        f"{e2e_config.fake_camera_url}/trigger",
        json={"tipo_origen": "HOJA_FOLLAJE"},
    )
    assert resp.status_code == 200
    res = resp.json().get("resultado", resp.json())
    valid_classes = set(CLASES_PAPA.values()) | {"sin_deteccion"}
    assert res.get("clase_detectada") in valid_classes
    assert 0.0 <= float(res.get("confianza", -1.0)) <= 1.0


# ---------------------------------------------------------------------------
# F10: Fake Telegram Bot HTTP Service
# ---------------------------------------------------------------------------


def test_f10_fake_telegram_health_endpoint(http_client, e2e_config: E2EConfig) -> None:
    """Verify Fake Telegram HTTP /health responds 200 OK."""
    resp = http_client.get(f"{e2e_config.fake_telegram_url}/health")
    assert resp.status_code == 200
    assert resp.json().get("status") in ("ok", "online", "healthy")


def test_f10_fake_telegram_get_me_ok(http_client, e2e_config: E2EConfig) -> None:
    """Verify Fake Telegram POST /bot<token>/getMe returns ok=true."""
    token = clean_telegram_token(e2e_config)
    resp = http_client.post(f"{e2e_config.fake_telegram_url}/bot{token}/getMe")
    assert resp.status_code == 200
    assert resp.json().get("ok") is True


def test_f10_fake_telegram_send_message_records_alert(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify Fake Telegram /sendMessage returns ok=true and records alert in /alerts."""
    token = clean_telegram_token(e2e_config)
    marker = f"e2e_msg_{uuid.uuid4().hex[:8]}"
    resp = http_client.post(
        f"{e2e_config.fake_telegram_url}/bot{token}/sendMessage",
        json={"chat_id": "999999", "text": f"Alerta prueba {marker}"},
    )
    assert resp.status_code == 200
    assert resp.json().get("ok") is True
    alerts = http_client.get(f"{e2e_config.fake_telegram_url}/alerts").json()
    assert any(marker in json.dumps(a) for a in alerts)


def test_f10_fake_telegram_send_photo_records_photo_alert(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify Fake Telegram /sendPhoto returns ok=true and stores photo alert."""
    token = clean_telegram_token(e2e_config)
    marker = f"e2e_photo_{uuid.uuid4().hex[:8]}"
    jpg_bytes = make_jpeg_bytes(width=160, height=120)
    resp = http_client.post(
        f"{e2e_config.fake_telegram_url}/bot{token}/sendPhoto",
        data={"chat_id": "999999", "caption": f"Foto {marker}"},
        files={"photo": ("test.jpg", jpg_bytes, "image/jpeg")},
    )
    assert resp.status_code == 200
    assert resp.json().get("ok") is True
    alerts = http_client.get(f"{e2e_config.fake_telegram_url}/alerts").json()
    assert any(marker in json.dumps(a) for a in alerts)


def test_f10_fastapi_telegram_notificar_delivers_to_fake_telegram(
    http_client, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Verify FastAPI /api/v1/telegram/notificar delivers real HTTP alert to Fake Telegram."""
    marker = f"e2e_api_{uuid.uuid4().hex[:8]}"
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/telegram/notificar",
        headers=fastapi_headers,
        json={
            "titulo": f"E2E {marker}",
            "mensaje": f"Mensaje de prueba {marker}",
            "nivel": "ALTO",
        },
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body.get("status") == "sent"
    assert body.get("telegram_response", {}).get("ok") is True
    alerts = http_client.get(f"{e2e_config.fake_telegram_url}/alerts").json()
    assert any(marker in json.dumps(a) for a in alerts)


# ---------------------------------------------------------------------------
# F11: SupervisorWorker Trained XGBoost Risk Integration
# ---------------------------------------------------------------------------


def _verify_supervisor_latched_audit(sqlite_ro) -> None:
    """Verify recent SUPERVISOR setpoint audit & control_publicado when hysteresis is latched."""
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
    assert recent, "Expected recent SUPERVISOR setpoint audit row within 240s"

    pub_rows = sqlite_ro.execute(
        "SELECT variable, valor FROM control_publicado "
        "WHERE variable IN ('sp_temperatura', 'sp_humedad');"
    ).fetchall()
    pub_map = {r["variable"]: float(r["valor"]) for r in pub_rows}
    assert "sp_temperatura" in pub_map and 5.0 <= pub_map["sp_temperatura"] <= 35.0
    assert "sp_humedad" in pub_map and 30.0 <= pub_map["sp_humedad"] <= 95.0


def test_f11_supervisor_publishes_risk_index_with_xgboost(
    http_client, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Verify SupervisorWorker publishes invernadero/riesgo/indice using trained XGBoost."""
    risk_msgs: List[Dict] = []
    sub_ready = {"ok": False}

    sub = mqtt_client_factory(
        role="backend",
        on_subscribe=lambda c, u, m, r, p=None: sub_ready.__setitem__("ok", True),
        on_message=lambda c, u, m: risk_msgs.append(json.loads(m.payload.decode("utf-8"))),
    )
    sub.subscribe("invernadero/riesgo/indice", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe riesgo/indice")

    resp = http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})
    assert resp.status_code == 200

    msg = wait_until(
        lambda: next((m for m in risk_msgs if m.get("datos_validos") is True), None),
        timeout=22.0,
        desc="valid riesgo/indice from live stream",
    )
    assert msg["datos_validos"] is True
    assert msg["nivel"] in VALID_RISK_LEVELS
    assert "xgboost" in str(msg.get("modelo_usado", "")).lower()


def test_f11_supervisor_high_risk_climate_plus_vision_escalates(
    http_client, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Verify TEMPORAL_NIEBLA + severe leaf detection escalates risk to ALTO/CRÍTICO."""
    risk_msgs: List[Dict] = []
    sub_ready = {"ok": False}

    def on_message(client, userdata, msg):
        data = json.loads(msg.payload.decode("utf-8"))
        if data.get("datos_validos") and data.get("nivel") in ("ALTO", "CRÍTICO"):
            risk_msgs.append(data)

    sub = mqtt_client_factory(
        role="backend",
        on_subscribe=lambda c, u, m, r, p=None: sub_ready.__setitem__("ok", True),
        on_message=on_message,
    )
    sub.subscribe("invernadero/riesgo/indice", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe riesgo/indice")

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
                    "nodo_camara": "cam_e2e_f11",
                    "tipo_origen": "HOJA_FOLLAJE",
                    "clase_dominante": "tizon_tardio",
                    "confianza": 0.92,
                    "severidad_porcentaje": 65.0,
                    "conteo_insectos": 0,
                    "simulado": False,
                    "timestamp": time.time(),
                }
            ),
            qos=1,
        ).wait_for_publish(timeout=5.0)
        escalated = wait_until(
            lambda: next(
                (r for r in risk_msgs if float(r.get("timestamp", 0)) >= started_at),
                None,
            ),
            timeout=25.0,
            desc="escalated ALTO/CRÍTICO risk",
        )
        assert 0.0 < float(escalated["score_riesgo"]) <= 1.0
        assert escalated["vision_vigente"] is True
    finally:
        http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})
        publish_clean_vision(mqtt_client_factory, nodo_camara="cam_e2e_f11_reset")


def test_f11_supervisor_critical_risk_dispatches_automatic_setpoints(
    http_client, mqtt_client_factory, sqlite_ro, e2e_config: E2EConfig
) -> None:
    """Verify critical risk triggers automatic setpoints (or verifies recent latched audit)."""
    sp_msgs: List[Dict] = []
    risk_msgs: List[Dict] = []
    sub_ready = {"ok": False}

    def on_message(client, userdata, msg):
        data = json.loads(msg.payload.decode("utf-8"))
        if msg.topic == "invernadero/control/setpoints":
            if "SUPERVISOR" in str(data.get("usuario_origen", "")).upper():
                sp_msgs.append(data)
        elif msg.topic == "invernadero/riesgo/indice":
            risk_msgs.append(data)

    sub = mqtt_client_factory(
        role="backend",
        on_subscribe=lambda c, u, m, r, p=None: sub_ready.__setitem__("ok", True),
        on_message=on_message,
    )
    sub.subscribe("invernadero/control/setpoints", qos=1)
    sub.subscribe("invernadero/riesgo/indice", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe setpoints & riesgo")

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
                    "nodo_camara": "cam_e2e_f11_crit",
                    "tipo_origen": "HOJA_FOLLAJE",
                    "clase_dominante": "tizon_tardio",
                    "confianza": 0.95,
                    "severidad_porcentaje": 90.0,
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
        while not sp_msgs and time.monotonic() < deadline:
            time.sleep(0.2)
        if sp_msgs:
            cmd = sp_msgs[-1]
            assert 5.0 <= float(cmd["sp_temperatura"]) <= 35.0
            assert 30.0 <= float(cmd["sp_humedad"]) <= 95.0
        else:
            _verify_supervisor_latched_audit(sqlite_ro)
    finally:
        restore_nominal_esp32(
            http_client, e2e_config, mqtt_client_factory, restore_setpoints=True
        )
        publish_clean_vision(mqtt_client_factory, nodo_camara="cam_e2e_f11_crit_reset")


def test_f11_supervisor_logs_alarm_in_sqlite(sqlite_ro) -> None:
    """Verify eventos_alarmas table records phytosanitary/vision alarm events."""
    rows = sqlite_ro.execute(
        "SELECT id, tipo_evento, nivel_severidad FROM eventos_alarmas ORDER BY id DESC LIMIT 10;"
    ).fetchall()
    assert len(rows) >= 1, "Expected at least one alarm logged in eventos_alarmas"


def test_f11_supervisor_low_risk_climate_keeps_valid_score(
    http_client, mqtt_client_factory, e2e_config: E2EConfig
) -> None:
    """Verify NORMAL climate + clean vision produces datos_validos=True and score in [0, 1]."""
    risk_msgs: List[Dict] = []
    sub_ready = {"ok": False}

    def on_message(client, userdata, msg):
        data = json.loads(msg.payload.decode("utf-8"))
        if data.get("datos_validos"):
            risk_msgs.append(data)

    sub = mqtt_client_factory(
        role="backend",
        on_subscribe=lambda c, u, m, r, p=None: sub_ready.__setitem__("ok", True),
        on_message=on_message,
    )
    sub.subscribe("invernadero/riesgo/indice", qos=1)
    wait_until(lambda: sub_ready["ok"], timeout=5.0, desc="subscribe riesgo/indice")

    try:
        sc = http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})
        assert sc.status_code == 200
        publish_clean_vision(mqtt_client_factory, nodo_camara="cam_e2e_f11_low")
        started_at = time.time()
        msg = wait_until(
            lambda: next(
                (r for r in risk_msgs if float(r.get("timestamp", 0)) >= started_at),
                None,
            ),
            timeout=22.0,
            desc="valid risk score",
        )
        assert 0.0 <= float(msg["score_riesgo"]) <= 1.0
    finally:
        http_client.post(f"{e2e_config.fake_esp32_url}/scenario", json={"scenario": "NORMAL"})
        publish_clean_vision(mqtt_client_factory, nodo_camara="cam_e2e_f11_low_reset")


# ---------------------------------------------------------------------------
# F12: Vision-Enabled Docker Stack & Full-Stack Bring-Up
# ---------------------------------------------------------------------------


def test_f12_all_six_docker_containers_running_and_healthy() -> None:
    """Verify all 6 expected Docker containers are running (and healthy where defined)."""
    expected = {
        "iot_mosquitto",
        "iot_influxdb",
        "iot_telegraf",
        "iot_grafana",
        "iot_fastapi_server",
        "iot_inference_worker",
    }
    proc = run_docker_cmd(["ps", "--format", "{{.Names}}|{{.Status}}"])
    assert proc.returncode == 0, proc.stderr
    status_map: Dict[str, str] = {}
    for line in proc.stdout.splitlines():
        if "|" in line:
            name, st = line.split("|", 1)
            status_map[name.strip()] = st.strip()
    for name in expected:
        assert name in status_map, f"Container {name} not running"
        assert status_map[name].startswith("Up "), f"Container {name} status: {status_map[name]}"
        if "(healthy)" in status_map[name] or "(unhealthy)" in status_map[name]:
            assert "(healthy)" in status_map[name], f"Container {name} unhealthy: {status_map[name]}"


def test_f12_fastapi_health_mqtt_and_sqlite_connected(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify FastAPI /api/v1/health reports online with MQTT and SQLite connected."""
    resp = http_client.get(f"{e2e_config.fastapi_url}/api/v1/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "online"
    assert data["mqtt_conectado"] is True
    assert data["sqlite_db"] is True


def test_f12_fastapi_real_yolo_sahi_inference(
    http_client, e2e_config: E2EConfig, fastapi_headers: Dict[str, str]
) -> None:
    """Verify FastAPI POST /api/v1/vision/inferir runs real YOLO/SAHI (simulado=False)."""
    png_bytes = make_png_bytes(width=320, height=240)
    resp = http_client.post(
        f"{e2e_config.fastapi_url}/api/v1/vision/inferir",
        headers=fastapi_headers,
        files={"imagen": ("leaf_f12.png", png_bytes, "image/png")},
        data={"nodo_camara": "cam_invernadero_01", "tipo_origen": "HOJA_FOLLAJE", "usar_sahi": "false"},
    )
    assert resp.status_code == 200, resp.text
    res = resp.json()["resultado"]
    assert res["simulado"] is False
    assert res["motor"] in ("yolo", "sahi")
    annotated = Path(res["ruta_imagen_anotada"])
    if not annotated.is_absolute():
        annotated = e2e_config.project_root / annotated
    # Inside container /workspace/data maps to project_root/data
    if str(annotated).startswith("/workspace/"):
        annotated = e2e_config.project_root / str(annotated)[len("/workspace/"):]
    assert annotated.is_file()
    with Image.open(annotated) as im:
        assert im.size[0] > 0 and im.size[1] > 0


def test_f12_influxdb_health_and_telegraf_ingestion(
    http_client, influx_query_api, e2e_config: E2EConfig
) -> None:
    """Verify InfluxDB is healthy and receives Telegraf telemetria points."""
    resp = http_client.get(f"{e2e_config.influx_url}/health")
    assert resp.status_code == 200
    assert resp.json().get("status") == "pass"

    flux = (
        f'from(bucket: "{e2e_config.influx_bucket}") '
        '|> range(start: -15m) '
        '|> filter(fn: (r) => r["_measurement"] == "telemetria") '
        '|> limit(n: 5)'
    )
    tables = influx_query_api.query(flux, org=e2e_config.influx_org)
    count = sum(len(t.records) for t in tables)
    assert count >= 1, "No telemetria points found in InfluxDB within last 15m"


def test_f12_grafana_health_datasource_and_dashboard(
    http_client, e2e_config: E2EConfig
) -> None:
    """Verify Grafana health, InfluxDB_v2 datasource, and invernadero-papa-master dashboard."""
    health = http_client.get(f"{e2e_config.grafana_url}/api/health")
    assert health.status_code == 200
    assert health.json().get("database") == "ok"

    auth = (e2e_config.grafana_user, e2e_config.grafana_password)
    ds = http_client.get(
        f"{e2e_config.grafana_url}/api/datasources/name/InfluxDB_v2",
        auth=auth,
    )
    assert ds.status_code == 200, f"Grafana datasource error: {ds.status_code} {ds.text}"

    dash = http_client.get(
        f"{e2e_config.grafana_url}/api/dashboards/uid/invernadero-papa-master",
        auth=auth,
    )
    assert dash.status_code == 200, f"Grafana dashboard error: {dash.status_code} {dash.text}"


def test_f12_mosquitto_authenticated_pubsub_roundtrip(mqtt_client_factory) -> None:
    """Verify authenticated MQTT pub/sub roundtrip succeeds via Mosquitto."""
    topic = f"invernadero/e2e/ping/{uuid.uuid4().hex[:8]}"
    received: List[str] = []
    sub_ok = {"done": False}

    def on_sub(client, userdata, mid, rc_list, properties=None):
        sub_ok["done"] = True

    def on_msg(client, userdata, msg):
        received.append(msg.payload.decode("utf-8"))

    sub = mqtt_client_factory(role="backend", on_message=on_msg, on_subscribe=on_sub)
    sub.subscribe(topic, qos=1)
    wait_until(lambda: sub_ok["done"], timeout=5.0, desc="subscribe ping topic")

    pub = mqtt_client_factory(role="esp32")
    token = uuid.uuid4().hex
    pub.publish(topic, token, qos=1).wait_for_publish(timeout=5.0)
    got = wait_until(lambda: received[0] if received else None, timeout=5.0, desc="MQTT ping roundtrip")
    assert got == token
