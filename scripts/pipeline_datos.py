#!/usr/bin/env python3
"""
Pipeline Modular de Datos en Capas (Validación, Out-of-Core, Parquet, Anti-Fuga)
Proyecto de Tesis: Sistema Integrado IoT-PID-IA para Invernadero de Papa (La Paz, Bolivia)

Capas:
  1. Validación estricta de esquemas, tipos, rangos físicos y contratos JSON (Pydantic + PyArrow).
  2. Procesamiento out-of-core por chunks (CSV chunksize / Parquet RecordBatch) con memoria O(chunk_size).
  3. Conversión streaming CSV <-> Parquet (PyArrow) con compresión ZSTD / Snappy.
  4. Verificador de integridad y fuga de datos (data leakage) en particiones train/val/test.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Literal, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

BASE_DIR = Path(__file__).resolve().parent.parent

# ==============================================================================
# 1. CONTRATOS DE ESQUEMA, RANGOS FÍSICOS Y PAYLOADS JSON
# ==============================================================================

AGROCLIMA_REQUIRED_COLUMNS: List[str] = [
    "timestamp",
    "temp_exterior_c",
    "radiacion_solar_wm2",
    "temp_interior_c",
    "hum_interior_pct",
    "temp_suelo_c",
    "hum_suelo_pct",
    "vpd_kpa",
    "punto_rocio_c",
    "hoja_humeda_bin",
    "lwh_continuo_horas",
    "grados_hora",
    "blight_units_7d",
    "vision_severidad_foliar_pct",
    "vision_conteo_trampa_amarilla",
    "riesgo_infeccion_gt",
]

AGROCLIMA_OPTIONAL_COLUMNS: List[str] = ["nodo_id"]

# Rangos físicos plausibles para invernadero altoandino (La Paz, ~3600 msnm)
PHYSICAL_RANGES: Dict[str, Tuple[float, float]] = {
    "temp_exterior_c": (-15.0, 45.0),
    "radiacion_solar_wm2": (0.0, 1400.0),
    "temp_interior_c": (-5.0, 55.0),
    "hum_interior_pct": (0.0, 100.0),
    "temp_suelo_c": (-5.0, 50.0),
    "hum_suelo_pct": (0.0, 100.0),
    "vpd_kpa": (0.0, 10.0),
    "punto_rocio_c": (-20.0, 45.0),
    "hoja_humeda_bin": (0.0, 1.0),
    "lwh_continuo_horas": (0.0, 2160.0),
    "grados_hora": (0.0, 50.0),
    "blight_units_7d": (0.0, 672.0),
    "vision_severidad_foliar_pct": (0.0, 100.0),
    "vision_conteo_trampa_amarilla": (0.0, 10000.0),
    "riesgo_infeccion_gt": (0.0, 1.0),
}

BINARY_COLUMNS = ("hoja_humeda_bin", "riesgo_infeccion_gt")

CLASES_PAPA_VALIDAS = {
    "tizon_tardio",
    "tizon_temprano",
    "hoja_sana",
    "mosca_minadora",
    "pulgon",
    "polilla_papa",
    "sin_deteccion",
}

TARGET_LEAKAGE_COLUMNS = {"blight_units_7d", "riesgo_infeccion_gt"}


def build_agroclima_arrow_schema(include_nodo_id: bool = False) -> pa.Schema:
    """Construye el esquema PyArrow explícito para series agroclimáticas."""
    fields = []
    if include_nodo_id:
        fields.append(pa.field("nodo_id", pa.string(), nullable=False))
    fields.extend([
        pa.field("timestamp", pa.timestamp("ns"), nullable=False),
        pa.field("temp_exterior_c", pa.float64(), nullable=False),
        pa.field("radiacion_solar_wm2", pa.float64(), nullable=False),
        pa.field("temp_interior_c", pa.float64(), nullable=False),
        pa.field("hum_interior_pct", pa.float64(), nullable=False),
        pa.field("temp_suelo_c", pa.float64(), nullable=False),
        pa.field("hum_suelo_pct", pa.float64(), nullable=False),
        pa.field("vpd_kpa", pa.float64(), nullable=False),
        pa.field("punto_rocio_c", pa.float64(), nullable=False),
        pa.field("hoja_humeda_bin", pa.int64(), nullable=False),
        pa.field("lwh_continuo_horas", pa.float64(), nullable=False),
        pa.field("grados_hora", pa.float64(), nullable=False),
        pa.field("blight_units_7d", pa.float64(), nullable=False),
        pa.field("vision_severidad_foliar_pct", pa.float64(), nullable=False),
        pa.field("vision_conteo_trampa_amarilla", pa.int64(), nullable=False),
        pa.field("riesgo_infeccion_gt", pa.int64(), nullable=False),
    ])
    return pa.schema(fields)


class TelemetriaMicroclimaPayload(BaseModel):
    """Contrato JSON para mensajes MQTT `invernadero/telemetria/microclima`."""

    model_config = ConfigDict(extra="allow")

    nodo_id: str = Field(..., min_length=1, max_length=64)
    zona: Optional[str] = Field(default="zona_a_central")
    timestamp_ms: Optional[int] = Field(default=None, ge=0)
    temp_aire: float = Field(..., ge=-10.0, le=60.0)
    hum_aire: float = Field(..., ge=0.0, le=100.0)
    temp_suelo: Optional[float] = Field(default=None, ge=-10.0, le=55.0)
    hum_suelo: Optional[float] = Field(default=None, ge=0.0, le=100.0)
    luz_lux: Optional[float] = Field(default=None, ge=0.0, le=200000.0)
    vpd_kpa: float = Field(..., ge=0.0, le=10.0)
    punto_rocio: Optional[float] = Field(default=None, ge=-25.0, le=50.0)
    sensores_ok: Optional[bool] = Field(default=True)


class TelemetriaPIDPayload(BaseModel):
    """Contrato JSON para mensajes MQTT `invernadero/telemetria/pid`."""

    model_config = ConfigDict(extra="allow")

    nodo_id: str = Field(..., min_length=1, max_length=64)
    timestamp_ms: Optional[int] = Field(default=None, ge=0)
    variable: str = Field(default="TEMPERATURA")
    sp_temp: float = Field(..., ge=5.0, le=35.0)
    pv_temp: float = Field(..., ge=-10.0, le=60.0)
    error: float = Field(..., ge=-60.0, le=60.0)
    cv_salida: float = Field(..., ge=-100.0, le=100.0)
    pwm_calefactor: float = Field(default=0.0, ge=0.0, le=100.0)
    pwm_extractor: float = Field(default=0.0, ge=0.0, le=100.0)
    modo: str = Field(default="AUTO")


class DeteccionVisionPayload(BaseModel):
    """Contrato JSON de salida de visión (`vision_service.procesar_imagen` / API)."""

    model_config = ConfigDict(extra="allow")

    clase_detectada: str
    confianza: float = Field(..., ge=0.0, le=1.0)
    bbox_json: str
    conteo_insectos: int = Field(default=0, ge=0)
    severidad_porcentaje: float = Field(default=0.0, ge=0.0, le=100.0)
    severidad_disponible: bool = False
    conteo_disponible: bool = False
    apto_supervision: bool = False
    simulado: bool = False
    tarea_modelo: Literal["detect", "classify", "colorimetria_hsv_trampa"] = "detect"
    semantica_cajas: Literal["unknown", "whole_leaf", "lesion", "none"] = "unknown"
    tiempo_inferencia_ms: float = Field(default=0.0, ge=0.0)
    procesado_con_sahi: bool = False

    @field_validator("clase_detectada")
    @classmethod
    def check_clase_papa(cls, val: str) -> str:
        if val not in CLASES_PAPA_VALIDAS:
            raise ValueError(f"clase_detectada '{val}' fuera del dominio cerrado {sorted(CLASES_PAPA_VALIDAS)}")
        return val

    @field_validator("bbox_json")
    @classmethod
    def check_bbox_json_list(cls, val: str) -> str:
        try:
            parsed = json.loads(val)
        except json.JSONDecodeError as exc:
            raise ValueError(f"bbox_json inválido: {exc}") from exc
        if not isinstance(parsed, list):
            raise ValueError("bbox_json debe serializar una lista JSON")
        return val

    @model_validator(mode="after")
    def check_semantic_invariants(self) -> "DeteccionVisionPayload":
        # Invariante del contrato de tesis: never report lesion severity from whole_leaf/unknown/classify
        if self.tarea_modelo == "classify" or self.semantica_cajas in {"whole_leaf", "unknown"}:
            if self.severidad_disponible:
                raise ValueError(
                    "Violación de contrato: severidad_disponible debe ser False para classify/whole_leaf/unknown"
                )
        return self


def validar_payload_json(tipo: str, payload: Dict[str, Any]) -> BaseModel:
    """Valida un diccionario JSON contra el contrato Pydantic correspondiente."""
    mapping = {
        "microclima": TelemetriaMicroclimaPayload,
        "pid": TelemetriaPIDPayload,
        "vision": DeteccionVisionPayload,
    }
    if tipo not in mapping:
        raise ValueError(f"Tipo de payload desconocido '{tipo}'. Válidos: {sorted(mapping)}")
    return mapping[tipo].model_validate(payload)


def _validar_rangos_numericos(df: pd.DataFrame, errors: List[str]) -> None:
    """Verifica ausencia de nulos/infinitos, rangos físicos y valores binarios."""
    for col, (low, high) in PHYSICAL_RANGES.items():
        ser = pd.to_numeric(df[col], errors="coerce")
        n_na = int(ser.isna().sum())
        if n_na > 0:
            errors.append(f"{col}: {n_na} valores nulos o no numéricos")
            continue
        arr = ser.to_numpy(dtype=np.float64)
        if not np.isfinite(arr).all():
            errors.append(f"{col}: contiene valores Inf/-Inf")
            continue
        below = int((arr < low).sum())
        above = int((arr > high).sum())
        if below > 0 or above > 0:
            errors.append(
                f"{col}: fuera de rango físico [{low}, {high}] "
                f"(below={below}, above={above}, min={arr.min():.3f}, max={arr.max():.3f})"
            )

    for bcol in BINARY_COLUMNS:
        if bcol in df.columns:
            ser = pd.to_numeric(df[bcol], errors="coerce").dropna()
            invalid_vals = set(ser.unique()) - {0, 1, 0.0, 1.0}
            if invalid_vals:
                errors.append(f"{bcol}: valores no binarios {sorted(invalid_vals)}")


def _validar_coherencia_biofisica(df: pd.DataFrame, warnings: List[str]) -> None:
    """Verifica coherencia psicrométrica y etiqueta epidemiológica."""
    rocio_diff = (df["punto_rocio_c"] - df["temp_interior_c"]).max()
    if float(rocio_diff) > 0.5:
        warnings.append(
            f"Coherencia psicrométrica: punto_rocio_c supera temp_interior_c en {rocio_diff:.2f} °C"
        )
    expected_gt = (df["blight_units_7d"] >= 14.0).astype(int)
    mismatch = int((df["riesgo_infeccion_gt"].astype(int) != expected_gt).sum())
    if mismatch > 0:
        warnings.append(
            f"riesgo_infeccion_gt difiere de (blight_units_7d >= 14.0) en {mismatch} filas"
        )


def validar_dataframe_agroclimatico(
    df: pd.DataFrame,
    strict: bool = True,
    check_biophysical: bool = True,
) -> Dict[str, Any]:
    """
    Valida columnas, nulos, tipos, rangos físicos y coherencia biofísica
    de un DataFrame agroclimático.
    """
    errors: List[str] = []
    warnings: List[str] = []

    missing_cols = [c for c in AGROCLIMA_REQUIRED_COLUMNS if c not in df.columns]
    if missing_cols:
        errors.append(f"Columnas faltantes: {missing_cols}")
        report = {
            "valid": False,
            "rows": int(len(df)),
            "columns": list(df.columns),
            "errors": errors,
            "warnings": warnings,
        }
        if strict:
            raise ValueError("; ".join(errors))
        return report

    if len(df) == 0:
        errors.append("DataFrame vacío (0 filas)")

    ts = pd.to_datetime(df["timestamp"], errors="coerce")
    n_ts_na = int(ts.isna().sum())
    if n_ts_na > 0:
        errors.append(f"timestamp contiene {n_ts_na} valores no parseables o nulos")

    _validar_rangos_numericos(df, errors)
    if check_biophysical and not errors:
        _validar_coherencia_biofisica(df, warnings)

    report = {
        "valid": len(errors) == 0,
        "rows": int(len(df)),
        "columns": list(df.columns),
        "errors": errors,
        "warnings": warnings,
    }
    if strict and not report["valid"]:
        raise ValueError("; ".join(errors))
    return report


# ==============================================================================
# 2. PROCESAMIENTO OUT-OF-CORE POR CHUNKS
# ==============================================================================

TRACKED_AGG_COLUMNS = (
    "temp_interior_c",
    "hum_interior_pct",
    "vpd_kpa",
    "hum_suelo_pct",
    "lwh_continuo_horas",
    "blight_units_7d",
)


@dataclass
class RunningColumnStats:
    """Estadísticas streaming (Welford) con uso de memoria O(1)."""

    count: int = 0
    mean: float = 0.0
    m2: float = 0.0
    min_val: float = math.inf
    max_val: float = -math.inf

    def update_array(self, values: np.ndarray) -> None:
        if values.size == 0:
            return
        n_b = int(values.size)
        mean_b = float(values.mean())
        m2_b = float(((values - mean_b) ** 2).sum())
        min_b = float(values.min())
        max_b = float(values.max())

        if self.count == 0:
            self.count = n_b
            self.mean = mean_b
            self.m2 = m2_b
            self.min_val = min_b
            self.max_val = max_b
            return

        total = self.count + n_b
        delta = mean_b - self.mean
        self.mean = self.mean + delta * (n_b / total)
        self.m2 = self.m2 + m2_b + (delta ** 2) * (self.count * n_b / total)
        self.count = total
        self.min_val = min(self.min_val, min_b)
        self.max_val = max(self.max_val, max_b)

    def to_dict(self) -> Dict[str, Any]:
        std = math.sqrt(self.m2 / self.count) if self.count > 0 else 0.0
        return {
            "count": self.count,
            "mean": round(self.mean, 4),
            "std": round(std, 4),
            "min": round(self.min_val, 4) if self.count > 0 else None,
            "max": round(self.max_val, 4) if self.count > 0 else None,
        }


@dataclass
class StreamingAggregator:
    """Acumulador out-of-core para métricas agroclimáticas y validaciones."""

    rows_total: int = 0
    chunks_processed: int = 0
    riesgo_alto_rows: int = 0
    lwh_critico_rows: int = 0
    vpd_saturado_rows: int = 0
    validation_errors: List[str] = field(default_factory=list)
    col_stats: Dict[str, RunningColumnStats] = field(
        default_factory=lambda: {col: RunningColumnStats() for col in TRACKED_AGG_COLUMNS}
    )

    def process_chunk(self, chunk: pd.DataFrame, strict: bool = False) -> None:
        self.chunks_processed += 1
        self.rows_total += int(len(chunk))

        rep = validar_dataframe_agroclimatico(chunk, strict=strict, check_biophysical=False)
        if not rep["valid"]:
            self.validation_errors.extend(
                [f"chunk {self.chunks_processed}: {err}" for err in rep["errors"]]
            )

        for col, acc in self.col_stats.items():
            if col in chunk.columns:
                arr = pd.to_numeric(chunk[col], errors="coerce").dropna().to_numpy(dtype=np.float64)
                acc.update_array(arr)

        if "riesgo_infeccion_gt" in chunk.columns:
            self.riesgo_alto_rows += int((chunk["riesgo_infeccion_gt"] == 1).sum())
        if "lwh_continuo_horas" in chunk.columns:
            self.lwh_critico_rows += int((chunk["lwh_continuo_horas"] >= 10.0).sum())
        if "vpd_kpa" in chunk.columns:
            self.vpd_saturado_rows += int((chunk["vpd_kpa"] <= 0.20).sum())

    def summary(self) -> Dict[str, Any]:
        return {
            "rows_total": self.rows_total,
            "chunks_processed": self.chunks_processed,
            "valid": len(self.validation_errors) == 0,
            "validation_errors": self.validation_errors[:50],
            "riesgo_alto_rows": self.riesgo_alto_rows,
            "riesgo_alto_pct": round((self.riesgo_alto_rows / self.rows_total) * 100, 3)
            if self.rows_total > 0 else 0.0,
            "lwh_critico_rows_ge_10h": self.lwh_critico_rows,
            "vpd_saturado_rows_le_020": self.vpd_saturado_rows,
            "columns": {col: acc.to_dict() for col, acc in self.col_stats.items()},
        }


def iter_chunks_archivo(
    input_path: Path | str,
    chunk_size: int = 50_000,
    columns: Optional[Sequence[str]] = None,
) -> Iterable[pd.DataFrame]:
    """Itera por chunks sobre archivos CSV o Parquet sin cargar el archivo completo en RAM."""
    path = Path(input_path)
    suffix = path.suffix.lower()
    if suffix == ".csv":
        usecols = list(columns) if columns else None
        for chunk in pd.read_csv(path, chunksize=chunk_size, usecols=usecols):
            yield chunk
    elif suffix in {".parquet", ".pq"}:
        pf = pq.ParquetFile(path)
        cols = list(columns) if columns else None
        for batch in pf.iter_batches(batch_size=chunk_size, columns=cols):
            yield batch.to_pandas()
    else:
        raise ValueError(f"Formato no soportado '{path.suffix}'. Usa .csv o .parquet")


def procesar_por_chunks(
    input_path: Path | str,
    chunk_size: int = 50_000,
    strict: bool = False,
    columns: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """Ejecuta validación y agregación out-of-core sobre CSV o Parquet."""
    agg = StreamingAggregator()
    for chunk in iter_chunks_archivo(input_path, chunk_size=chunk_size, columns=columns):
        agg.process_chunk(chunk, strict=strict)
    return agg.summary()


# ==============================================================================
# 3. CONVERSIÓN Y CARGA CSV <-> PARQUET (PYARROW)
# ==============================================================================

def _normalize_chunk_for_arrow(chunk: pd.DataFrame, include_nodo_id: bool) -> pd.DataFrame:
    df = chunk.copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    for int_col in ("hoja_humeda_bin", "vision_conteo_trampa_amarilla", "riesgo_infeccion_gt"):
        df[int_col] = df[int_col].astype("int64")
    if include_nodo_id and "nodo_id" in df.columns:
        df["nodo_id"] = df["nodo_id"].astype(str)
    ordered = (["nodo_id"] if include_nodo_id else []) + AGROCLIMA_REQUIRED_COLUMNS
    return df[ordered]


def convertir_csv_a_parquet(
    csv_path: Path | str,
    parquet_path: Path | str,
    compression: Literal["zstd", "snappy", "gzip", "none"] = "zstd",
    chunk_size: int = 50_000,
    validate: bool = True,
) -> Dict[str, Any]:
    """
    Convierte un CSV agroclimático a Parquet en streaming (PyArrow ParquetWriter)
    manteniendo uso de memoria acotado a `chunk_size`.
    """
    src = Path(csv_path)
    dst = Path(parquet_path)
    dst.parent.mkdir(parents=True, exist_ok=True)
    comp = None if compression == "none" else compression

    writer: Optional[pq.ParquetWriter] = None
    rows_written = 0
    chunks = 0
    schema: Optional[pa.Schema] = None

    try:
        for chunk in pd.read_csv(src, chunksize=chunk_size):
            if validate:
                validar_dataframe_agroclimatico(chunk, strict=True, check_biophysical=False)
            include_nodo = "nodo_id" in chunk.columns
            if schema is None:
                schema = build_agroclima_arrow_schema(include_nodo_id=include_nodo)
                writer = pq.ParquetWriter(dst, schema, compression=comp)
            norm = _normalize_chunk_for_arrow(chunk, include_nodo_id=include_nodo)
            table = pa.Table.from_pandas(norm, schema=schema, preserve_index=False)
            writer.write_table(table)
            rows_written += len(norm)
            chunks += 1
    finally:
        if writer is not None:
            writer.close()

    csv_bytes = src.stat().st_size
    pq_bytes = dst.stat().st_size if dst.exists() else 0
    return {
        "source_csv": str(src),
        "target_parquet": str(dst),
        "compression": compression,
        "rows_written": rows_written,
        "chunks": chunks,
        "csv_bytes": csv_bytes,
        "parquet_bytes": pq_bytes,
        "compression_ratio": round(csv_bytes / pq_bytes, 3) if pq_bytes > 0 else None,
    }


def leer_dataset(
    path: Path | str,
    columns: Optional[Sequence[str]] = None,
) -> pd.DataFrame:
    """Carga un dataset CSV o Parquet (con projection pushdown de columnas en Parquet)."""
    p = Path(path)
    cols = list(columns) if columns else None
    if p.suffix.lower() == ".csv":
        return pd.read_csv(p, usecols=cols)
    if p.suffix.lower() in {".parquet", ".pq"}:
        return pd.read_parquet(p, columns=cols, engine="pyarrow")
    raise ValueError(f"Formato no soportado '{p.suffix}'")


# ==============================================================================
# 4. VERIFICADOR DE INTEGRIDAD Y FUGA DE DATOS (TRAIN / VAL / TEST)
# ==============================================================================

def verificar_fuga_temporal(
    df_or_path: pd.DataFrame | Path | str,
    train_ratio: float = 0.60,
    val_ratio: float = 0.20,
    feature_cols: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """
    Verifica que una partición temporal train/val/test no tenga fuga futura
    (lookahead bias), solapamiento de timestamps ni columnas target en features.
    """
    df = df_or_path.copy() if isinstance(df_or_path, pd.DataFrame) else leer_dataset(df_or_path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    errors: List[str] = []
    if feature_cols:
        leaked_cols = sorted(set(feature_cols) & TARGET_LEAKAGE_COLUMNS)
        if leaked_cols:
            errors.append(f"Fuga de target en feature_cols: {leaked_cols}")

    groups = df.groupby("nodo_id", sort=False) if "nodo_id" in df.columns else [("default", df)]
    split_counts = {"train": 0, "val": 0, "test": 0}

    for group_name, grp in groups:
        grp_sorted = grp.reset_index(drop=True)
        if not grp_sorted["timestamp"].is_monotonic_increasing:
            errors.append(f"Grupo '{group_name}': timestamps no están ordenados cronológicamente")

        n_total = len(grp_sorted)
        n_train = int(round(n_total * train_ratio))
        n_val = int(round(n_total * val_ratio))
        train_df = grp_sorted.iloc[:n_train]
        val_df = grp_sorted.iloc[n_train:n_train + n_val]
        test_df = grp_sorted.iloc[n_train + n_val:]

        split_counts["train"] += len(train_df)
        split_counts["val"] += len(val_df)
        split_counts["test"] += len(test_df)

        if len(train_df) and len(val_df):
            if train_df["timestamp"].max() >= val_df["timestamp"].min():
                errors.append(f"Grupo '{group_name}': solapamiento temporal train >= val")
        if len(val_df) and len(test_df):
            if val_df["timestamp"].max() >= test_df["timestamp"].min():
                errors.append(f"Grupo '{group_name}': solapamiento temporal val >= test")

        ts_train = set(train_df["timestamp"])
        ts_val = set(val_df["timestamp"])
        ts_test = set(test_df["timestamp"])
        if (ts_train & ts_val) or (ts_train & ts_test) or (ts_val & ts_test):
            errors.append(f"Grupo '{group_name}': timestamps duplicados entre particiones")

    return {
        "leakage_free": len(errors) == 0,
        "total_rows": int(len(df)),
        "split_counts": split_counts,
        "errors": errors,
    }


def verificar_fuga_imagenes(dataset_dir: Path | str) -> Dict[str, Any]:
    """
    Audita un directorio con subcarpetas train/val/test calculando SHA-256 de archivos
    para detectar duplicados exactos entre particiones.
    """
    root = Path(dataset_dir)
    if not root.is_dir():
        raise FileNotFoundError(f"No existe el directorio de dataset: {root}")

    img_exts = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
    hashes_por_split: Dict[str, Dict[str, List[str]]] = {"train": {}, "val": {}, "test": {}}

    for split in ("train", "val", "test"):
        split_dir = root / split
        if not split_dir.is_dir():
            continue
        for file_path in split_dir.rglob("*"):
            if file_path.is_file() and file_path.suffix.lower() in img_exts:
                digest = hashlib.sha256(file_path.read_bytes()).hexdigest()
                hashes_por_split[split].setdefault(digest, []).append(str(file_path.relative_to(root)))

    s_train = set(hashes_por_split["train"])
    s_val = set(hashes_por_split["val"])
    s_test = set(hashes_por_split["test"])

    overlap_tv = sorted(s_train & s_val)
    overlap_tt = sorted(s_train & s_test)
    overlap_vt = sorted(s_val & s_test)
    has_leakage = bool(overlap_tv or overlap_tt or overlap_vt)

    return {
        "dataset_dir": str(root),
        "exact_duplicate_leakage": has_leakage,
        "unique_images": {
            "train": len(s_train),
            "val": len(s_val),
            "test": len(s_test),
        },
        "cross_split_duplicates": {
            "train_val": len(overlap_tv),
            "train_test": len(overlap_tt),
            "val_test": len(overlap_vt),
        },
    }


# ==============================================================================
# 5. INTERFAZ CLI
# ==============================================================================

def build_cli() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pipeline modular de datos agroclimáticos y visión.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Valida esquema y rangos físicos de un CSV/Parquet.")
    p_val.add_argument("input", type=str)
    p_val.add_argument("--chunk-size", type=int, default=50_000)

    p_conv = sub.add_parser("convert", help="Convierte CSV a Parquet en streaming por chunks.")
    p_conv.add_argument("input_csv", type=str)
    p_conv.add_argument("output_parquet", type=str)
    p_conv.add_argument("--compression", choices=["zstd", "snappy", "gzip", "none"], default="zstd")
    p_conv.add_argument("--chunk-size", type=int, default=50_000)

    p_agg = sub.add_parser("aggregate", help="Ejecuta agregación out-of-core por chunks.")
    p_agg.add_argument("input", type=str)
    p_agg.add_argument("--chunk-size", type=int, default=50_000)

    p_leak = sub.add_parser("check-leakage", help="Verifica ausencia de fuga temporal o de imágenes.")
    p_leak.add_argument("target", type=str, help="Ruta a CSV/Parquet temporal o directorio train/val/test.")
    p_leak.add_argument("--mode", choices=["temporal", "images"], default="temporal")

    p_json = sub.add_parser("validate-json", help="Valida payload JSON de microclima, pid o vision.")
    p_json.add_argument("--type", choices=["microclima", "pid", "vision"], required=True)
    p_json.add_argument("--json", type=str, required=True)

    return parser


def main(argv=None) -> int:
    args = build_cli().parse_args(argv)
    if args.command == "validate":
        res = procesar_por_chunks(args.input, chunk_size=args.chunk_size, strict=False)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if res["valid"] else 1
    if args.command == "convert":
        res = convertir_csv_a_parquet(
            args.input_csv,
            args.output_parquet,
            compression=args.compression,
            chunk_size=args.chunk_size,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    if args.command == "aggregate":
        res = procesar_por_chunks(args.input, chunk_size=args.chunk_size, strict=False)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if res["valid"] else 1
    if args.command == "check-leakage":
        if args.mode == "temporal":
            res = verificar_fuga_temporal(args.target)
            ok = res["leakage_free"]
        else:
            res = verificar_fuga_imagenes(args.target)
            ok = not res["exact_duplicate_leakage"]
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if ok else 1
    if args.command == "validate-json":
        payload = json.loads(args.json)
        model = validar_payload_json(args.type, payload)
        print(model.model_dump_json(indent=2))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
