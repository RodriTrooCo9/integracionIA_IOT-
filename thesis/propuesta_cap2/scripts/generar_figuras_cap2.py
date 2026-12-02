#!/usr/bin/env python3
"""
Genera las 4 figuras originales a 300 DPI para el Capítulo II (Propuesta USB / APA 7).
Salidas en: thesis/propuesta_cap2/figuras/
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

OUT_DIR = "/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/figuras"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.edgecolor": "#333333",
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def draw_box(ax, x, y, w, h, text, fc="#F4F6F9", ec="#2C3E50", lw=1.3,
             fontsize=9, fontweight="normal", text_color="#1A252F",
             radius=0.02, alpha=1.0, zorder=3):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.012,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw, alpha=alpha, zorder=zorder
    )
    ax.add_patch(box)
    ax.text(
        x + w / 2, y + h / 2, text,
        ha="center", va="center", fontsize=fontsize, fontweight=fontweight,
        color=text_color, zorder=zorder + 1, linespacing=1.25
    )
    return box


def draw_arrow(ax, x1, y1, x2, y2, color="#2C3E50", lw=1.4, style="-|>",
               rad=0.0, ls="-", zorder=2):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle=style, mutation_scale=13,
        color=color, linewidth=lw, linestyle=ls,
        connectionstyle=f"arc3,rad={rad}", zorder=zorder
    )
    ax.add_patch(arr)
    return arr


# ==============================================================================
# FIGURA 1: Triángulo fitopatológico y microclima en papa bajo invernadero
# ==============================================================================
def generar_fig1():
    fig, ax = plt.subplots(figsize=(10.5, 6.6))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.6)
    ax.axis("off")

    # Coordenadas del triángulo principal (desplazado a la izquierda para dejar leyenda/intervención clara)
    v_top = (4.2, 5.15)     # Ambiente
    v_left = (1.65, 1.35)   # Hospedante
    v_right = (6.75, 1.35)  # Patógeno/Plaga

    # Triángulo sombreado suave
    tri = Polygon(
        [v_top, v_left, v_right],
        closed=True, facecolor="#EBF5FB", edgecolor="#1F618D",
        linewidth=2.2, alpha=0.85, zorder=1
    )
    ax.add_patch(tri)

    # Centro del triángulo: Epifitia / Daño
    ax.text(
        4.2, 2.75,
        "INTERACCIÓN EPIDÉMICA\n(Riesgo de epifitia > UDE)\n\n"
        "• Germinación de esporangios\n"
        "• Penetración y colonización\n"
        "• Severidad foliar > 5 %",
        ha="center", va="center", fontsize=8.8, fontweight="bold",
        color="#78281F",
        bbox=dict(boxstyle="round,pad=0.45", fc="#FDEDEC", ec="#C0392B", lw=1.5),
        zorder=4
    )

    # Vértice Superior: Ambiente Favorable
    draw_box(
        ax, 2.05, 5.05, 4.3, 1.25,
        "AMBIENTE FAVORABLE (MICROCLIMA)\n"
        "• T° aire: 12–22 °C  |  HR ≥ 90 %\n"
        "• DPV < 0,4 kPa  |  Hoja mojada (LWH ≥ 6 h)\n"
        "• Condensación (T_hoja ≤ T_dp) a 3.600 m s. n. m.",
        fc="#D4EFDF", ec="#1E8449", lw=1.6, fontsize=8.0, fontweight="bold"
    )

    # Vértice Izquierdo: Hospedante Susceptible
    draw_box(
        ax, 0.15, 0.35, 3.6, 1.25,
        "HOSPEDANTE SUSCEPTIBLE\n"
        "• Solanum tuberosum L. (papa)\n"
        "• Óptimo día: 20–25 °C | noche: 10–15 °C\n"
        "• Estrés térmico/hídrico eleva vulnerabilidad",
        fc="#FCF3CF", ec="#B7950B", lw=1.6, fontsize=8.0, fontweight="bold"
    )

    # Vértice Derecho: Patógeno / Plaga
    draw_box(
        ax, 4.6, 0.35, 3.7, 1.25,
        "PATÓGENO Y PLAGAS OBJETIVO\n"
        "• Phytophthora infestans (tizón tardío)\n"
        "• Alternaria solani (tizón temprano)\n"
        "• Vectores: B. tabaci, T. vaporariorum, M. persicae",
        fc="#FADBD8", ec="#922B21", lw=1.6, fontsize=8.0, fontweight="bold"
    )

    # Panel derecho: Intervención del Sistema Integrado IoT-PID-IA
    draw_box(
        ax, 8.55, 3.75, 1.8, 2.35,
        "CONTROL PID + IoT\n(Rompe vértice ambiental)\n\n"
        "• T° estable en rango\n"
        "• HR: 60–80 %\n"
        "• DPV: 0,4–1,2 kPa\n"
        "• Evita T_hoja ≤ T_dp\n"
        "• LWH < umbral Hutton",
        fc="#D6EAF8", ec="#1B4F72", lw=1.6, fontsize=8.1, fontweight="bold"
    )

    draw_box(
        ax, 8.55, 0.75, 1.8, 2.35,
        "VISIÓN IA + FUSIÓN\n(Alerta temprana MIP)\n\n"
        "• YOLO26n + SAHI\n"
        "• Umbral por validar\n"
        "• XGBoost + SHAP\n"
        "• Fusión clima-visión\n"
        "• Acción antes del NDE",
        fc="#E8DAEF", ec="#6C3483", lw=1.6, fontsize=8.1, fontweight="bold"
    )

    # Flechas de intervención
    draw_arrow(ax, 8.55, 5.35, 6.4, 5.65, color="#1B4F72", lw=1.8, style="-|>")
    ax.text(7.45, 5.78, "Regulación activa", fontsize=8, color="#1B4F72",
            ha="center", fontweight="bold")

    draw_arrow(ax, 8.55, 1.75, 8.32, 1.25, color="#6C3483", lw=1.8, style="-|>")
    draw_arrow(ax, 8.55, 2.25, 5.65, 2.65, color="#6C3483", lw=1.6, ls="--", style="-|>")
    ax.text(7.35, 2.65, "Alerta temprana", fontsize=8, color="#6C3483",
            ha="center", fontweight="bold")

    plt.tight_layout(pad=0.3)
    out = os.path.join(OUT_DIR, "fig1_triangulo_enfermedad_microclima.png")
    plt.savefig(out, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ==============================================================================
# FIGURA 2: Lazo de control PID discreto en rango partido + lazo supervisor
# ==============================================================================
def generar_fig2():
    fig, ax = plt.subplots(figsize=(11.5, 6.2))
    ax.set_xlim(0, 11.5)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    # Contenedor Lazo Externo (Servidor)
    outer_bg = FancyBboxPatch(
        (0.25, 4.45), 11.0, 1.5,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor="#F4ECF7", edgecolor="#7D3C98", linewidth=1.4, linestyle="--", zorder=1
    )
    ax.add_patch(outer_bg)
    ax.text(0.45, 5.75, "LAZO EXTERNO SUPERVISOR EN CASCADA (Servidor FastAPI — worker.py)",
            fontsize=8.8, fontweight="bold", color="#5B2C6F")

    draw_box(
        ax, 0.55, 4.65, 3.2, 0.85,
        "Estado Fenológico y Psicrometría\n(DPV, T_dp, Riesgo P. infestans)",
        fc="#FFFFFF", ec="#7D3C98", fontsize=8.4
    )
    draw_box(
        ax, 4.35, 4.65, 3.1, 0.85,
        "Supervisor Multicriterio\n(Optimización de consigna T_ref)",
        fc="#FFFFFF", ec="#7D3C98", fontsize=8.4
    )
    draw_box(
        ax, 8.05, 4.65, 2.9, 0.85,
        "Publicación MQTT (QoS 1)\nConsigna r[k] hacia ESP32",
        fc="#FFFFFF", ec="#7D3C98", fontsize=8.4
    )
    draw_arrow(ax, 3.75, 5.08, 4.35, 5.08, color="#5B2C6F", lw=1.5)
    draw_arrow(ax, 7.45, 5.08, 8.05, 5.08, color="#5B2C6F", lw=1.5)

    # Contenedor Lazo Interno (ESP32)
    inner_bg = FancyBboxPatch(
        (0.25, 0.35), 11.0, 3.8,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor="#EBF5FB", edgecolor="#1F618D", linewidth=1.5, zorder=1
    )
    ax.add_patch(inner_bg)
    ax.text(0.45, 3.92, "LAZO INTERNO RÁPIDO EN BORDE (ESP32 DevKit V1 — 10 Hz, T_s = 0,1 s)",
            fontsize=8.8, fontweight="bold", color="#154360")

    # Bajada de consigna r[k]
    draw_arrow(ax, 9.5, 4.65, 9.5, 4.25, color="#5B2C6F", lw=1.4, ls="-")
    ax.plot([9.5, 1.05], [4.25, 4.25], color="#5B2C6F", lw=1.4)
    draw_arrow(ax, 1.05, 4.25, 1.05, 3.05, color="#5B2C6F", lw=1.4)
    ax.text(1.2, 3.45, "r[k]", fontsize=9, fontweight="bold", color="#5B2C6F")

    # Sumador
    circle = patches.Circle((1.05, 2.8), 0.24, facecolor="#FFFFFF", edgecolor="#1F618D", lw=1.6, zorder=4)
    ax.add_patch(circle)
    ax.text(1.05, 2.8, "Σ", ha="center", va="center", fontsize=11, fontweight="bold", color="#154360", zorder=5)
    ax.text(0.86, 2.95, "+", fontsize=9, fontweight="bold", color="#154360", zorder=5)
    ax.text(0.86, 2.52, "−", fontsize=10, fontweight="bold", color="#C0392B", zorder=5)

    # Error e[k] -> PID Discreto
    draw_arrow(ax, 1.29, 2.8, 1.85, 2.8, color="#154360", lw=1.5)
    ax.text(1.55, 2.95, "e[k]", fontsize=8.5, fontweight="bold", color="#154360", ha="center")

    draw_box(
        ax, 1.85, 2.15, 2.6, 1.3,
        "PID Discreto (SIMC / Optuna)\n"
        "• P: K_p · e[k]\n"
        "• I: Anti-windup (clamping)\n"
        "• D: Derivada sobre y_f[k]",
        fc="#FFFFFF", ec="#1F618D", lw=1.5, fontsize=8.1
    )

    # u[k] -> Split-Range
    draw_arrow(ax, 4.45, 2.8, 5.0, 2.8, color="#154360", lw=1.5)
    ax.text(4.72, 2.95, "u[k]", fontsize=8.5, fontweight="bold", color="#154360", ha="center")

    draw_box(
        ax, 5.0, 2.25, 1.75, 1.1,
        "Rango Partido\n(Split-Range)\n[−100, +100]\n+ banda muerta",
        fc="#FEF9E7", ec="#B7950B", lw=1.5, fontsize=8.1, fontweight="bold"
    )

    # Actuadores: Calefactor (arriba) y Extractor (abajo)
    draw_box(
        ax, 7.25, 2.95, 1.85, 0.72,
        "u > 0: Calefactor PTC\nSSR 220V (ventana 2 s)",
        fc="#FDEDEC", ec="#C0392B", lw=1.4, fontsize=7.9
    )
    draw_box(
        ax, 7.25, 1.95, 1.85, 0.72,
        "u < 0: Extractor 12V\nMOSFET PWM 25 kHz",
        fc="#E8F8F5", ec="#117864", lw=1.4, fontsize=7.9
    )
    draw_arrow(ax, 6.75, 2.95, 7.25, 3.3, color="#C0392B", lw=1.4)
    draw_arrow(ax, 6.75, 2.65, 7.25, 2.3, color="#117864", lw=1.4)

    # Planta FOPDT
    draw_box(
        ax, 9.5, 2.2, 1.55, 1.2,
        "Planta Térmica\nInvernadero FOPDT\nK·e^(−θs) / (τs+1)",
        fc="#EAEDED", ec="#2C3E50", lw=1.5, fontsize=8.0, fontweight="bold"
    )
    draw_arrow(ax, 9.1, 3.3, 9.5, 3.0, color="#2C3E50", lw=1.4)
    draw_arrow(ax, 9.1, 2.3, 9.5, 2.6, color="#2C3E50", lw=1.4)

    # Perturbaciones d(t)
    draw_arrow(ax, 10.27, 3.85, 10.27, 3.4, color="#7F8C8D", lw=1.4)
    ax.text(10.27, 3.92, "d(t) clima ext.", fontsize=7.8, color="#566573", ha="center", fontweight="bold")

    # Rama de realimentación (abajo)
    ax.plot([10.27, 10.27], [2.2, 0.95], color="#154360", lw=1.4)
    draw_arrow(ax, 10.27, 0.95, 8.75, 0.95, color="#154360", lw=1.4)
    ax.text(9.6, 1.1, "y(t)", fontsize=8.5, fontweight="bold", color="#154360")

    draw_box(
        ax, 6.95, 0.55, 1.8, 0.8,
        "Sensor SHT31 (I²C)\nAdquisición digital",
        fc="#FFFFFF", ec="#1F618D", lw=1.3, fontsize=8.0
    )
    draw_arrow(ax, 6.95, 0.95, 6.25, 0.95, color="#154360", lw=1.4)

    draw_box(
        ax, 4.35, 0.55, 1.9, 0.8,
        "Filtro Hampel (MAD)\nSupresión de outliers",
        fc="#FFFFFF", ec="#1F618D", lw=1.3, fontsize=8.0
    )
    draw_arrow(ax, 4.35, 0.95, 3.65, 0.95, color="#154360", lw=1.4)

    draw_box(
        ax, 1.85, 0.55, 1.8, 0.8,
        "Filtro EMA (α)\nSuavizado para D",
        fc="#FFFFFF", ec="#1F618D", lw=1.3, fontsize=8.0
    )

    # Retorno al sumador y hacia derivador
    ax.plot([1.85, 1.05], [0.95, 0.95], color="#154360", lw=1.4)
    draw_arrow(ax, 1.05, 0.95, 1.05, 2.56, color="#154360", lw=1.4)
    ax.text(1.45, 1.12, "y_f[k]", fontsize=8.5, fontweight="bold", color="#154360")

    # Flecha de y_f[k] al bloque PID (derivada sobre PV)
    draw_arrow(ax, 2.75, 1.35, 2.75, 2.15, color="#1F618D", lw=1.2, ls="--")
    ax.text(3.35, 1.72, "y_f[k] (derivada PV)", fontsize=7.6, color="#1F618D", ha="center")

    plt.tight_layout(pad=0.3)
    out = os.path.join(OUT_DIR, "fig2_lazo_control_pid_cascada.png")
    plt.savefig(out, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ==============================================================================
# FIGURA 3: Flujo conceptual de visión YOLO + SAHI y fusión multimodal XGBoost/SHAP
# ==============================================================================
def generar_fig3():
    fig, ax = plt.subplots(figsize=(11.6, 6.2))
    ax.set_xlim(0, 11.6)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    # Rama Superior: Visión Artificial
    bg_vis = FancyBboxPatch(
        (0.25, 3.35), 8.2, 2.55,
        boxstyle="round,pad=0.02,rounding_size=0.05",
        facecolor="#EBF5FB", edgecolor="#2471A3", linewidth=1.3, zorder=1
    )
    ax.add_patch(bg_vis)
    ax.text(0.45, 5.65, "RAMA A: DETECCIÓN VISUAL DE LESIONES Y VECTORES (ONNX Runtime CPU)",
            fontsize=8.7, fontweight="bold", color="#1B4F72")

    draw_box(
        ax, 0.45, 3.85, 1.7, 1.35,
        "Captura de Imagen\nAlta Resolución\n(Follaje / Trampa)",
        fc="#FFFFFF", ec="#2471A3", fontsize=8.1
    )
    draw_box(
        ax, 2.45, 3.85, 1.85, 1.35,
        "Particionado SAHI\nParches 320×320 px\ncon solapamiento",
        fc="#FFFFFF", ec="#2471A3", fontsize=8.1
    )
    draw_box(
        ax, 4.6, 3.85, 1.85, 1.35,
        "YOLO26n / YOLO11n\nNMS-free, ProgLoss\ny STAL (objetos peq.)",
        fc="#D6EAF8", ec="#1B4F72", fontsize=8.1, fontweight="bold"
    )
    draw_box(
        ax, 6.75, 3.85, 1.5, 1.35,
        "Fusión de Cajas\nIoU, severidad (%),\nconteo vector",
        fc="#FFFFFF", ec="#2471A3", fontsize=8.1
    )

    draw_arrow(ax, 2.15, 4.52, 2.45, 4.52, color="#1B4F72", lw=1.5)
    draw_arrow(ax, 4.3, 4.52, 4.6, 4.52, color="#1B4F72", lw=1.5)
    draw_arrow(ax, 6.45, 4.52, 6.75, 4.52, color="#1B4F72", lw=1.5)

    # Rama Inferior: Riesgo Bioclimático Tabular
    bg_tab = FancyBboxPatch(
        (0.25, 0.35), 8.2, 2.6,
        boxstyle="round,pad=0.02,rounding_size=0.05",
        facecolor="#E8F8F5", edgecolor="#148F77", linewidth=1.3, zorder=1
    )
    ax.add_patch(bg_tab)
    ax.text(0.45, 2.7, "RAMA B: MODELADO BIOCLIMÁTICO PREVENTIVO Y EXPLICABILIDAD (XGBoost + SHAP)",
            fontsize=8.7, fontweight="bold", color="#0E6251")

    draw_box(
        ax, 0.45, 0.8, 1.7, 1.35,
        "Series InfluxDB\nT°, HR, DPV, LWH,\nCriterios de Hutton",
        fc="#FFFFFF", ec="#148F77", fontsize=8.1
    )
    draw_box(
        ax, 2.45, 0.8, 1.85, 1.35,
        "Clasificador XGBoost\nEnsamble tabular\nregularizado",
        fc="#D1F2EB", ec="#0E6251", fontsize=8.1, fontweight="bold"
    )
    draw_box(
        ax, 4.6, 0.8, 1.85, 1.35,
        "Calibración Isotónica\nEvaluación Brier,\nROC-AUC y PR-AUC",
        fc="#FFFFFF", ec="#148F77", fontsize=8.1
    )
    draw_box(
        ax, 6.75, 0.8, 1.5, 1.35,
        "Valores SHAP\nAtribución aditiva\npor variable climática",
        fc="#FFFFFF", ec="#148F77", fontsize=8.1
    )

    draw_arrow(ax, 2.15, 1.48, 2.45, 1.48, color="#0E6251", lw=1.5)
    draw_arrow(ax, 4.3, 1.48, 4.6, 1.48, color="#0E6251", lw=1.5)
    draw_arrow(ax, 6.45, 1.48, 6.75, 1.48, color="#0E6251", lw=1.5)

    # Convergencia: Fusión Multimodal y Salida
    draw_box(
        ax, 9.1, 2.3, 2.25, 1.65,
        "FUSIÓN MULTIMODAL\nPONDERADA\n\n"
        "• Evidencia visual E_vis\n"
        "• Riesgo climático P_clima\n"
        "• Tendencia temporal",
        fc="#FEF5E7", ec="#B9770E", lw=1.8, fontsize=8.3, fontweight="bold"
    )

    draw_arrow(ax, 8.25, 4.52, 9.1, 3.45, color="#1B4F72", lw=1.6)
    ax.text(8.75, 4.35, "E_vis", fontsize=8.1, fontweight="bold", color="#1B4F72", ha="center",
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))
    draw_arrow(ax, 8.25, 1.48, 9.1, 2.75, color="#0E6251", lw=1.6)
    ax.text(8.77, 1.25, "P_clima\n+ SHAP", fontsize=7.5, fontweight="bold", color="#0E6251", ha="center",
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))

    draw_box(
        ax, 9.1, 0.45, 2.25, 1.25,
        "SALIDA ACCIONABLE MIP\n• Alerta Telegram / Django\n• Registro SQLite WAL\n• Ajuste consigna cascada",
        fc="#FDEDEC", ec="#922B21", lw=1.5, fontsize=8.0, fontweight="bold"
    )
    draw_arrow(ax, 10.22, 2.3, 10.22, 1.7, color="#922B21", lw=1.7)

    plt.tight_layout(pad=0.3)
    out = os.path.join(OUT_DIR, "fig3_flujo_vision_sahi_fusion.png")
    plt.savefig(out, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ==============================================================================
# FIGURA 4: Arquitectura IoT por capas ISO/IEC 30141 / ITU-T Y.4000
# ==============================================================================
def generar_fig4():
    fig, ax = plt.subplots(figsize=(11.5, 6.6))
    ax.set_xlim(0, 11.5)
    ax.set_ylim(0, 6.6)
    ax.axis("off")

    # Pilares transversales laterales (Seguridad y Gestión/VDI 2206)
    draw_box(
        ax, 0.25, 0.4, 1.35, 5.8,
        "SEGURIDAD\nTRANSVERSAL\n(NISTIR 8228)\n\n"
        "• Mosquitto auth\n  PBKDF2-SHA512\n"
        "• Tokens API /\n  InfluxDB\n"
        "• Validación física\n  en firmware\n"
        "• Seg. eléctrica\n  NB 777:2024",
        fc="#FDEDEC", ec="#922B21", lw=1.5, fontsize=7.9, fontweight="bold"
    )

    draw_box(
        ax, 9.9, 0.4, 1.35, 5.8,
        "GESTIÓN Y\nVERIFICACIÓN\n(VDI/VDE 2206)\n\n"
        "• Watchdog 10 s\n  en ESP32\n"
        "• Resiliencia Edge\n  ante caída Wi-Fi\n"
        "• Modelo en V\n  y trazabilidad\n"
        "• Contenedores\n  Docker",
        fc="#F4ECF7", ec="#6C3483", lw=1.5, fontsize=7.9, fontweight="bold"
    )

    # Capa 4: Aplicación
    draw_box(
        ax, 1.9, 4.95, 7.7, 1.25, "",
        fc="#EBF5FB", ec="#1B4F72", lw=1.5, zorder=1
    )
    ax.text(2.1, 5.98, "CAPA 4: APLICACIÓN Y USUARIO (ISO/IEC 30141 — Dominio Usuario/Aplicación)",
            fontsize=8.5, fontweight="bold", color="#1B4F72", zorder=2)
    draw_box(ax, 2.15, 5.1, 2.25, 0.72, "Grafana 10.4.1\nDashboards microclima", fc="#FFFFFF", ec="#2471A3", fontsize=8.0)
    draw_box(ax, 4.65, 5.1, 2.25, 0.72, "Plataforma Web Django\nGestión y monitoreo", fc="#FFFFFF", ec="#2471A3", fontsize=8.0)
    draw_box(ax, 7.15, 5.1, 2.25, 0.72, "Bot de Telegram\nAlertas tempranas MIP", fc="#FFFFFF", ec="#2471A3", fontsize=8.0)

    # Capa 3: Procesamiento y Middleware
    draw_box(
        ax, 1.9, 3.35, 7.7, 1.3, "",
        fc="#E8F8F5", ec="#117864", lw=1.5, zorder=1
    )
    ax.text(2.1, 4.43, "CAPA 3: PROCESAMIENTO Y MIDDLEWARE (Servicios IoT, Analítica e IA)",
            fontsize=8.5, fontweight="bold", color="#0E6251", zorder=2)
    draw_box(ax, 2.1, 3.5, 1.7, 0.75, "Mosquitto 2.0.18\nBroker MQTT", fc="#FFFFFF", ec="#148F77", fontsize=7.9)
    draw_box(ax, 3.95, 3.5, 1.8, 0.75, "Telegraf 1.30.0 →\nInfluxDB 2.7.5", fc="#FFFFFF", ec="#148F77", fontsize=7.9)
    draw_box(ax, 5.9, 3.5, 1.85, 0.75, "FastAPI + worker.py\nCascada, YOLO, XGB", fc="#FFFFFF", ec="#148F77", fontsize=7.9)
    draw_box(ax, 7.9, 3.5, 1.5, 0.75, "SQLite WAL\nPersistencia local", fc="#FFFFFF", ec="#148F77", fontsize=7.9)

    # Capa 2: Red y Transporte
    draw_box(
        ax, 1.9, 2.0, 7.7, 1.05, "",
        fc="#FEF9E7", ec="#B7950B", lw=1.5, zorder=1
    )
    ax.text(2.1, 2.83, "CAPA 2: RED Y TRANSPORTE (Acceso e Intercambio de Recursos)",
            fontsize=8.5, fontweight="bold", color="#7D6608", zorder=2)
    draw_box(ax, 2.15, 2.12, 2.3, 0.58, "Wi-Fi IEEE 802.11 b/g/n\nEnlace inalámbrico 2,4 GHz", fc="#FFFFFF", ec="#B7950B", fontsize=7.9)
    draw_box(ax, 4.65, 2.12, 2.35, 0.58, "MQTT (ISO/IEC 20922)\nTelemetría 1 Hz / QoS 0–1", fc="#FFFFFF", ec="#B7950B", fontsize=7.9)
    draw_box(ax, 7.2, 2.12, 2.2, 0.58, "HTTP / REST (JSON)\nAPIs e inferencia visual", fc="#FFFFFF", ec="#B7950B", fontsize=7.9)

    # Capa 1: Percepción y Borde
    draw_box(
        ax, 1.9, 0.4, 7.7, 1.3, "",
        fc="#F2F3F4", ec="#2C3E50", lw=1.5, zorder=1
    )
    ax.text(2.1, 1.48, "CAPA 1: PERCEPCIÓN Y CONTROL EN BORDE (Dominio Físico y Entidad Invernadero)",
            fontsize=8.5, fontweight="bold", color="#1A252F", zorder=2)
    draw_box(ax, 2.1, 0.55, 2.1, 0.75, "ESP32 DevKit V1\nPID 10 Hz, Hampel+EMA", fc="#D6EAF8", ec="#1F618D", fontsize=7.9, fontweight="bold")
    draw_box(ax, 4.35, 0.55, 2.5, 0.75, "Sensores: SHT31 (I²C), BH1750,\nDS18B20, Capacitivo v1.2, Flotador", fc="#FFFFFF", ec="#2C3E50", fontsize=7.7)
    draw_box(ax, 7.0, 0.55, 2.4, 0.75, "Actuadores: Calefactor SSR,\nExtractor PWM, Humid., Bomba", fc="#FFFFFF", ec="#2C3E50", fontsize=7.7)

    # Flechas verticales bidireccionales entre capas
    for x in [3.2, 5.75, 8.2]:
        draw_arrow(ax, x, 1.7, x, 2.0, color="#2C3E50", lw=1.3, style="<|-|>")
        draw_arrow(ax, x, 3.05, x, 3.35, color="#2C3E50", lw=1.3, style="<|-|>")
        draw_arrow(ax, x, 4.65, x, 4.95, color="#2C3E50", lw=1.3, style="<|-|>")

    plt.tight_layout(pad=0.3)
    out = os.path.join(OUT_DIR, "fig4_arquitectura_iot_capas.png")
    plt.savefig(out, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    generar_fig1()
    generar_fig2()
    generar_fig3()
    generar_fig4()
    print("Figuras generadas correctamente en:", OUT_DIR)
