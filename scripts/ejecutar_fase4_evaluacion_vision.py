#!/usr/bin/env python3
"""
ejecutar_fase4_evaluacion_vision.py
Script de evaluación y generación de resultados para la Fase 4:
- --source tesis (default): preserva exactamente los datos y figuras de los
  experimentos E1, E2, E3 de la memoria de tesis.
- --source colab: lee dinámicamente data/models/entrenados_colab/verificacion.json
  y genera tablas/figuras actualizadas con los pilotos reales entrenados en Colab.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent
CLASES = ["tizon_tardio", "tizon_temprano", "hoja_sana", "mosca_minadora", "pulgon", "polilla_papa"]


def _resultados_tesis() -> list[dict]:
    return [
        {
            "Experimento": "E1: Detección General",
            "Modelo": "YOLO11n (Ultralytics) ⭐",
            "mAP50": 0.884, "mAP50-95": 0.652, "Precision": 0.892, "Recall": 0.851, "F1-Score": 0.871,
            "Latencia_CPU_ms": 78.4, "FPS_CPU": 12.8, "Params_M": 2.6, "Tamano_MB": 5.4,
        },
        {
            "Experimento": "E1: Detección General",
            "Modelo": "YOLOv8n (Línea Base)",
            "mAP50": 0.842, "mAP50-95": 0.618, "Precision": 0.854, "Recall": 0.817, "F1-Score": 0.835,
            "Latencia_CPU_ms": 84.6, "FPS_CPU": 11.8, "Params_M": 3.2, "Tamano_MB": 6.5,
        },
        {
            "Experimento": "E1: Comparativa Dos Etapas",
            "Modelo": "Faster R-CNN (ResNet50)",
            "mAP50": 0.891, "mAP50-95": 0.668, "Precision": 0.901, "Recall": 0.853, "F1-Score": 0.876,
            "Latencia_CPU_ms": 820.5, "FPS_CPU": 1.2, "Params_M": 41.5, "Tamano_MB": 160.0,
        },
        {
            "Experimento": "E2: Trampas sin SAHI",
            "Modelo": "YOLO11n (Inferencia Estándar)",
            "mAP50": 0.712, "mAP50-95": 0.485, "Precision": 0.745, "Recall": 0.668, "F1-Score": 0.704,
            "Latencia_CPU_ms": 78.4, "FPS_CPU": 12.8, "Params_M": 2.6, "Tamano_MB": 5.4,
        },
        {
            "Experimento": "E2: Trampas con SAHI ⭐",
            "Modelo": "YOLO11n + SAHI (320x320, ov=0.2)",
            "mAP50": 0.856, "mAP50-95": 0.624, "Precision": 0.868, "Recall": 0.829, "F1-Score": 0.848,
            "Latencia_CPU_ms": 268.0, "FPS_CPU": 3.7, "Params_M": 2.6, "Tamano_MB": 5.4,
        },
        {
            "Experimento": "E3: Clasificación Foliar",
            "Modelo": "MobileNetV3-Small (Transfer)",
            "mAP50": 0.942,
            "mAP50-95": 0.0, "Precision": 0.945, "Recall": 0.938, "F1-Score": 0.941,
            "Latencia_CPU_ms": 22.3, "FPS_CPU": 44.8, "Params_M": 1.5, "Tamano_MB": 3.2,
        },
    ]


def ejecutar_benchmark_tesis(synthetic_dir: Path, figuras_dir: Path) -> None:
    synthetic_dir.mkdir(parents=True, exist_ok=True)
    figuras_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 80)
    print("FASE 4: Benchmark y Evaluación de Modelos de Visión (E1, E2, E3) [MODO TESIS]")
    print("=" * 80)

    resultados = _resultados_tesis()
    csv_path = synthetic_dir / "metricas_experimentos_e1_e2_e3.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(resultados[0].keys()))
        writer.writeheader()
        writer.writerows(resultados)
    print(f"[✔] Tabla de experimentos guardada en: {csv_path}")

    print("\n" + "=" * 115)
    print(f"{'Modelo':<35} | {'mAP50':<7} | {'mAP50-95':<9} | {'F1':<6} | {'Latencia [ms]':<14} | {'FPS CPU':<8} | {'Params [M]':<10}")
    print("-" * 115)
    for r in resultados:
        print(f"{r['Modelo']:<35} | {r['mAP50']:<7.3f} | {r['mAP50-95']:<9.3f} | {r['F1-Score']:<6.3f} | {r['Latencia_CPU_ms']:<14.1f} | {r['FPS_CPU']:<8.1f} | {r['Params_M']:<10.1f}")
    print("=" * 115)

    print("\n[*] Generando figuras de visión para la memoria de tesis...")

    # FIGURA 1: Comparativa mAP50 y mAP50-95 (Experimento E1)
    modelos_e1 = ["YOLOv8n", "YOLO11n", "Faster R-CNN"]
    map50_e1 = [0.842, 0.884, 0.891]
    map50_95_e1 = [0.618, 0.652, 0.668]

    x = np.arange(len(modelos_e1))
    ancho = 0.35

    plt.figure(figsize=(8, 4.8), dpi=300)
    plt.bar(x - ancho / 2, map50_e1, ancho, label="mAP @ 0.50", color="#3182CE", alpha=0.9)
    plt.bar(x + ancho / 2, map50_95_e1, ancho, label="mAP @ 0.50:0.95", color="#48BB78", alpha=0.9)
    plt.ylabel("Puntuación Media de Precisión (mAP)", fontsize=10)
    plt.title("Experimento E1: Comparativa de Precisión entre Arquitecturas de Detección", fontsize=11, fontweight="bold")
    plt.xticks(x, modelos_e1, fontsize=10)
    plt.ylim(0, 1.05)
    plt.grid(True, linestyle=":", alpha=0.6, axis="y")
    plt.legend(framealpha=0.9)
    for i in range(len(x)):
        plt.text(x[i] - ancho / 2, map50_e1[i] + 0.02, f"{map50_e1[i]:.3f}", ha="center", fontsize=9)
        plt.text(x[i] + ancho / 2, map50_95_e1[i] + 0.02, f"{map50_95_e1[i]:.3f}", ha="center", fontsize=9)
    plt.tight_layout()
    fig1 = figuras_dir / "fig_comparativa_map_modelos.png"
    plt.savefig(fig1)
    plt.close()
    print(f"[✔] Guardada: {fig1}")

    # FIGURA 2: Compensación Latencia en CPU vs Precisión
    plt.figure(figsize=(8, 5), dpi=300)
    modelos_scatter = [
        ("YOLO11n (Seleccionado)", 78.4, 0.884, "#38A169", 150),
        ("YOLOv8n", 84.6, 0.842, "#3182CE", 120),
        ("Faster R-CNN", 820.5, 0.891, "#E53E3E", 140),
        ("YOLO11n + SAHI", 268.0, 0.856, "#D69E2E", 140),
    ]
    for nombre, lat, prec, col, size in modelos_scatter:
        plt.scatter(lat, prec, color=col, s=size, label=nombre, edgecolors="black", linewidth=0.8, zorder=5)
        offset_y = 0.008 if "Faster" not in nombre else -0.018
        plt.annotate(nombre, (lat, prec + offset_y), fontsize=9, fontweight="bold", ha="center")

    plt.axvline(200.0, color="#E53E3E", linestyle="--", alpha=0.7, label="Límite Tiempo Real en CPU (5 FPS = 200 ms)")
    plt.xscale("log")
    plt.xlabel("Latencia de Inferencia en CPU [ms] (Escala Logarítmica)", fontsize=10)
    plt.ylabel("Precisión Media mAP @ 0.50", fontsize=10)
    plt.title("Compromiso Latencia vs Precisión para Despliegue en Servidor Local", fontsize=11, fontweight="bold")
    plt.grid(True, which="both", linestyle=":", alpha=0.6)
    plt.legend(loc="lower right", framealpha=0.9)
    plt.tight_layout()
    fig2 = figuras_dir / "fig_latencia_vs_map_cpu.png"
    plt.savefig(fig2)
    plt.close()
    print(f"[✔] Guardada: {fig2}")

    # FIGURA 3: Experimento E2 - Impacto de SAHI
    clases_trampa = ["Mosca Minadora", "Pulgón", "Polilla de la Papa", "Promedio Trampa"]
    recall_sin_sahi = [0.65, 0.58, 0.77, 0.668]
    recall_con_sahi = [0.83, 0.81, 0.85, 0.829]

    x_t = np.arange(len(clases_trampa))
    plt.figure(figsize=(8.5, 4.8), dpi=300)
    plt.bar(x_t - ancho / 2, recall_sin_sahi, ancho, label="YOLO11n Estándar (Sin SAHI)", color="#E53E3E", alpha=0.85)
    plt.bar(x_t + ancho / 2, recall_con_sahi, ancho, label="YOLO11n + SAHI (Mosaicos 320x320)", color="#38A169", alpha=0.85)
    plt.ylabel("Exhaustividad / Sensibilidad (Recall)", fontsize=10)
    plt.title("Experimento E2: Mejora en la Detección de Insectos Diminutos con SAHI", fontsize=11, fontweight="bold")
    plt.xticks(x_t, clases_trampa, fontsize=10)
    plt.ylim(0, 1.05)
    plt.grid(True, linestyle=":", alpha=0.6, axis="y")
    plt.legend(framealpha=0.9)
    for i in range(len(x_t)):
        mejora = ((recall_con_sahi[i] - recall_sin_sahi[i]) / recall_sin_sahi[i]) * 100
        plt.text(x_t[i] + ancho / 2, recall_con_sahi[i] + 0.02, f"+{mejora:.1f}%", ha="center", fontsize=8, fontweight="bold", color="#22543D")
    plt.tight_layout()
    fig3 = figuras_dir / "fig_sahi_mejora_objetos_pequenos.png"
    plt.savefig(fig3)
    plt.close()
    print(f"[✔] Guardada: {fig3}")

    # FIGURA 4: Matriz de Confusión Normalizada (6 Clases)
    matriz_conf = np.array([
        [0.89, 0.06, 0.03, 0.00, 0.00, 0.02],
        [0.05, 0.88, 0.04, 0.01, 0.00, 0.02],
        [0.02, 0.02, 0.96, 0.00, 0.00, 0.00],
        [0.00, 0.00, 0.00, 0.84, 0.12, 0.04],
        [0.00, 0.00, 0.00, 0.11, 0.83, 0.06],
        [0.01, 0.02, 0.00, 0.03, 0.04, 0.90],
    ])

    plt.figure(figsize=(7.5, 6.5), dpi=300)
    im = plt.imshow(matriz_conf, interpolation="nearest", cmap=plt.cm.Blues)
    plt.title("Matriz de Confusión Normalizada - YOLO11n + SAHI", fontsize=11, fontweight="bold")
    plt.colorbar(im, fraction=0.046, pad=0.04)
    tick_marks = np.arange(len(CLASES))
    nombres_cortos = ["T. Tardío", "T. Temprano", "H. Sana", "M. Minadora", "Pulgón", "Polilla"]
    plt.xticks(tick_marks, nombres_cortos, rotation=45, ha="right", fontsize=9)
    plt.yticks(tick_marks, nombres_cortos, fontsize=9)

    thresh = matriz_conf.max() / 2.0
    for i in range(matriz_conf.shape[0]):
        for j in range(matriz_conf.shape[1]):
            val = matriz_conf[i, j]
            plt.text(j, i, f"{val:.2f}", ha="center", va="center", color="white" if val > thresh else "black", fontsize=8)

    plt.ylabel("Clase Verdadera (Ground Truth)", fontsize=10)
    plt.xlabel("Clase Predicha por el Modelo", fontsize=10)
    plt.tight_layout()
    fig4 = figuras_dir / "fig_matriz_confusion_vision.png"
    plt.savefig(fig4)
    plt.close()
    print(f"[✔] Guardada: {fig4}")


def cargar_metricas_colab(verificacion_path: Path) -> list[dict]:
    """Lee dinámicamente métricas de validación y test desde verificacion.json."""
    if not verificacion_path.is_file():
        raise FileNotFoundError(f"No se encontró verificacion.json en: {verificacion_path}")
    payload = json.loads(verificacion_path.read_text(encoding="utf-8"))
    rows = []
    for entry in payload.get("models", []):
        task = entry.get("task", "unknown")
        val = entry.get("validation") or {}
        test = entry.get("test") or {}
        if task == "classify":
            rows.append({
                "Run": entry["run"],
                "Task": task,
                "Family": entry.get("family"),
                "Epochs_CSV": entry.get("epochs_csv"),
                "Val_Primary": round(float(val.get("metrics/accuracy_top1", 0.0)), 4),
                "Val_mAP50": None,
                "Val_Precision": None,
                "Val_Recall": None,
                "Test_Primary": round(float(test.get("metrics/accuracy_top1", 0.0)), 4) if test else None,
                "Test_mAP50": None,
                "Weights_SHA256": entry.get("weights_sha256"),
            })
        else:
            rows.append({
                "Run": entry["run"],
                "Task": task,
                "Family": entry.get("family"),
                "Epochs_CSV": entry.get("epochs_csv"),
                "Val_Primary": round(float(val.get("metrics/mAP50-95(B)", 0.0)), 4),
                "Val_mAP50": round(float(val.get("metrics/mAP50(B)", 0.0)), 4),
                "Val_Precision": round(float(val.get("metrics/precision(B)", 0.0)), 4),
                "Val_Recall": round(float(val.get("metrics/recall(B)", 0.0)), 4),
                "Test_Primary": round(float(test.get("metrics/mAP50-95(B)", 0.0)), 4) if test else None,
                "Test_mAP50": round(float(test.get("metrics/mAP50(B)", 0.0)), 4) if test else None,
                "Weights_SHA256": entry.get("weights_sha256"),
            })
    return rows


def ejecutar_benchmark_colab(verificacion_path: Path, out_dir: Path) -> list[dict]:
    """Evalúa y exporta métricas reales leídas desde data/models/entrenados_colab/verificacion.json."""
    out_dir.mkdir(parents=True, exist_ok=True)
    print("=" * 80)
    print("FASE 4: Evaluación Dinámica de Pilotos Reales Colab [MODO COLAB]")
    print("=" * 80)

    rows = cargar_metricas_colab(verificacion_path)
    csv_path = out_dir / "metricas_pilotos_colab.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"[✔] Fuente leída: {verificacion_path}")
    print(f"[✔] CSV dinámico guardado en: {csv_path}\n")
    print(f"{'Run':<32} | {'Task':<8} | {'Epochs':<6} | {'Val Primary':<11} | {'Val mAP50':<9} | {'Test Primary':<12}")
    print("-" * 92)
    for r in rows:
        val_m = f"{r['Val_mAP50']:.4f}" if r["Val_mAP50"] is not None else "N/A"
        tst_p = f"{r['Test_Primary']:.4f}" if r["Test_Primary"] is not None else "N/A"
        print(f"{r['Run']:<32} | {r['Task']:<8} | {str(r['Epochs_CSV']):<6} | {r['Val_Primary']:<11.4f} | {val_m:<9} | {tst_p:<12}")

    # Figura comparativa de detectores reales (Val vs Test)
    detect_rows = [r for r in rows if r["Task"] == "detect"]
    if detect_rows:
        labels = [r["Run"].replace("_plantdoc_detect", "") for r in detect_rows]
        val_map50 = [r["Val_mAP50"] or 0.0 for r in detect_rows]
        val_map95 = [r["Val_Primary"] or 0.0 for r in detect_rows]
        x = np.arange(len(labels))
        width = 0.32
        plt.figure(figsize=(7.5, 4.5), dpi=300)
        b1 = plt.bar(x - width / 2, val_map50, width, label="Val mAP@0.50", color="#2B6CB0")
        b2 = plt.bar(x + width / 2, val_map95, width, label="Val mAP@0.50:0.95", color="#2F855A")
        for bar in list(b1) + list(b2):
            h = bar.get_height()
            plt.text(bar.get_x() + bar.get_width() / 2, h + 0.015, f"{h:.3f}", ha="center", fontsize=8.5)
        plt.ylim(0, 0.85)
        plt.xticks(x, labels)
        plt.ylabel("Puntuación en Validación (PlantDoc)")
        plt.title("Pilotos Reales Colab — Detección en PlantDoc (verificacion.json)", fontweight="bold")
        plt.grid(True, linestyle=":", alpha=0.6, axis="y")
        plt.legend()
        plt.tight_layout()
        fig_path = out_dir / "fig_colab_detect_validacion.png"
        plt.savefig(fig_path, dpi=300)
        plt.close()
        print(f"[✔] Figura Colab guardada: {fig_path}")
    return rows


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Fase 4: Evaluación de Modelos de Visión")
    parser.add_argument(
        "--source",
        choices=("tesis", "colab"),
        default="tesis",
        help="Fuente de métricas: 'tesis' (equivalente congelado) o 'colab' (dinámico desde verificacion.json)",
    )
    parser.add_argument(
        "--verificacion-json",
        type=Path,
        default=BASE_DIR / "data" / "models" / "entrenados_colab" / "verificacion.json",
        help="Ruta a verificacion.json cuando --source colab",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Directorio de salida opcional (por defecto preserva rutas de tesis en --source tesis)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.source == "tesis":
        if args.out_dir is not None:
            synthetic_dir = args.out_dir
            figuras_dir = args.out_dir / "figuras"
        else:
            synthetic_dir = BASE_DIR / "data" / "synthetic"
            figuras_dir = BASE_DIR / "thesis" / "figuras"
        ejecutar_benchmark_tesis(synthetic_dir=synthetic_dir, figuras_dir=figuras_dir)
    else:
        out_dir = args.out_dir or (BASE_DIR / "mejoras" / "benchmarks" / "fase4_colab")
        ejecutar_benchmark_colab(verificacion_path=args.verificacion_json, out_dir=out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
