"""Pruebas del pipeline modular de datos (esquemas, Parquet ZSTD out-of-core y anti-fuga)."""

import json

import numpy as np
import pyarrow.parquet as pq
import pytest

from scripts import generar_dataset_agroclimatico as gen_agro
from scripts import pipeline_datos as pd_pipe


def test_validacion_esquema_rangos_y_rechazo_anomalias():
    """Valida dataset agroclimático correcto y rechaza columnas faltantes, NaN, Inf y rangos físicos."""
    df_ok = gen_agro.generar_dataset_invernadero(dias=10, seed=42)
    report_ok = pd_pipe.validar_dataframe_agroclimatico(df_ok, strict=True)
    assert report_ok["valid"] is True
    assert report_ok["rows"] == 240
    assert report_ok["errors"] == []

    # Columna faltante
    with pytest.raises(ValueError, match="Columnas faltantes"):
        pd_pipe.validar_dataframe_agroclimatico(df_ok.drop(columns=["vpd_kpa"]), strict=True)

    # DataFrame vacío
    with pytest.raises(ValueError, match="vacío"):
        pd_pipe.validar_dataframe_agroclimatico(df_ok.iloc[0:0], strict=True)

    # Humedad fuera de rango físico [0, 100]
    df_bad_hum = df_ok.copy()
    df_bad_hum.loc[5, "hum_interior_pct"] = 135.0
    rep_hum = pd_pipe.validar_dataframe_agroclimatico(df_bad_hum, strict=False)
    assert rep_hum["valid"] is False
    assert any("hum_interior_pct" in err for err in rep_hum["errors"])

    # VPD negativo y NaN en temperatura
    df_bad_nan = df_ok.copy()
    df_bad_nan.loc[0, "vpd_kpa"] = -0.25
    df_bad_nan.loc[1, "temp_interior_c"] = np.nan
    with pytest.raises(ValueError):
        pd_pipe.validar_dataframe_agroclimatico(df_bad_nan, strict=True)

    # Valor no binario en riesgo_infeccion_gt
    df_bad_bin = df_ok.copy()
    df_bad_bin.loc[2, "riesgo_infeccion_gt"] = 2
    rep_bin = pd_pipe.validar_dataframe_agroclimatico(df_bad_bin, strict=False)
    assert rep_bin["valid"] is False
    assert any("valores no binarios" in err for err in rep_bin["errors"])

    # Timestamp inválido
    df_bad_ts = df_ok.copy()
    df_bad_ts["timestamp"] = df_bad_ts["timestamp"].astype(str)
    df_bad_ts.loc[0, "timestamp"] = "fecha-invalida"
    rep_ts = pd_pipe.validar_dataframe_agroclimatico(df_bad_ts, strict=False)
    assert rep_ts["valid"] is False
    assert any("timestamp" in err for err in rep_ts["errors"])


def test_validacion_payloads_json_contratos():
    """Valida contratos Pydantic de microclima, PID y visión (incluyendo invariante semántico)."""
    m = pd_pipe.validar_payload_json("microclima", {
        "nodo_id": "esp32_01",
        "temp_aire": 18.4,
        "hum_aire": 76.2,
        "vpd_kpa": 0.51,
    })
    assert m.nodo_id == "esp32_01"

    p = pd_pipe.validar_payload_json("pid", {
        "nodo_id": "esp32_01",
        "sp_temp": 19.0,
        "pv_temp": 18.2,
        "error": 0.8,
        "cv_salida": 22.5,
    })
    assert p.sp_temp == 19.0

    with pytest.raises(ValueError):
        pd_pipe.validar_payload_json("vision", {
            "clase_detectada": "tizon_tardio",
            "confianza": 0.85,
            "bbox_json": "[]",
            "severidad_disponible": True,
            "tarea_modelo": "detect",
            "semantica_cajas": "whole_leaf",
        })


def test_conversion_csv_parquet_zstd_streaming_out_of_core(tmp_path):
    """Convierte CSV a Parquet ZSTD por chunks y verifica equivalencia estadística out-of-core."""
    df_multi = gen_agro.generar_dataset_multinodo(dias=10, scale_nodos=2, seed=42)
    csv_path = tmp_path / "agro_480.csv"
    pq_path = tmp_path / "agro_480.parquet"
    df_multi.to_csv(csv_path, index=False)

    conv = pd_pipe.convertir_csv_a_parquet(
        csv_path,
        pq_path,
        compression="zstd",
        chunk_size=100,
        validate=True,
    )
    assert conv["rows_written"] == 480
    assert conv["chunks"] == 5
    assert pq_path.is_file()
    assert conv["parquet_bytes"] > 0
    assert conv["compression_ratio"] > 0

    meta = pq.read_metadata(pq_path)
    assert meta.num_rows == 480
    assert meta.row_group(0).column(0).compression.upper() == "ZSTD"

    agg_csv = pd_pipe.procesar_por_chunks(csv_path, chunk_size=100, strict=True)
    agg_pq = pd_pipe.procesar_por_chunks(pq_path, chunk_size=100, strict=True)
    assert agg_csv["valid"] is True
    assert agg_pq["valid"] is True
    assert agg_csv["rows_total"] == agg_pq["rows_total"] == 480
    assert agg_csv["riesgo_alto_rows"] == agg_pq["riesgo_alto_rows"]
    assert agg_csv["columns"]["temp_interior_c"] == agg_pq["columns"]["temp_interior_c"]
    assert agg_csv["columns"]["vpd_kpa"] == agg_pq["columns"]["vpd_kpa"]

    # Projection pushdown
    df_proj = pd_pipe.leer_dataset(pq_path, columns=["nodo_id", "temp_interior_c"])
    assert list(df_proj.columns) == ["nodo_id", "temp_interior_c"]
    assert len(df_proj) == 480
    assert np.allclose(df_proj["temp_interior_c"].to_numpy(), df_multi["temp_interior_c"].to_numpy())


def test_anti_fuga_imagenes_sha256_y_temporal(tmp_path):
    """Detecta duplicados exactos por SHA-256 entre splits y fugas temporales/target."""
    img_root = tmp_path / "dataset_img"
    for split, payload in (("train", b"img-train-01"), ("val", b"img-val-01"), ("test", b"img-test-01")):
        split_dir = img_root / split / "tizon_tardio"
        split_dir.mkdir(parents=True, exist_ok=True)
        (split_dir / f"{split}.jpg").write_bytes(payload)

    clean_res = pd_pipe.verificar_fuga_imagenes(img_root)
    assert clean_res["exact_duplicate_leakage"] is False
    assert clean_res["unique_images"] == {"train": 1, "val": 1, "test": 1}

    # Copiar exactamente la imagen de train hacia test bajo otro nombre
    (img_root / "test" / "tizon_tardio" / "renombrada_duplicada.png").write_bytes(b"img-train-01")
    leak_res = pd_pipe.verificar_fuga_imagenes(img_root)
    assert leak_res["exact_duplicate_leakage"] is True
    assert leak_res["cross_split_duplicates"]["train_test"] == 1

    # Fuga temporal
    df = gen_agro.generar_dataset_invernadero(dias=10, seed=42)
    temp_ok = pd_pipe.verificar_fuga_temporal(df, feature_cols=["temp_interior_c", "vpd_kpa"])
    assert temp_ok["leakage_free"] is True

    temp_target_leak = pd_pipe.verificar_fuga_temporal(df, feature_cols=["temp_interior_c", "blight_units_7d"])
    assert temp_target_leak["leakage_free"] is False

    df_shuffled = df.sample(frac=1.0, random_state=42).reset_index(drop=True)
    temp_order_leak = pd_pipe.verificar_fuga_temporal(df_shuffled)
    assert temp_order_leak["leakage_free"] is False


def test_pipeline_datos_cli_end_to_end(tmp_path, capsys):
    """Ejecuta subcomandos CLI de pipeline_datos.py (convert, validate, check-leakage, validate-json)."""
    df = gen_agro.generar_dataset_invernadero(dias=5, seed=42)
    csv_file = tmp_path / "cli_sample.csv"
    pq_file = tmp_path / "cli_sample.parquet"
    df.to_csv(csv_file, index=False)

    assert pd_pipe.main(["convert", str(csv_file), str(pq_file), "--compression", "zstd", "--chunk-size", "60"]) == 0
    assert pd_pipe.main(["validate", str(pq_file), "--chunk-size", "60"]) == 0
    assert pd_pipe.main(["check-leakage", str(pq_file), "--mode", "temporal"]) == 0
    assert pd_pipe.main([
        "validate-json",
        "--type", "microclima",
        "--json", json.dumps({"nodo_id": "n1", "temp_aire": 17.5, "hum_aire": 80.0, "vpd_kpa": 0.4}),
    ]) == 0
    captured = capsys.readouterr()
    assert '"rows_written": 120' in captured.out
