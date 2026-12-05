#!/usr/bin/env python3
"""
ejecutar_fase4_evaluacion_vision.py
Genera gráficos de evaluación para la Fase 4 leyendo exclusivamente
las métricas reales medidas por el notebook 03_entrenamiento_comparativa_yolo.ipynb:
- data/synthetic/metricas_experimentos_e1_e2_e3.csv
- data/models/yolo11n_metrics.json
"""

import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
FIGURAS_DIR = BASE_DIR / "thesis" / "figuras"
FIGURAS_DIR.mkdir(parents=True, exist_ok=True)
SYNTHETIC_DIR = BASE_DIR / "data" / "synthetic"
MODELS_DIR = BASE_DIR / "data" / "models"

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def _to_float(val, default=0.0):
    try:
        return float(val)
    except (TypeError, ValueError):
        return default


def ejecutar_benchmark_y_graficos():
    print("=" * 80)
    print("FASE 4: Generación de Figuras desde Métricas Reales Medidas (E1, E2, E3)")
    print("=" * 80)

    csv_path = SYNTHETIC_DIR / "metricas_experimentos_e1_e2_e3.csv"
    metrics_path = MODELS_DIR / "yolo11n_metrics.json"
    if not csv_path.exists() or not metrics_path.exists():
        raise FileNotFoundError(
            "Faltan métricas reales medidas (metricas_experimentos_e1_e2_e3.csv / yolo11n_metrics.json). "
            "Ejecute primero notebooks/03_entrenamiento_comparativa_yolo.ipynb."
        )

    with open(csv_path, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(metrics_path, "r", encoding="utf-8") as f:
        yolo11_metrics = json.load(f)

    by_model = {r["Modelo"]: r for r in rows}
    r_y11 = by_model.get("YOLO11n (Ultralytics)", {})
    r_y8 = by_model.get("YOLOv8n (Línea Base)", {})
    r_frcnn = by_model.get("Faster R-CNN ResNet50 (Ref. Latencia)", {})
    r_std_tr = by_model.get("YOLO11n Estándar", {})
    r_sahi_tr = by_model.get("YOLO11n + SAHI (320x320)", {})

    print(f"[✔] Leídas {len(rows)} filas medidas desde {csv_path}")
    print(f"[✔] YOLO11n test mAP50={yolo11_metrics['mAP50']:.4f}, mAP50-95={yolo11_metrics['mAP50_95']:.4f}, "
          f"F1={yolo11_metrics['f1']:.4f}, latency_ms_cpu={yolo11_metrics['latency_ms_cpu']:.2f}")

    # FIGURA 1: Comparativa mAP50 y mAP50-95 (YOLO11n vs YOLOv8n medidos)
    modelos_e1 = ["YOLOv8n", "YOLO11n"]
    map50_e1 = [_to_float(r_y8.get("mAP50")), _to_float(r_y11.get("mAP50"))]
    map50_95_e1 = [_to_float(r_y8.get("mAP50-95")), _to_float(r_y11.get("mAP50-95"))]

    x = np.arange(len(modelos_e1))
    ancho = 0.35
    plt.figure(figsize=(7.5, 4.8), dpi=300)
    plt.bar(x - ancho/2, map50_e1, ancho, label='mAP @ 0.50 (test)', color='#3182CE', alpha=0.9)
    plt.bar(x + ancho/2, map50_95_e1, ancho, label='mAP @ 0.50:0.95 (test)', color='#48BB78', alpha=0.9)
    plt.ylabel('Puntuación Media de Precisión (mAP)', fontsize=10)
    plt.title('Experimento E1: Precisión Medida en Split Test', fontsize=11, fontweight='bold')
    plt.xticks(x, modelos_e1, fontsize=10)
    plt.ylim(0, 1.08)
    plt.grid(True, linestyle=':', alpha=0.6, axis='y')
    plt.legend(framealpha=0.9)
    for i in range(len(x)):
        plt.text(x[i] - ancho/2, map50_e1[i] + 0.02, f"{map50_e1[i]:.3f}", ha='center', fontsize=9)
        plt.text(x[i] + ancho/2, map50_95_e1[i] + 0.02, f"{map50_95_e1[i]:.3f}", ha='center', fontsize=9)
    plt.tight_layout()
    fig1 = FIGURAS_DIR / "fig_comparativa_map_modelos.png"
    plt.savefig(fig1)
    plt.close()
    print(f"[✔] Guardada: {fig1}")

    # FIGURA 2: Latencia CPU medida vs F1/mAP
    plt.figure(figsize=(8, 5), dpi=300)
    puntos = [
        ("YOLO11n (PyTorch CPU)", _to_float(r_y11.get("Latencia CPU [ms]"), 1.0), _to_float(r_y11.get("mAP50")), "#38A169", 150),
        ("YOLOv8n (PyTorch CPU)", _to_float(r_y8.get("Latencia CPU [ms]"), 1.0), _to_float(r_y8.get("mAP50")), "#3182CE", 120),
        ("YOLO11n + SAHI", _to_float(r_sahi_tr.get("Latencia CPU [ms]"), 1.0), _to_float(r_sahi_tr.get("F1-Score")), "#D69E2E", 140),
    ]
    for nombre, lat, score, col, size in puntos:
        plt.scatter(max(lat, 0.1), score, color=col, s=size, label=nombre, edgecolors='black', linewidth=0.8, zorder=5)
        plt.annotate(nombre, (max(lat, 0.1), score + 0.02), fontsize=9, fontweight='bold', ha='center')
    lat_frcnn = _to_float(r_frcnn.get("Latencia CPU [ms]"), 0.0)
    if lat_frcnn > 0:
        plt.axvline(lat_frcnn, color='#E53E3E', linestyle=':', alpha=0.8, label=f'Faster R-CNN Ref ({lat_frcnn:.0f} ms)')
    plt.axvline(200.0, color='#718096', linestyle='--', alpha=0.7, label='Límite Tiempo Real CPU (200 ms)')
    plt.xscale('log')
    plt.xlabel('Latencia Medida en CPU [ms] (Escala Logarítmica)', fontsize=10)
    plt.ylabel('Desempeño (mAP50 / F1 medido)', fontsize=10)
    plt.title('Compromiso Latencia vs Desempeño Medido en CPU', fontsize=11, fontweight='bold')
    plt.ylim(0, 1.1)
    plt.grid(True, which="both", linestyle=':', alpha=0.6)
    plt.legend(loc='lower left', framealpha=0.9)
    plt.tight_layout()
    fig2 = FIGURAS_DIR / "fig_latencia_vs_map_cpu.png"
    plt.savefig(fig2)
    plt.close()
    print(f"[✔] Guardada: {fig2}")

    # FIGURA 3: Experimento E2 - Impacto Real de SAHI en Trampas Amarillas
    metric_names = ["Precision", "Recall", "F1-Score"]
    vals_std = [_to_float(r_std_tr.get(k)) for k in metric_names]
    vals_sahi = [_to_float(r_sahi_tr.get(k)) for k in metric_names]

    x_t = np.arange(len(metric_names))
    plt.figure(figsize=(8, 4.8), dpi=300)
    plt.bar(x_t - ancho/2, vals_std, ancho, label='YOLO11n Estándar (Sin SAHI)', color='#E53E3E', alpha=0.85)
    plt.bar(x_t + ancho/2, vals_sahi, ancho, label='YOLO11n + SAHI (320x320)', color='#38A169', alpha=0.85)
    plt.ylabel('Puntuación Medida en Test Trampas', fontsize=10)
    plt.title('Experimento E2: Detección de Plagas en Trampas Amarillas (Medición Real)', fontsize=11, fontweight='bold')
    plt.xticks(x_t, metric_names, fontsize=10)
    plt.ylim(0, 1.08)
    plt.grid(True, linestyle=':', alpha=0.6, axis='y')
    plt.legend(framealpha=0.9)
    for i in range(len(x_t)):
        plt.text(x_t[i] - ancho/2, vals_std[i] + 0.02, f"{vals_std[i]:.3f}", ha='center', fontsize=9)
        plt.text(x_t[i] + ancho/2, vals_sahi[i] + 0.02, f"{vals_sahi[i]:.3f}", ha='center', fontsize=9)
    plt.tight_layout()
    fig3 = FIGURAS_DIR / "fig_sahi_mejora_objetos_pequenos.png"
    plt.savefig(fig3)
    plt.close()
    print(f"[✔] Guardada: {fig3}")


if __name__ == "__main__":
    ejecutar_benchmark_y_graficos()
