#!/usr/bin/env python3
"""
Fase 5: Modelo de Riesgo Fitopatológico, Comparativa ML y Fusión de Decisión
Proyecto de Tesis - Invernadero de Papa (La Paz, Bolivia)

Soporta dos modos de ejecución:
- --modo tesis (por defecto): reproduce exactamente las métricas y figuras
  congeladas de la tesis (SEED=42, Brier=0.1878, ROC-AUC=0.7123 en test n=432).
- --modo mejorado: añade validación cruzada temporal (TimeSeriesSplit sin fuga),
  early stopping real en BioclimaticLSTM usando X_val_seq, ajuste opcional con
  Optuna (--tune-optuna-trials N), tracking local en tracking_experimentos.py y
  exportación opcional (--export-model) del bundle XGBoost Calibrado + Scaler.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
from pathlib import Path
import pickle
import random
import sys
import time
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Scikit-learn
from sklearn.calibration import calibration_curve
from sklearn.ensemble import RandomForestClassifier
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    brier_score_loss,
    f1_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import TimeSeriesSplit
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

# XGBoost
import xgboost as xgb

# SHAP
import shap

# PyTorch para LSTM
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from scripts.tracking_experimentos import DEFAULT_TRACKING_DB, ExperimentTracker  # noqa: E402

# Semillas fijas para estricta reproducibilidad científica
SEED = 42
np.random.seed(SEED)
torch.manual_seed(SEED)

FEATURE_COLS = [
    "temp_interior_c", "hum_interior_pct", "vpd_kpa", "punto_rocio_c",
    "depresion_rocio_c", "lwh_continuo_horas", "grados_hora",
    "temp_in_media_6h", "temp_in_media_24h", "temp_in_std_24h", "oscilacion_termica_24h",
    "hum_in_media_6h", "hum_in_media_24h", "hum_in_max_24h", "hum_in_std_24h",
    "vpd_media_6h", "vpd_media_24h", "vpd_min_24h",
    "lwh_max_24h", "lwh_suma_48h",
    "delta_vpd_1h", "delta_temp_1h", "delta_hum_1h", "grados_hora_24h",
]


def set_global_seeds(seed: int = SEED) -> None:
    """Fija semillas globales en random, NumPy y PyTorch."""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


class BlightManagerBaseline:
    """
    Implementación del modelo clásico Wallin (1962) / BlightManager para
    predicción de Tizón Tardío (Phytophthora infestans).
    Calcula Severity Values (SV) basados en horas de hoja húmeda y temperatura media.
    """

    def __init__(self, umbral_acumulado: float = 18.0):
        self.umbral_acumulado = umbral_acumulado

    def predecir_probabilidad(self, blight_units_7d: np.ndarray) -> np.ndarray:
        # Sigmoide centrada en el umbral epidemiológico de 18 Blight Units
        # con dispersión típica observada en literatura agronómica
        z = (blight_units_7d - self.umbral_acumulado) / 3.5
        prob = 1.0 / (1.0 + np.exp(-z))
        return np.clip(prob, 0.0, 1.0)

    def predecir_clase(self, blight_units_7d: np.ndarray, umbral_prob: float = 0.5) -> np.ndarray:
        prob = self.predecir_probabilidad(blight_units_7d)
        return (prob >= umbral_prob).astype(int)


class BioclimaticLSTM(nn.Module):
    """
    Red Neuronal Recurrente LSTM multicapa para captura de dependencias
    temporales en series de microclima de invernadero.
    """

    def __init__(self, input_dim: int, hidden_dim: int = 32, num_layers: int = 2, dropout: float = 0.2):
        super().__init__()
        self.lstm = nn.LSTM(
            input_size=input_dim,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True,
            dropout=dropout if num_layers > 1 else 0.0,
        )
        self.fc = nn.Sequential(
            nn.Linear(hidden_dim, 16),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(16, 1),
        )

    def forward(self, x):
        out, _ = self.lstm(x)
        # Tomar la salida del último paso temporal de la ventana
        last_step = out[:, -1, :]
        logits = self.fc(last_step)
        return logits.squeeze(-1)


def ingenieria_caracteristicas(df: pd.DataFrame) -> pd.DataFrame:
    """Genera 18 características bioclimáticas avanzadas respetando causalidad temporal."""
    data = df.copy()
    data["timestamp"] = pd.to_datetime(data["timestamp"])
    data = data.sort_values("timestamp").reset_index(drop=True)

    # 1. Depresión del punto de rocío (T_aire - T_rocío)
    data["depresion_rocio_c"] = np.maximum(0.0, data["temp_interior_c"] - data["punto_rocio_c"])

    # 2. Ventanas móviles de temperatura interior (6h, 24h)
    data["temp_in_media_6h"] = data["temp_interior_c"].rolling(6, min_periods=1).mean()
    data["temp_in_media_24h"] = data["temp_interior_c"].rolling(24, min_periods=1).mean()
    data["temp_in_std_24h"] = data["temp_interior_c"].rolling(24, min_periods=1).std().fillna(0)
    data["oscilacion_termica_24h"] = (
        data["temp_interior_c"].rolling(24, min_periods=1).max()
        - data["temp_interior_c"].rolling(24, min_periods=1).min()
    )

    # 3. Ventanas móviles de humedad relativa interior (6h, 24h)
    data["hum_in_media_6h"] = data["hum_interior_pct"].rolling(6, min_periods=1).mean()
    data["hum_in_media_24h"] = data["hum_interior_pct"].rolling(24, min_periods=1).mean()
    data["hum_in_max_24h"] = data["hum_interior_pct"].rolling(24, min_periods=1).max()
    data["hum_in_std_24h"] = data["hum_interior_pct"].rolling(24, min_periods=1).std().fillna(0)

    # 4. Ventanas móviles de VPD (6h, 24h)
    data["vpd_media_6h"] = data["vpd_kpa"].rolling(6, min_periods=1).mean()
    data["vpd_media_24h"] = data["vpd_kpa"].rolling(24, min_periods=1).mean()
    data["vpd_min_24h"] = data["vpd_kpa"].rolling(24, min_periods=1).min()

    # 5. Acumuladores de horas de hoja húmeda (LWH)
    data["lwh_max_24h"] = data["lwh_continuo_horas"].rolling(24, min_periods=1).max()
    data["lwh_suma_48h"] = data["hoja_humeda_bin"].rolling(48, min_periods=1).sum()

    # 6. Derivadas / Razones de cambio temporal (1 hora)
    data["delta_vpd_1h"] = data["vpd_kpa"].diff().fillna(0)
    data["delta_temp_1h"] = data["temp_interior_c"].diff().fillna(0)
    data["delta_hum_1h"] = data["hum_interior_pct"].diff().fillna(0)

    # 7. Grados-hora acumulados en 24h
    data["grados_hora_24h"] = data["grados_hora"].rolling(24, min_periods=1).sum()

    return data


def crear_secuencias_lstm(X: np.ndarray, y: np.ndarray, seq_len: int = 24) -> tuple[np.ndarray, np.ndarray]:
    """Construye ventanas deslizantes [N - seq_len, seq_len, num_features] para LSTM."""
    X_seq, y_seq = [], []
    for i in range(len(X) - seq_len):
        X_seq.append(X[i:i + seq_len])
        y_seq.append(y[i + seq_len])
    return np.array(X_seq, dtype=np.float32), np.array(y_seq, dtype=np.float32)


def funcion_fusion_riesgo(p_clima: float, sev_foliar: float, conteo_trampas: float, tend_48h: float) -> tuple:
    """
    Función de Fusión de Decisión Multimodal:
    Score_riesgo = w1 * Riesgo_clima + w2 * Deteccion_vision + w3 * Tendencia_temporal
    """
    w1, w2, w3 = 0.45, 0.35, 0.20

    comp_foliar = min(1.0, sev_foliar / 20.0)
    comp_trampa = min(1.0, conteo_trampas / 25.0)
    score_vision = 0.65 * comp_foliar + 0.35 * comp_trampa
    score_tendencia = np.clip(tend_48h, 0.0, 1.0)

    score_riesgo = float(np.clip((w1 * p_clima) + (w2 * score_vision) + (w3 * score_tendencia), 0.0, 1.0))

    if score_riesgo < 0.30:
        nivel, color, sp_temp, sp_hum = "BAJO", "VERDE", 18.0, 75.0
        accion = "Monitoreo rutinario; sin alteración de setpoints."
    elif score_riesgo < 0.55:
        nivel, color, sp_temp, sp_hum = "MEDIO", "AMARILLO", 18.5, 70.0
        accion = "Ventilación diurna preventiva; inhibir períodos de saturación."
    elif score_riesgo < 0.75:
        nivel, color, sp_temp, sp_hum = "ALTO", "NARANJA", 19.5, 65.0
        accion = "Deshumidificación activa nocturna; alerta preventiva al agrónomo."
    else:
        nivel, color, sp_temp, sp_hum = "CRÍTICO", "ROJO", 20.0, 60.0
        accion = "Protocolo de choque fitosanitario: extracción forzada y recomendación de fungicida."

    return score_riesgo, nivel, color, sp_temp, sp_hum, accion


def evaluar_metricas_prob(y_true: np.ndarray, prob: np.ndarray, threshold: float = 0.50) -> dict[str, float]:
    """Calcula ROC-AUC, PR-AUC, Brier Score y F1-Score de forma uniforme."""
    prob_clean = np.clip(np.asarray(prob, dtype=np.float64), 0.0, 1.0)
    pred = (prob_clean >= threshold).astype(int)
    return {
        "roc_auc": float(roc_auc_score(y_true, prob_clean)),
        "pr_auc": float(average_precision_score(y_true, prob_clean)),
        "brier": float(brier_score_loss(y_true, prob_clean)),
        "f1": float(f1_score(y_true, pred)),
    }


def cargar_y_particionar(data_path: Path) -> dict[str, Any]:
    """Carga el dataset horario, calcula features y realiza partición temporal 60/20/20."""
    if not data_path.exists():
        raise FileNotFoundError(
            f"No se encontró el dataset en {data_path}. Ejecuta scripts/generar_dataset_agroclimatico.py primero."
        )
    df_raw = pd.read_csv(data_path)
    df_feat = ingenieria_caracteristicas(df_raw)

    n_total = len(df_feat)
    n_train = 1296 if n_total >= 2160 else int(n_total * 0.60)
    n_val = 432 if n_total >= 2160 else int(n_total * 0.20)

    df_train = df_feat.iloc[:n_train].copy()
    df_val = df_feat.iloc[n_train:n_train + n_val].copy()
    df_test = df_feat.iloc[n_train + n_val:].copy()

    scaler = StandardScaler()
    X_train = scaler.fit_transform(df_train[FEATURE_COLS].values)
    X_val = scaler.transform(df_val[FEATURE_COLS].values)
    X_test = scaler.transform(df_test[FEATURE_COLS].values)

    return {
        "df_raw": df_raw,
        "df_feat": df_feat,
        "df_train": df_train,
        "df_val": df_val,
        "df_test": df_test,
        "X_train": X_train,
        "y_train": df_train["riesgo_infeccion_gt"].values,
        "X_val": X_val,
        "y_val": df_val["riesgo_infeccion_gt"].values,
        "X_test": X_test,
        "y_test": df_test["riesgo_infeccion_gt"].values,
        "scaler": scaler,
    }


def _entrenar_lstm_tesis(
    X_train_seq: np.ndarray,
    y_train_seq: np.ndarray,
    X_test_seq: np.ndarray,
    input_dim: int,
) -> tuple[BioclimaticLSTM, np.ndarray, float]:
    """Entrenamiento LSTM exacto de la línea base de tesis (25 épocas fijas)."""
    train_ds = TensorDataset(torch.from_numpy(X_train_seq), torch.from_numpy(y_train_seq))
    train_loader = DataLoader(train_ds, batch_size=32, shuffle=True)

    lstm_model = BioclimaticLSTM(input_dim=input_dim, hidden_dim=32, num_layers=2, dropout=0.2)
    criterion = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(lstm_model.parameters(), lr=0.003, weight_decay=1e-4)

    lstm_model.train()
    for _ in range(25):
        for bx, by in train_loader:
            optimizer.zero_grad()
            logits = lstm_model(bx)
            loss = criterion(logits, by)
            loss.backward()
            optimizer.step()

    lstm_model.eval()
    t0 = time.time()
    with torch.no_grad():
        test_logits = lstm_model(torch.from_numpy(X_test_seq))
        prob_lstm_test = torch.sigmoid(test_logits).numpy()
    lat_ms = (time.time() - t0) / len(X_test_seq) * 1000.0
    return lstm_model, prob_lstm_test, lat_ms


def entrenar_lstm_early_stopping(
    X_train_seq: np.ndarray,
    y_train_seq: np.ndarray,
    X_val_seq: np.ndarray,
    y_val_seq: np.ndarray,
    X_test_seq: np.ndarray,
    input_dim: int,
    max_epochs: int = 60,
    patience: int = 8,
    tracker: ExperimentTracker | None = None,
    run_id: str | None = None,
) -> dict[str, Any]:
    """Entrena BioclimaticLSTM usando X_val_seq para early stopping y restauración del mejor peso."""
    train_ds = TensorDataset(torch.from_numpy(X_train_seq), torch.from_numpy(y_train_seq))
    train_loader = DataLoader(train_ds, batch_size=32, shuffle=True)

    x_val_t = torch.from_numpy(X_val_seq)
    y_val_t = torch.from_numpy(y_val_seq)

    model = BioclimaticLSTM(input_dim=input_dim, hidden_dim=32, num_layers=2, dropout=0.2)
    criterion = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.003, weight_decay=1e-4)

    best_val_loss = float("inf")
    best_epoch = 0
    best_state = copy.deepcopy(model.state_dict())
    epochs_no_improve = 0
    history = []

    for epoch in range(1, max_epochs + 1):
        model.train()
        train_losses = []
        for bx, by in train_loader:
            optimizer.zero_grad()
            logits = model(bx)
            loss = criterion(logits, by)
            loss.backward()
            optimizer.step()
            train_losses.append(float(loss.item()))

        model.eval()
        with torch.no_grad():
            val_logits = model(x_val_t)
            val_loss = float(criterion(val_logits, y_val_t).item())

        mean_train_loss = float(np.mean(train_losses))
        history.append({"epoch": epoch, "train_loss": mean_train_loss, "val_loss": val_loss})
        if tracker is not None and run_id is not None:
            tracker.log_metrics(run_id, {"lstm_train_loss": mean_train_loss, "lstm_val_loss": val_loss}, step=epoch)

        if val_loss < best_val_loss - 1e-4:
            best_val_loss = val_loss
            best_epoch = epoch
            best_state = copy.deepcopy(model.state_dict())
            epochs_no_improve = 0
        else:
            epochs_no_improve += 1
            if epochs_no_improve >= patience:
                break

    model.load_state_dict(best_state)
    model.eval()

    with torch.no_grad():
        val_probs = torch.sigmoid(model(x_val_t)).numpy()
        t0 = time.time()
        test_probs_raw = torch.sigmoid(model(torch.from_numpy(X_test_seq))).numpy()
        lat_ms = (time.time() - t0) / len(X_test_seq) * 1000.0

    # Calibración isotónica sobre validación (sin fuga de test)
    iso_lstm = IsotonicRegression(out_of_bounds="clip")
    iso_lstm.fit(val_probs, y_val_seq)
    test_probs_cal = iso_lstm.predict(test_probs_raw)

    return {
        "model": model,
        "prob_test_raw": test_probs_raw,
        "prob_test_cal": test_probs_cal,
        "latency_ms": lat_ms,
        "best_epoch": best_epoch,
        "stopped_epoch": len(history),
        "best_val_loss": round(best_val_loss, 5),
        "history": history,
    }


def evaluar_cv_temporal(
    df_train_val: pd.DataFrame,
    n_splits: int = 5,
    xgb_params: dict[str, Any] | None = None,
    seed: int = SEED,
) -> dict[str, Any]:
    """Validación cruzada TimeSeriesSplit estrictamente causal (StandardScaler dentro de cada fold)."""
    tscv = TimeSeriesSplit(n_splits=n_splits)
    X_all = df_train_val[FEATURE_COLS].values
    y_all = df_train_val["riesgo_infeccion_gt"].values

    xgb_cfg = {
        "n_estimators": 100,
        "max_depth": 4,
        "learning_rate": 0.05,
        "subsample": 1.0,
        "colsample_bytree": 1.0,
        "reg_lambda": 1.0,
        "eval_metric": "logloss",
        "random_state": seed,
    }
    if xgb_params:
        xgb_cfg.update(xgb_params)

    folds_report = []
    for fold_idx, (tr_idx, va_idx) in enumerate(tscv.split(X_all), start=1):
        y_tr, y_va = y_all[tr_idx], y_all[va_idx]
        if len(np.unique(y_tr)) < 2 or len(np.unique(y_va)) < 2:
            continue

        # Sub-partición causal interna del fold (80% fit / 20% calibración isotónica)
        split_cal = max(20, int(len(tr_idx) * 0.80))
        tr_fit_idx = tr_idx[:split_cal]
        tr_cal_idx = tr_idx[split_cal:]

        scaler = StandardScaler()
        X_fit = scaler.fit_transform(X_all[tr_fit_idx])
        X_cal = scaler.transform(X_all[tr_cal_idx])
        X_va = scaler.transform(X_all[va_idx])

        y_fit = y_all[tr_fit_idx]
        y_cal = y_all[tr_cal_idx]

        pos_w = float((len(y_fit) - y_fit.sum()) / max(1, y_fit.sum()))
        model = xgb.XGBClassifier(**xgb_cfg, scale_pos_weight=pos_w)
        model.fit(X_fit, y_fit)

        if len(np.unique(y_cal)) >= 2:
            iso = IsotonicRegression(out_of_bounds="clip")
            iso.fit(model.predict_proba(X_cal)[:, 1], y_cal)
            prob_va = iso.predict(model.predict_proba(X_va)[:, 1])
        else:
            prob_va = model.predict_proba(X_va)[:, 1]

        m = evaluar_metricas_prob(y_va, prob_va)
        m["fold"] = fold_idx
        m["n_train"] = int(len(tr_idx))
        m["n_val"] = int(len(va_idx))
        folds_report.append(m)

    if not folds_report:
        raise RuntimeError("No se pudieron evaluar folds válidos en TimeSeriesSplit.")

    summary = {}
    for metric in ("roc_auc", "pr_auc", "brier", "f1"):
        vals = [f[metric] for f in folds_report]
        summary[f"cv_{metric}_mean"] = round(float(np.mean(vals)), 4)
        summary[f"cv_{metric}_std"] = round(float(np.std(vals)), 4)

    return {"n_splits": n_splits, "folds_evaluated": len(folds_report), "summary": summary, "folds": folds_report}


def optimizar_xgboost_optuna(
    df_train_val: pd.DataFrame,
    n_splits: int = 5,
    n_trials: int = 20,
    seed: int = SEED,
) -> tuple[dict[str, Any], float]:
    """Optimiza hiperparámetros de XGBoost minimizando Brier Score en TimeSeriesSplit (sin fuga de test)."""
    import optuna

    optuna.logging.set_verbosity(optuna.logging.WARNING)

    def objective(trial: optuna.Trial) -> float:
        params = {
            "n_estimators": trial.suggest_int("n_estimators", 60, 220, step=20),
            "max_depth": trial.suggest_int("max_depth", 2, 6),
            "learning_rate": trial.suggest_float("learning_rate", 0.015, 0.15, log=True),
            "subsample": trial.suggest_float("subsample", 0.7, 1.0),
            "colsample_bytree": trial.suggest_float("colsample_bytree", 0.7, 1.0),
            "min_child_weight": trial.suggest_int("min_child_weight", 1, 8),
            "reg_lambda": trial.suggest_float("reg_lambda", 0.5, 5.0, log=True),
        }
        cv = evaluar_cv_temporal(df_train_val, n_splits=n_splits, xgb_params=params, seed=seed)
        return cv["summary"]["cv_brier_mean"]

    study = optuna.create_study(direction="minimize", sampler=optuna.samplers.TPESampler(seed=seed))
    study.optimize(objective, n_trials=n_trials)
    return dict(study.best_params), float(study.best_value)


def generar_figuras_tesis(
    fig_dir: Path,
    y_test: np.ndarray,
    y_test_seq: np.ndarray,
    probs: dict[str, np.ndarray],
    metrics_by_model: dict[str, dict[str, float]],
    xgb_uncal_prob: np.ndarray,
    shap_ranking: pd.DataFrame,
    df_test: pd.DataFrame,
) -> list[Path]:
    """Genera las 4 figuras de evaluación Fase 5 a 300 DPI."""
    fig_dir.mkdir(parents=True, exist_ok=True)
    plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
    saved = []

    # FIGURA 1: Curvas ROC Comparativas
    plt.figure(figsize=(8, 6), dpi=300)
    fpr_bm, tpr_bm, _ = roc_curve(y_test, probs["bm"])
    fpr_rf, tpr_rf, _ = roc_curve(y_test, probs["rf"])
    fpr_xgb, tpr_xgb, _ = roc_curve(y_test, probs["xgb"])
    fpr_svm, tpr_svm, _ = roc_curve(y_test, probs["svm"])
    fpr_lstm, tpr_lstm, _ = roc_curve(y_test_seq, probs["lstm"])

    plt.plot(fpr_xgb, tpr_xgb, label=f"XGBoost Calibrado (AUC = {metrics_by_model['xgb']['roc_auc']:.3f}) [Seleccionado]", color="#1b9e77", lw=2.5)
    plt.plot(fpr_rf, tpr_rf, label=f"Random Forest Calibrado (AUC = {metrics_by_model['rf']['roc_auc']:.3f})", color="#386cb0", lw=2.0)
    plt.plot(fpr_lstm, tpr_lstm, label=f"Bioclimatic LSTM (AUC = {metrics_by_model['lstm']['roc_auc']:.3f})", color="#7570b3", lw=1.8, linestyle="--")
    plt.plot(fpr_svm, tpr_svm, label=f"SVM RBF (AUC = {metrics_by_model['svm']['roc_auc']:.3f})", color="#e7298a", lw=1.8, linestyle=":")
    plt.plot(fpr_bm, tpr_bm, label=f"BlightManager Linea Base (AUC = {metrics_by_model['bm']['roc_auc']:.3f})", color="#d95f02", lw=2.0, linestyle="-.")
    plt.plot([0, 1], [0, 1], color="gray", linestyle=":", label="Azar (AUC = 0.500)")

    plt.xlabel("Tasa de Falsos Positivos (1 - Especificidad)", fontsize=12)
    plt.ylabel("Tasa de Verdaderos Positivos (Sensibilidad)", fontsize=12)
    plt.title("Comparativa de Curvas ROC para Riesgo de Tizon Tardio\n(Evaluacion Temporal en Conjunto Test)", fontsize=13, fontweight="bold")
    plt.legend(loc="lower right", frameon=True, fontsize=10)
    plt.tight_layout()
    fig1_path = fig_dir / "fig_blightmanager_vs_ml_roc.png"
    plt.savefig(fig1_path, dpi=300)
    plt.close()
    saved.append(fig1_path)
    print(f"✔ Figura guardada: {fig1_path}")

    # FIGURA 2: Diagramas de Confiabilidad
    plt.figure(figsize=(8, 6), dpi=300)
    prob_true_uncal, prob_pred_uncal = calibration_curve(y_test, xgb_uncal_prob, n_bins=10)
    prob_true_cal, prob_pred_cal = calibration_curve(y_test, probs["xgb"], n_bins=10)
    prob_true_bm, prob_pred_bm = calibration_curve(y_test, probs["bm"], n_bins=10)

    plt.plot([0, 1], [0, 1], "k--", label="Calibracion Perfecta (Ideal)", lw=1.5)
    plt.plot(prob_pred_cal, prob_true_cal, "s-", label=f"XGBoost Calibrado Isotonico (Brier: {metrics_by_model['xgb']['brier']:.4f})", color="#1b9e77", lw=2.2)
    plt.plot(prob_pred_uncal, prob_true_uncal, "o:", label=f"XGBoost Sin Calibrar (Brier: {brier_score_loss(y_test, xgb_uncal_prob):.4f})", color="#e6ab02", lw=1.8)
    plt.plot(prob_pred_bm, prob_true_bm, "^-.", label=f"BlightManager Wallin (Brier: {metrics_by_model['bm']['brier']:.4f})", color="#d95f02", lw=1.8)

    plt.xlabel("Probabilidad Media Predicha", fontsize=12)
    plt.ylabel("Fraccion Real de Positivos", fontsize=12)
    plt.title("Curvas de Calibracion Probabilistica (Reliability Diagram)\nEvaluacion de Certeza Agronomica", fontsize=13, fontweight="bold")
    plt.legend(loc="upper left", frameon=True, fontsize=10)
    plt.tight_layout()
    fig2_path = fig_dir / "fig_curvas_calibracion_probabilidad.png"
    plt.savefig(fig2_path, dpi=300)
    plt.close()
    saved.append(fig2_path)
    print(f"✔ Figura guardada: {fig2_path}")

    # FIGURA 3: Importancia Bioclimática SHAP
    top10_shap = shap_ranking.head(10).iloc[::-1]
    plt.figure(figsize=(9, 6), dpi=300)
    y_pos = np.arange(len(top10_shap))
    nombres_legibles = [
        col.replace("_c", " (C)").replace("_pct", " (%)").replace("_kpa", " (kPa)").replace("_in_", " Int. ").replace("_", " ").capitalize()
        for col in top10_shap["Feature"]
    ]
    plt.barh(y_pos, top10_shap["Mean_SHAP"], color="#2b83ba", edgecolor="#2c7bb6", height=0.65)
    plt.yticks(y_pos, nombres_legibles, fontsize=10)
    plt.xlabel("Impacto Medio Absoluto en la Salida del Modelo (|SHAP value|)", fontsize=11)
    plt.title("Explicabilidad Bioclimatica con SHAP (XGBoost)\nFactores Determinantes en la Prediccion de Riesgo", fontsize=13, fontweight="bold")
    for i, v in enumerate(top10_shap["Mean_SHAP"]):
        plt.text(v + 0.01, i, f"{v:.3f}", va="center", fontsize=9, fontweight="semibold")
    plt.xlim(0, max(top10_shap["Mean_SHAP"]) * 1.15)
    plt.tight_layout()
    fig3_path = fig_dir / "fig_shap_importancia_bioclimatica.png"
    plt.savefig(fig3_path, dpi=300)
    plt.close()
    saved.append(fig3_path)
    print(f"✔ Figura guardada: {fig3_path}")

    # FIGURA 4: Simulación de la Fusión Multimodal
    horas_test = np.arange(len(df_test))
    _, axes = plt.subplots(4, 1, figsize=(12, 10), sharex=True, dpi=300)

    ax1 = axes[0]
    ax1.plot(horas_test, df_test["vpd_kpa"].values, label="VPD (kPa)", color="#2b83ba", lw=1.5)
    ax1.set_ylabel("VPD (kPa)", color="#2b83ba", fontsize=10)
    ax1.tick_params(axis="y", labelcolor="#2b83ba")
    ax1_twin = ax1.twinx()
    ax1_twin.fill_between(horas_test, 0, df_test["lwh_continuo_horas"].values, color="#abdda4", alpha=0.4, label="LWH Continuo (h)")
    ax1_twin.set_ylabel("LWH (h)", color="#2ca25f", fontsize=10)
    ax1_twin.tick_params(axis="y", labelcolor="#2ca25f")
    ax1.set_title("Respuesta Temporal del Lazo Supervisor Externo (18 Dias de Ensayo en Test)", fontsize=12, fontweight="bold")
    ax1.grid(True, linestyle=":", alpha=0.6)

    ax2 = axes[1]
    ax2.plot(horas_test, df_test["vision_severidad_foliar_pct"].values, label="Severidad Foliar YOLO (%)", color="#d7191c", lw=1.8)
    ax2.set_ylabel("Severidad (%)", color="#d7191c", fontsize=10)
    ax2.tick_params(axis="y", labelcolor="#d7191c")
    ax2_twin = ax2.twinx()
    ax2_twin.plot(horas_test, df_test["vision_conteo_trampa_amarilla"].values, label="Conteo Trampa SAHI (uds)", color="#fdae61", lw=1.5, linestyle="--")
    ax2_twin.set_ylabel("Plagas Trampa", color="#fdae61", fontsize=10)
    ax2_twin.tick_params(axis="y", labelcolor="#fdae61")
    ax2.grid(True, linestyle=":", alpha=0.6)

    ax3 = axes[2]
    ax3.plot(horas_test, df_test["score_riesgo_fusion"].values, label="Score Fusión Multimodal", color="#404040", lw=2.2)
    ax3.axhline(0.30, color="#66c2a5", linestyle="--", label="Umbral Bajo/Medio (0.30)")
    ax3.axhline(0.55, color="#fdae61", linestyle="--", label="Umbral Medio/Alto (0.55)")
    ax3.axhline(0.75, color="#d7191c", linestyle="--", label="Umbral Critico (0.75)")
    ax3.fill_between(horas_test, 0.75, 1.0, color="#d7191c", alpha=0.15)
    ax3.set_ylabel("Score Riesgo [0, 1]", fontsize=10)
    ax3.set_ylim(-0.05, 1.05)
    ax3.legend(loc="upper left", fontsize=8, ncol=4)
    ax3.grid(True, linestyle=":", alpha=0.6)

    ax4 = axes[3]
    ax4.step(horas_test, df_test["sp_temp_ajustado"].values, where="post", label="SP Temp (°C) Ajustado por IA", color="#e41a1c", lw=2.0)
    ax4.axhline(18.0, color="#e41a1c", linestyle=":", label="SP Temp Base (18.0°C)")
    ax4.set_ylabel("SP Temp (°C)", color="#e41a1c", fontsize=10)
    ax4.tick_params(axis="y", labelcolor="#e41a1c")
    ax4_twin = ax4.twinx()
    ax4_twin.step(horas_test, df_test["sp_hum_ajustado"].values, where="post", label="SP Hum (%) Ajustado por IA", color="#377eb8", lw=2.0)
    ax4_twin.axhline(75.0, color="#377eb8", linestyle=":", label="SP Hum Base (75.0%)")
    ax4_twin.set_ylabel("SP Hum (%)", color="#377eb8", fontsize=10)
    ax4_twin.tick_params(axis="y", labelcolor="#377eb8")
    ax4.set_xlabel("Horas de Ensayo en Test (0 a 432 h)", fontsize=11)
    ax4.grid(True, linestyle=":", alpha=0.6)

    plt.tight_layout()
    fig4_path = fig_dir / "fig_simulacion_fusion_lazo_externo.png"
    plt.savefig(fig4_path, dpi=300)
    plt.close()
    saved.append(fig4_path)
    print(f"✔ Figura guardada: {fig4_path}")
    return saved


def _simular_fusion_test(df_test: pd.DataFrame, prob_xgb_test: np.ndarray) -> pd.DataFrame:
    out = df_test.copy()
    prob_series = pd.Series(prob_xgb_test)
    tendencia_48h = np.clip((prob_series.diff(12) / 12.0).clip(lower=0.0).fillna(0.0).values * 5.0, 0.0, 1.0)
    sev_vals = out["vision_severidad_foliar_pct"].values
    cnt_vals = out["vision_conteo_trampa_amarilla"].values
    rows = [
        funcion_fusion_riesgo(prob_xgb_test[i], sev_vals[i], cnt_vals[i], tendencia_48h[i])
        for i in range(len(out))
    ]
    out["score_riesgo_fusion"] = [r[0] for r in rows]
    out["nivel_accion"] = [r[1] for r in rows]
    out["sp_temp_ajustado"] = [r[3] for r in rows]
    out["sp_hum_ajustado"] = [r[4] for r in rows]
    return out


def ejecutar_modo_tesis(data_path: Path, metrics_path: Path, fig_dir: Path) -> dict[str, Any]:
    """Reproduce exactamente los resultados y figuras congeladas de la tesis."""
    set_global_seeds(SEED)
    print("=" * 80)
    print("FASE 5: MODELO DE RIESGO FITOPATOLÓGICO Y FUSIÓN DE DECISIÓN [MODO TESIS]")
    print("=" * 80)

    bundle = cargar_y_particionar(data_path)
    df_train, df_val, df_test = bundle["df_train"], bundle["df_val"], bundle["df_test"]
    X_train, y_train = bundle["X_train"], bundle["y_train"]
    X_val, y_val = bundle["X_val"], bundle["y_val"]
    X_test, y_test = bundle["X_test"], bundle["y_test"]

    print(f"✔ Dataset cargado: {len(bundle['df_raw'])} registros horarios.")
    print(f"✔ {len(FEATURE_COLS)} características bioclimáticas generadas.")
    print("\n[Paso 2] Partición Temporal Estricta:")
    print(f"  • Train: {len(df_train)} h | Positivos: {y_train.sum()} ({y_train.mean():.1%})")
    print(f"  • Val:   {len(df_val)} h | Positivos: {y_val.sum()} ({y_val.mean():.1%})")
    print(f"  • Test:  {len(df_test)} h | Positivos: {y_test.sum()} ({y_test.mean():.1%})")

    # 1. BlightManager
    blight_model = BlightManagerBaseline(umbral_acumulado=18.0)
    t0 = time.time()
    prob_bm_test = blight_model.predecir_probabilidad(df_test["blight_units_7d"].values)
    lat_bm = (time.time() - t0) / len(df_test) * 1000.0
    m_bm = evaluar_metricas_prob(y_test, prob_bm_test)

    # 2. Random Forest + Platt
    rf_base = RandomForestClassifier(n_estimators=120, max_depth=6, random_state=SEED, class_weight="balanced")
    rf_base.fit(X_train, y_train)
    platt_rf = LogisticRegression(random_state=SEED)
    platt_rf.fit(rf_base.predict_proba(X_val)[:, 1].reshape(-1, 1), y_val)
    t0 = time.time()
    prob_rf_test = platt_rf.predict_proba(rf_base.predict_proba(X_test)[:, 1].reshape(-1, 1))[:, 1]
    lat_rf = (time.time() - t0) / len(df_test) * 1000.0
    m_rf = evaluar_metricas_prob(y_test, prob_rf_test)

    # 3. XGBoost + Isotonic
    pos_weight = float((len(y_train) - y_train.sum()) / max(1, y_train.sum()))
    xgb_base = xgb.XGBClassifier(
        n_estimators=100,
        max_depth=4,
        learning_rate=0.05,
        scale_pos_weight=pos_weight,
        eval_metric="logloss",
        random_state=SEED,
    )
    xgb_base.fit(X_train, y_train)
    iso_xgb = IsotonicRegression(out_of_bounds="clip")
    iso_xgb.fit(xgb_base.predict_proba(X_val)[:, 1], y_val)
    t0 = time.time()
    xgb_uncal_test = xgb_base.predict_proba(X_test)[:, 1]
    prob_xgb_test = iso_xgb.predict(xgb_uncal_test)
    lat_xgb = (time.time() - t0) / len(df_test) * 1000.0
    m_xgb = evaluar_metricas_prob(y_test, prob_xgb_test)

    # 4. SVM RBF
    svm_model = SVC(kernel="rbf", C=1.5, gamma="scale", probability=True, random_state=SEED, class_weight="balanced")
    svm_model.fit(X_train, y_train)
    t0 = time.time()
    prob_svm_test = svm_model.predict_proba(X_test)[:, 1]
    lat_svm = (time.time() - t0) / len(df_test) * 1000.0
    m_svm = evaluar_metricas_prob(y_test, prob_svm_test)

    # 5. Bioclimatic LSTM (exacto 25 épocas)
    seq_len = 24
    X_train_seq, y_train_seq = crear_secuencias_lstm(X_train, y_train, seq_len=seq_len)
    X_test_seq, y_test_seq = crear_secuencias_lstm(X_test, y_test, seq_len=seq_len)
    _, prob_lstm_test, lat_lstm = _entrenar_lstm_tesis(X_train_seq, y_train_seq, X_test_seq, len(FEATURE_COLS))
    m_lstm = evaluar_metricas_prob(y_test_seq, prob_lstm_test)

    metricas = [
        {"Modelo": "BlightManager (Wallin 1962)", "ROC-AUC": round(m_bm["roc_auc"], 4), "PR-AUC": round(m_bm["pr_auc"], 4), "Brier Score": round(m_bm["brier"], 4), "F1-Score": round(m_bm["f1"], 4), "Latencia CPU (ms)": round(lat_bm, 3), "Seleccionado": "No (Línea Base)"},
        {"Modelo": "Random Forest (Calibrado)", "ROC-AUC": round(m_rf["roc_auc"], 4), "PR-AUC": round(m_rf["pr_auc"], 4), "Brier Score": round(m_rf["brier"], 4), "F1-Score": round(m_rf["f1"], 4), "Latencia CPU (ms)": round(lat_rf, 3), "Seleccionado": "No"},
        {"Modelo": "XGBoost (Calibrado)", "ROC-AUC": round(m_xgb["roc_auc"], 4), "PR-AUC": round(m_xgb["pr_auc"], 4), "Brier Score": round(m_xgb["brier"], 4), "F1-Score": round(m_xgb["f1"], 4), "Latencia CPU (ms)": round(lat_xgb, 3), "Seleccionado": "SI (Ganador)"},
        {"Modelo": "Support Vector Machine (RBF)", "ROC-AUC": round(m_svm["roc_auc"], 4), "PR-AUC": round(m_svm["pr_auc"], 4), "Brier Score": round(m_svm["brier"], 4), "F1-Score": round(m_svm["f1"], 4), "Latencia CPU (ms)": round(lat_svm, 3), "Seleccionado": "No"},
        {"Modelo": "Bioclimatic LSTM (PyTorch)", "ROC-AUC": round(m_lstm["roc_auc"], 4), "PR-AUC": round(m_lstm["pr_auc"], 4), "Brier Score": round(m_lstm["brier"], 4), "F1-Score": round(m_lstm["f1"], 4), "Latencia CPU (ms)": round(lat_lstm, 3), "Seleccionado": "No (Complejidad)"},
    ]
    metrics_path.parent.mkdir(parents=True, exist_ok=True)
    df_metrics = pd.DataFrame(metricas)
    df_metrics.to_csv(metrics_path, index=False)
    print(f"\n✔ Tabla comparativa guardada en {metrics_path}:")
    print(df_metrics.to_string(index=False))

    explainer = shap.TreeExplainer(xgb_base)
    shap_values = explainer.shap_values(X_test)
    shap_ranking = pd.DataFrame({
        "Feature": FEATURE_COLS,
        "Mean_SHAP": np.mean(np.abs(shap_values), axis=0),
    }).sort_values("Mean_SHAP", ascending=False).reset_index(drop=True)

    df_test_sim = _simular_fusion_test(df_test, prob_xgb_test)
    generar_figuras_tesis(
        fig_dir=fig_dir,
        y_test=y_test,
        y_test_seq=y_test_seq,
        probs={"bm": prob_bm_test, "rf": prob_rf_test, "xgb": prob_xgb_test, "svm": prob_svm_test, "lstm": prob_lstm_test},
        metrics_by_model={"bm": m_bm, "rf": m_rf, "xgb": m_xgb, "svm": m_svm, "lstm": m_lstm},
        xgb_uncal_prob=xgb_uncal_test,
        shap_ranking=shap_ranking,
        df_test=df_test_sim,
    )
    return {
        "modo": "tesis",
        "metrics_path": str(metrics_path),
        "n_test": int(len(df_test)),
        "xgboost": {k: round(v, 4) for k, v in m_xgb.items()},
        "lstm": {k: round(v, 4) for k, v in m_lstm.items()},
    }


def _assert_safe_mejorado_output(out_dir: Path, export_model: Path | None) -> None:
    """Impide sobrescribir archivos congelados de la tesis en modo mejorado."""
    resolved_out = out_dir.resolve()
    if resolved_out.name == "synthetic" and resolved_out.parent.name == "data":
        raise ValueError("El modo mejorado no puede escribir dentro de data/synthetic/. Usa otro --out-dir.")
    if export_model is not None and export_model.resolve().parent.name == "synthetic":
        raise ValueError("El artefacto exportado no puede escribirse dentro de data/synthetic/.")


def ejecutar_modo_mejorado(
    data_path: Path,
    out_dir: Path,
    cv_folds: int,
    tune_optuna_trials: int,
    export_model: Path | None,
    tracking_db: Path,
    lstm_max_epochs: int,
    lstm_patience: int,
) -> dict[str, Any]:
    """Ejecuta pipeline mejorado con TimeSeriesSplit CV, early stopping LSTM, Optuna y tracking."""
    _assert_safe_mejorado_output(out_dir, export_model)
    out_dir.mkdir(parents=True, exist_ok=True)
    set_global_seeds(SEED)

    print("=" * 80)
    print("FASE 5: MODO MEJORADO (CV TEMPORAL + EARLY STOPPING LSTM + TRACKING + EXPORT)")
    print("=" * 80)

    bundle = cargar_y_particionar(data_path)
    df_feat = bundle["df_feat"]
    df_train, df_val, df_test = bundle["df_train"], bundle["df_val"], bundle["df_test"]
    df_train_val = pd.concat([df_train, df_val], ignore_index=True)

    X_train, y_train = bundle["X_train"], bundle["y_train"]
    X_val, y_val = bundle["X_val"], bundle["y_val"]
    X_test, y_test = bundle["X_test"], bundle["y_test"]

    tracker = ExperimentTracker(tracking_db)
    with tracker.run(
        experiment_name="fase5_riesgo_mejorado",
        run_name=f"cv{cv_folds}_optuna{tune_optuna_trials}",
        seed=SEED,
        tags={"modo": "mejorado", "cv_strategy": "TimeSeriesSplit"},
    ) as run_id:
        # 1. Validación cruzada temporal base (sin fuga de futuro)
        cv_base = evaluar_cv_temporal(df_train_val, n_splits=cv_folds, seed=SEED)
        print(f"✔ TimeSeriesSplit ({cv_folds} folds) XGBoost base -> Brier={cv_base['summary']['cv_brier_mean']:.4f}±{cv_base['summary']['cv_brier_std']:.4f}, ROC-AUC={cv_base['summary']['cv_roc_auc_mean']:.4f}±{cv_base['summary']['cv_roc_auc_std']:.4f}")

        # 2. Ajuste opcional con Optuna sobre CV temporal (nunca toca test)
        best_xgb_params: dict[str, Any] = {
            "n_estimators": 100,
            "max_depth": 4,
            "learning_rate": 0.05,
        }
        cv_tuned = None
        optuna_best_brier = None
        if tune_optuna_trials > 0:
            print(f"[Optuna] Ejecutando {tune_optuna_trials} trials sobre TimeSeriesSplit...")
            best_xgb_params, optuna_best_brier = optimizar_xgboost_optuna(
                df_train_val, n_splits=cv_folds, n_trials=tune_optuna_trials, seed=SEED
            )
            cv_tuned = evaluar_cv_temporal(df_train_val, n_splits=cv_folds, xgb_params=best_xgb_params, seed=SEED)
            print(f"✔ Optuna mejor CV Brier={optuna_best_brier:.4f} | Params={best_xgb_params}")

        # 3. Entrenamiento final XGBoost + Calibración Isotónica en Val y evaluación en Test
        pos_weight = float((len(y_train) - y_train.sum()) / max(1, y_train.sum()))
        xgb_model = xgb.XGBClassifier(
            **best_xgb_params,
            scale_pos_weight=pos_weight,
            eval_metric="logloss",
            random_state=SEED,
        )
        xgb_model.fit(X_train, y_train)
        iso_xgb = IsotonicRegression(out_of_bounds="clip")
        iso_xgb.fit(xgb_model.predict_proba(X_val)[:, 1], y_val)

        t0 = time.time()
        prob_xgb_uncal = xgb_model.predict_proba(X_test)[:, 1]
        prob_xgb_test = iso_xgb.predict(prob_xgb_uncal)
        lat_xgb = (time.time() - t0) / len(df_test) * 1000.0
        m_xgb = evaluar_metricas_prob(y_test, prob_xgb_test)

        # 4. BioclimaticLSTM con Early Stopping real usando X_val_seq
        seq_len = 24
        X_train_seq, y_train_seq = crear_secuencias_lstm(X_train, y_train, seq_len=seq_len)
        X_val_seq, y_val_seq = crear_secuencias_lstm(X_val, y_val, seq_len=seq_len)
        X_test_seq, y_test_seq = crear_secuencias_lstm(X_test, y_test, seq_len=seq_len)

        set_global_seeds(SEED)
        lstm_res = entrenar_lstm_early_stopping(
            X_train_seq=X_train_seq,
            y_train_seq=y_train_seq,
            X_val_seq=X_val_seq,
            y_val_seq=y_val_seq,
            X_test_seq=X_test_seq,
            input_dim=len(FEATURE_COLS),
            max_epochs=lstm_max_epochs,
            patience=lstm_patience,
            tracker=tracker,
            run_id=run_id,
        )
        m_lstm_raw = evaluar_metricas_prob(y_test_seq, lstm_res["prob_test_raw"])
        m_lstm_cal = evaluar_metricas_prob(y_test_seq, lstm_res["prob_test_cal"])
        print(
            f"✔ LSTM Early Stopping: best_epoch={lstm_res['best_epoch']}/{lstm_res['stopped_epoch']} "
            f"(val_loss={lstm_res['best_val_loss']:.5f}) -> Test Raw ROC-AUC={m_lstm_raw['roc_auc']:.4f}, "
            f"Brier={m_lstm_raw['brier']:.4f} | Calibrado Brier={m_lstm_cal['brier']:.4f}"
        )

        # 5. Guardar métricas CSV, resumen JSON y SHAP
        explainer = shap.TreeExplainer(xgb_model)
        shap_values = explainer.shap_values(X_test)
        shap_ranking = pd.DataFrame({
            "Feature": FEATURE_COLS,
            "Mean_SHAP": np.mean(np.abs(shap_values), axis=0),
        }).sort_values("Mean_SHAP", ascending=False).reset_index(drop=True)

        rows_csv = [
            {
                "Modelo": "XGBoost (Calibrado Mejorado)",
                "ROC-AUC": round(m_xgb["roc_auc"], 4),
                "PR-AUC": round(m_xgb["pr_auc"], 4),
                "Brier Score": round(m_xgb["brier"], 4),
                "F1-Score": round(m_xgb["f1"], 4),
                "Latencia CPU (ms)": round(lat_xgb, 3),
            },
            {
                "Modelo": "Bioclimatic LSTM (Early Stopping)",
                "ROC-AUC": round(m_lstm_raw["roc_auc"], 4),
                "PR-AUC": round(m_lstm_raw["pr_auc"], 4),
                "Brier Score": round(m_lstm_raw["brier"], 4),
                "F1-Score": round(m_lstm_raw["f1"], 4),
                "Latencia CPU (ms)": round(lstm_res["latency_ms"], 3),
            },
            {
                "Modelo": "Bioclimatic LSTM (Early Stopping + Isotónica)",
                "ROC-AUC": round(m_lstm_cal["roc_auc"], 4),
                "PR-AUC": round(m_lstm_cal["pr_auc"], 4),
                "Brier Score": round(m_lstm_cal["brier"], 4),
                "F1-Score": round(m_lstm_cal["f1"], 4),
                "Latencia CPU (ms)": round(lstm_res["latency_ms"], 3),
            },
        ]
        csv_out = out_dir / "metricas_fase5_mejorado.csv"
        pd.DataFrame(rows_csv).to_csv(csv_out, index=False)

        # 6. Exportación opcional del bundle para worker/inferencia
        exported_path_str = None
        if export_model is not None:
            export_model.parent.mkdir(parents=True, exist_ok=True)
            artifact = {
                "xgb_model": xgb_model,
                "calibrator": iso_xgb,
                "scaler": bundle["scaler"],
                "feature_cols": list(FEATURE_COLS),
                "metadata": {
                    "seed": SEED,
                    "n_train": int(len(df_train)),
                    "n_val": int(len(df_val)),
                    "n_test": int(len(df_test)),
                    "test_metrics": {k: round(v, 4) for k, v in m_xgb.items()},
                    "xgb_params": best_xgb_params,
                    "cv_folds": cv_folds,
                    "tune_optuna_trials": tune_optuna_trials,
                },
            }
            with open(export_model, "wb") as handle:
                pickle.dump(artifact, handle, protocol=pickle.HIGHEST_PROTOCOL)
            tracker.log_artifact(run_id, export_model, name="xgb_riesgo_mejorado_bundle")
            exported_path_str = str(export_model)
            print(f"✔ Bundle exportado en: {export_model}")

        summary = {
            "run_id": run_id,
            "modo": "mejorado",
            "seed": SEED,
            "n_total": int(len(df_feat)),
            "n_train": int(len(df_train)),
            "n_val": int(len(df_val)),
            "n_test": int(len(df_test)),
            "cv_base": cv_base,
            "cv_tuned": cv_tuned,
            "optuna_trials": tune_optuna_trials,
            "optuna_best_params": best_xgb_params,
            "xgboost_test": {**{k: round(v, 4) for k, v in m_xgb.items()}, "latency_ms": round(lat_xgb, 4), "brier_uncal": round(float(brier_score_loss(y_test, prob_xgb_uncal)), 4)},
            "lstm_early_stopping": {
                "best_epoch": lstm_res["best_epoch"],
                "stopped_epoch": lstm_res["stopped_epoch"],
                "best_val_loss": lstm_res["best_val_loss"],
                "test_raw": {**{k: round(v, 4) for k, v in m_lstm_raw.items()}, "latency_ms": round(lstm_res["latency_ms"], 4)},
                "test_calibrated": {**{k: round(v, 4) for k, v in m_lstm_cal.items()}, "latency_ms": round(lstm_res["latency_ms"], 4)},
            },
            "top_shap": shap_ranking.head(7).to_dict(orient="records"),
            "export_model": exported_path_str,
            "csv_out": str(csv_out),
        }

        summary_path = out_dir / "resumen_fase5_mejorado.json"
        summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

        tracker.log_params(run_id, {
            "cv_folds": cv_folds,
            "tune_optuna_trials": tune_optuna_trials,
            "lstm_max_epochs": lstm_max_epochs,
            "lstm_patience": lstm_patience,
            **{f"xgb_{k}": v for k, v in best_xgb_params.items()},
        })
        tracker.log_metrics(run_id, {
            "xgb_test_roc_auc": m_xgb["roc_auc"],
            "xgb_test_pr_auc": m_xgb["pr_auc"],
            "xgb_test_brier": m_xgb["brier"],
            "xgb_test_f1": m_xgb["f1"],
            "lstm_best_epoch": float(lstm_res["best_epoch"]),
            "lstm_test_raw_roc_auc": m_lstm_raw["roc_auc"],
            "lstm_test_raw_brier": m_lstm_raw["brier"],
            "lstm_test_cal_brier": m_lstm_cal["brier"],
            **cv_base["summary"],
        })
        tracker.log_artifact(run_id, csv_out)
        tracker.log_artifact(run_id, summary_path)

    print(f"✔ Resumen modo mejorado guardado en: {summary_path}")
    return summary


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Fase 5: Modelo de Riesgo Fitopatológico y Fusión Multimodal")
    parser.add_argument("--modo", choices=("tesis", "mejorado"), default="tesis", help="Modo de ejecución (default: tesis)")
    parser.add_argument("--data-dir", type=Path, default=None, help="Directorio con dataset_agroclimatico_invernadero.csv")
    parser.add_argument("--out-dir", type=Path, default=None, help="Directorio de salida opcional (csv/figuras/resúmenes)")
    parser.add_argument("--cv-folds", type=int, default=5, help="Número de folds para TimeSeriesSplit en modo mejorado")
    parser.add_argument("--tune-optuna-trials", type=int, default=0, help="Trials de Optuna en modo mejorado (0 desactiva)")
    parser.add_argument(
        "--export-model",
        nargs="?",
        const=str(BASE_DIR / "mejoras" / "benchmarks" / "xgb_riesgo_mejorado.pkl"),
        default=None,
        help="Ruta opcional para exportar XGBoost Calibrado + StandardScaler + feature_cols (.pkl)",
    )
    parser.add_argument("--tracking-db", type=Path, default=DEFAULT_TRACKING_DB, help="Ruta SQLite para tracking_experimentos.py")
    parser.add_argument("--lstm-epochs", type=int, default=60, help="Épocas máximas de LSTM en modo mejorado")
    parser.add_argument("--lstm-patience", type=int, default=8, help="Paciencia de early stopping de LSTM en modo mejorado")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    data_dir = args.data_dir or (BASE_DIR / "data" / "synthetic")
    data_path = data_dir / "dataset_agroclimatico_invernadero.csv"

    if args.modo == "tesis":
        if args.out_dir is not None:
            metrics_path = args.out_dir / "metricas_experimentos_fase5_riesgo.csv"
            fig_dir = args.out_dir / "figuras"
        else:
            metrics_path = BASE_DIR / "data" / "synthetic" / "metricas_experimentos_fase5_riesgo.csv"
            fig_dir = BASE_DIR / "thesis" / "figuras"
        ejecutar_modo_tesis(data_path=data_path, metrics_path=metrics_path, fig_dir=fig_dir)
    else:
        out_dir = args.out_dir or (BASE_DIR / "mejoras" / "benchmarks" / "fase5_mejorado")
        export_path = Path(args.export_model) if args.export_model else None
        ejecutar_modo_mejorado(
            data_path=data_path,
            out_dir=out_dir,
            cv_folds=args.cv_folds,
            tune_optuna_trials=args.tune_optuna_trials,
            export_model=export_path,
            tracking_db=args.tracking_db,
            lstm_max_epochs=args.lstm_epochs,
            lstm_patience=args.lstm_patience,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
