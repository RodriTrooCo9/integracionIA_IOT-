"""Pruebas de regresión científica (Modo Tesis) y mejoras MLOps."""

import json
import os
import pickle
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from scripts import (
    ejecutar_fase4_evaluacion_vision as fase4,
    ejecutar_fase5_riesgo_fusion as fase5,
    generar_dataset_agroclimatico as gen_agro,
    tracking_experimentos as tracking,
)

ROOT = Path(__file__).resolve().parent.parent
MAIN_DATA_DIR = Path("/home/rodrigo/Desktop/IOTtesis/data")


def _resolve_data_dir() -> Path:
    env_dir = os.getenv("BASE_DIR_DATA")
    if env_dir and Path(env_dir).is_dir():
        return Path(env_dir)
    if MAIN_DATA_DIR.is_dir():
        return MAIN_DATA_DIR
    return ROOT / "data"


def _preparar_dataset_csv(tmp_path: Path) -> Path:
    """Usa el CSV oficial si existe o lo regenera de forma determinista en tmp_path."""
    data_dir = _resolve_data_dir()
    real_csv = data_dir / "synthetic" / "dataset_agroclimatico_invernadero.csv"
    if real_csv.is_file():
        return real_csv.parent
    synth_dir = tmp_path / "synthetic_input"
    synth_dir.mkdir(parents=True, exist_ok=True)
    df = gen_agro.generar_dataset_invernadero(dias=90, seed=42)
    df.to_csv(synth_dir / "dataset_agroclimatico_invernadero.csv", index=False)
    return synth_dir


def test_generar_dataset_agroclimatico_reproducibilidad_tesis(tmp_path):
    """Genera exactamente 2160 filas deterministas idénticas al dataset de tesis."""
    df_a = gen_agro.generar_dataset_invernadero(dias=90, seed=42)
    df_b = gen_agro.generar_dataset_invernadero(dias=90, seed=42)

    assert df_a.shape == (2160, 16)
    assert df_a.equals(df_b)
    assert int((df_a["riesgo_infeccion_gt"] == 0).sum()) == 1238
    assert int((df_a["riesgo_infeccion_gt"] == 1).sum()) == 922

    real_csv = _resolve_data_dir() / "synthetic" / "dataset_agroclimatico_invernadero.csv"
    if real_csv.is_file():
        df_real = pd.read_csv(real_csv)
        assert df_real.shape == (2160, 16)
        assert list(df_real.columns) == list(df_a.columns)
        assert df_a["timestamp"].astype(str).tolist() == df_real["timestamp"].astype(str).tolist()
        for col in df_a.columns:
            if col == "timestamp":
                continue
            assert np.allclose(df_a[col].to_numpy(dtype=float), df_real[col].to_numpy(dtype=float), atol=1e-6)

    df_multi = gen_agro.generar_dataset_multinodo(dias=90, scale_nodos=3, seed=42)
    assert df_multi.shape == (6480, 17)
    assert df_multi["nodo_id"].nunique() == 3


def test_fase5_modo_tesis_metricas_exactas(tmp_path):
    """Modo tesis reproduce XGBoost Calibrado ROC-AUC=0.7123 y Brier=0.1878."""
    data_dir = _preparar_dataset_csv(tmp_path)
    out_dir = tmp_path / "fase5_tesis_out"

    rc = fase5.main(["--modo", "tesis", "--data-dir", str(data_dir), "--out-dir", str(out_dir)])
    assert rc == 0

    metrics_csv = out_dir / "metricas_experimentos_fase5_riesgo.csv"
    assert metrics_csv.is_file()
    df_m = pd.read_csv(metrics_csv)

    row_xgb = df_m.loc[df_m["Modelo"] == "XGBoost (Calibrado)"].iloc[0]
    assert row_xgb["ROC-AUC"] == pytest.approx(0.7123, abs=1e-4)
    assert row_xgb["Brier Score"] == pytest.approx(0.1878, abs=1e-4)
    assert row_xgb["PR-AUC"] == pytest.approx(0.7641, abs=1e-4)
    assert row_xgb["F1-Score"] == pytest.approx(0.6497, abs=1e-4)
    assert row_xgb["Seleccionado"] == "SI (Ganador)"

    row_bm = df_m.loc[df_m["Modelo"] == "BlightManager (Wallin 1962)"].iloc[0]
    assert row_bm["ROC-AUC"] == pytest.approx(1.0, abs=1e-4)
    assert row_bm["Brier Score"] == pytest.approx(0.0105, abs=1e-4)

    fig_dir = out_dir / "figuras"
    expected_figs = [
        "fig_blightmanager_vs_ml_roc.png",
        "fig_curvas_calibracion_probabilidad.png",
        "fig_shap_importancia_bioclimatica.png",
        "fig_simulacion_fusion_lazo_externo.png",
    ]
    for fig_name in expected_figs:
        assert (fig_dir / fig_name).is_file()


def test_fase5_modo_mejorado_export_en_tmp(tmp_path):
    """Modo mejorado ejecuta TimeSeriesSplit, tracking SQLite y exporta bundle en /tmp."""
    data_dir = _preparar_dataset_csv(tmp_path)
    out_dir = tmp_path / "fase5_mejorado_out"
    export_pkl = tmp_path / "xgb_riesgo_mejorado.pkl"
    track_db = tmp_path / "tracking_fase5.db"

    rc = fase5.main([
        "--modo", "mejorado",
        "--data-dir", str(data_dir),
        "--out-dir", str(out_dir),
        "--export-model", str(export_pkl),
        "--tracking-db", str(track_db),
        "--cv-folds", "3",
        "--tune-optuna-trials", "0",
        "--lstm-epochs", "3",
        "--lstm-patience", "2",
    ])
    assert rc == 0
    assert export_pkl.is_file()
    assert (out_dir / "metricas_fase5_mejorado.csv").is_file()
    resumen_path = out_dir / "resumen_fase5_mejorado.json"
    assert resumen_path.is_file()

    resumen = json.loads(resumen_path.read_text(encoding="utf-8"))
    assert resumen["modo"] == "mejorado"
    assert resumen["n_total"] == 2160
    assert resumen["n_test"] == 432
    assert 0.5 <= resumen["xgboost_test"]["roc_auc"] <= 1.0
    assert 0.0 <= resumen["xgboost_test"]["brier"] <= 0.5

    bundle = pickle.loads(export_pkl.read_bytes())
    assert {"xgb_model", "calibrator", "scaler", "feature_cols", "metadata"} <= set(bundle)
    assert len(bundle["feature_cols"]) == 24
    assert bundle["metadata"]["seed"] == 42

    tracker = tracking.ExperimentTracker(track_db)
    runs = tracker.list_runs(experiment_name="fase5_riesgo_mejorado")
    assert len(runs) == 1
    assert runs[0]["status"] == "FINISHED"
    assert "xgb_test_brier" in runs[0]["latest_metrics"]

    with pytest.raises(ValueError):
        fase5._assert_safe_mejorado_output(ROOT / "data" / "synthetic", None)


def test_fase4_source_colab_lee_verificacion_json(tmp_path):
    """fase4 --source colab parsea verificacion.json y genera CSV y figura."""
    fake_verif = tmp_path / "verificacion.json"
    fake_verif.write_text(
        json.dumps({
            "models": [
                {
                    "run": "yolo26n_plantvillage_classify",
                    "task": "classify",
                    "family": "yolo26",
                    "epochs_csv": 25,
                    "validation": {"metrics/accuracy_top1": 1.0},
                    "test": {"metrics/accuracy_top1": 1.0},
                    "weights_sha256": "abc123",
                },
                {
                    "run": "yolo26n_plantdoc_detect",
                    "task": "detect",
                    "family": "yolo26",
                    "epochs_csv": 40,
                    "validation": {
                        "metrics/precision(B)": 0.469,
                        "metrics/recall(B)": 0.7453,
                        "metrics/mAP50(B)": 0.6343,
                        "metrics/mAP50-95(B)": 0.4699,
                    },
                    "test": {
                        "metrics/mAP50(B)": 0.4926,
                        "metrics/mAP50-95(B)": 0.3216,
                    },
                    "weights_sha256": "def456",
                },
            ]
        }),
        encoding="utf-8",
    )

    out_tmp = tmp_path / "fase4_colab_tmp"
    rc = fase4.main([
        "--source", "colab",
        "--verificacion-json", str(fake_verif),
        "--out-dir", str(out_tmp),
    ])
    assert rc == 0
    csv_tmp = out_tmp / "metricas_pilotos_colab.csv"
    assert csv_tmp.is_file()
    assert (out_tmp / "fig_colab_detect_validacion.png").is_file()
    df_tmp = pd.read_csv(csv_tmp)
    assert list(df_tmp["Run"]) == ["yolo26n_plantvillage_classify", "yolo26n_plantdoc_detect"]

    real_verif = _resolve_data_dir() / "models" / "entrenados_colab" / "verificacion.json"
    if real_verif.is_file():
        out_real = tmp_path / "fase4_colab_real"
        rc_real = fase4.main([
            "--source", "colab",
            "--verificacion-json", str(real_verif),
            "--out-dir", str(out_real),
        ])
        assert rc_real == 0
        df_real = pd.read_csv(out_real / "metricas_pilotos_colab.csv")
        assert len(df_real) == 3
        det = df_real.loc[df_real["Run"] == "yolo26n_plantdoc_detect"].iloc[0]
        assert det["Val_mAP50"] == pytest.approx(0.6343, abs=1e-4)
        assert det["Test_mAP50"] == pytest.approx(0.4926, abs=1e-4)
        cls_row = df_real.loc[df_real["Run"] == "yolo26n_plantvillage_classify"].iloc[0]
        assert cls_row["Val_Primary"] == pytest.approx(1.0, abs=1e-4)


def test_fase4_source_tesis_preserva_metricas(tmp_path):
    """fase4 --source tesis preserva exactamente los resultados de E1, E2, E3."""
    out_dir = tmp_path / "fase4_tesis_out"
    rc = fase4.main(["--source", "tesis", "--out-dir", str(out_dir)])
    assert rc == 0
    df = pd.read_csv(out_dir / "metricas_experimentos_e1_e2_e3.csv")
    assert len(df) == 6
    assert df.loc[df["Modelo"].str.contains("YOLO11n \\(Ultralytics\\)"), "mAP50"].iloc[0] == pytest.approx(0.884)
    assert df.loc[df["Modelo"].str.contains("SAHI"), "mAP50"].iloc[0] == pytest.approx(0.856)


def test_tracking_experimentos_sqlite_temporal(tmp_path):
    """ExperimentTracker registra corridas, métricas, artefactos SHA-256 y exporta JSON."""
    db_path = tmp_path / "exp_tracker.db"
    artifact_file = tmp_path / "modelo_dummy.bin"
    artifact_file.write_bytes(b"weights-payload-v1")

    tracker = tracking.ExperimentTracker(db_path)
    with tracker.run("qa_suite", run_name="run_ok", seed=42, tags={"phase": "3"}) as run_id:
        tracker.log_params(run_id, {"lr": 0.05, "nested": {"k": 1}})
        tracker.log_metric(run_id, "loss", 0.42, step=1)
        tracker.log_metrics(run_id, {"brier": 0.1878, "roc_auc": 0.7123}, step=2)
        tracker.log_artifact(run_id, artifact_file)

    details = tracker.get_run(run_id)
    assert details["status"] == "FINISHED"
    assert details["seed"] == 42
    assert details["params"]["lr"] == "0.05"
    assert details["latest_metrics"]["brier"] == pytest.approx(0.1878)
    assert len(details["metrics_history"]) == 3
    assert len(details["artifacts"]) == 1
    assert details["artifacts"][0]["size_bytes"] == len(b"weights-payload-v1")
    assert details["artifacts"][0]["sha256"] == tracking.file_sha256(artifact_file)

    with pytest.raises(RuntimeError):
        with tracker.run("qa_suite", run_name="run_fail") as fail_id:
            raise RuntimeError("fallo controlado")
    assert tracker.get_run(fail_id)["status"] == "FAILED"

    out_json = tmp_path / "exported_runs.json"
    assert tracking.main(["--db", str(db_path), "export", "--out", str(out_json)]) == 0
    exported = json.loads(out_json.read_text(encoding="utf-8"))
    assert len(exported["runs"]) == 2
