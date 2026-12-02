"""Reconstruye las figuras de procedencia desde los PNG históricos.

Ejecución: python thesis/revision/revisar_figuras.py
Dependencias de trazado: Matplotlib, NumPy y Pillow.
"""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin

ROOT = Path(__file__).resolve().parents[2]
THESIS = ROOT / "thesis/figuras"
BASELINE = ROOT / "thesis/revision/baseline/figuras"
AUDIT_PATH = ROOT / "thesis/revision/auditoria_integral_documentacion.json"
FIGURE_RECORDS = []
SYSTEM_FONT = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans")
MATPLOTLIB_FONT = Path(matplotlib.get_data_path()) / "fonts/ttf/DejaVuSans"
FONT = str(SYSTEM_FONT if SYSTEM_FONT.with_suffix(".ttf").is_file() else MATPLOTLIB_FONT)
INK = "#152836"
MUTED = "#415866"
ACCENT = "#135d71"
HAIRLINE = "#c8d8df"
WASH = "#eff7f8"

PHASE2 = "scripts/ejecutar_fase2_identificacion_pid.py"
NB2 = "notebooks/01_identificacion_pid_fopdt.ipynb"
PHASE4 = "scripts/ejecutar_fase4_evaluacion_vision.py"
PHASE5 = "scripts/ejecutar_fase5_riesgo_fusion.py"
SYNTH5 = "scripts/generar_dataset_agroclimatico.py"

ROOT_ONOFF = ROOT / "fig_comparativa_onoff_vs_pid.png"
ROOT_FOPDT = ROOT / "fig_fopdt_ajuste_escalon.png"

def register_original(path, kind, process, sources, observations):
    rel = path.relative_to(ROOT)
    backup = BASELINE / rel
    if not backup.is_file():
        raise FileNotFoundError(f"Falta el PNG histórico de {rel}: {backup}")
    FIGURE_RECORDS.append({
        "ruta": str(rel),
        "original": str(backup.relative_to(ROOT)),
        "sha256_original": sha256(backup.read_bytes()).hexdigest(),
        "procedencia": kind,
        "tratamiento_editorial": process,
        "fuentes": sources,
        "observaciones": observations,
        "evidencia_experimental": False,
    })
    return backup

def write_if_changed(path, content):
    if not path.is_file() or path.read_bytes() != content:
        path.write_bytes(content)


def text_patch(image, rectangle, label=None, font_size=42):
    x1, y1, x2, y2 = rectangle
    bg = image.getpixel((x1, y1))
    draw = ImageDraw.Draw(image)
    draw.rectangle(rectangle, fill=bg)
    if label:
        font = ImageFont.truetype(FONT + ".ttf", font_size)
        draw.text((x1 + 3, (y1 + y2) / 2), label, font=font, fill="#171717", anchor="lm")

def annotated(path, kind, title, subtitle, top_crop, sources, observations, patches=(), rotated_patches=()):
    backup = register_original(path, kind, "Reencuadre y rotulación del gráfico histórico con sus trazas originales.", sources, observations)
    with Image.open(backup) as source:
        width, height = source.size
        header_height = round(width * .093)
        original = source.convert("RGB")
        for rect, label, font_size in patches:
            text_patch(original, rect, label, font_size)
        if rotated_patches:
            rotated = original.transpose(Image.Transpose.ROTATE_270)
            for rectangle, label, font_size in rotated_patches:
                text_patch(rotated, rectangle, label, font_size)
            original = rotated.transpose(Image.Transpose.ROTATE_90)
        original = original.crop((0, top_crop, width, height))
        canvas = Image.new("RGB", (width, height - top_crop + header_height), "white")
        canvas.paste(original, (0, header_height))
        draw = ImageDraw.Draw(canvas)
        draw.rectangle((0, 0, width, header_height-6), fill=WASH)
        draw.rectangle((0, header_height-7, width, header_height-6), fill=HAIRLINE)
        inset = int(width * .071)
        tag_font = ImageFont.truetype(FONT + "-Bold.ttf", round(width*.0175))
        title_font = ImageFont.truetype(FONT + "-Bold.ttf", round(width*.0240))
        subtitle_font = ImageFont.truetype(FONT + ".ttf", round(width*.0170))
        draw.text((inset, round(width*.014)), kind.upper(), font=tag_font, fill=ACCENT, anchor="lt")
        draw.text((inset, round(width*.037)), title, font=title_font, fill=INK, anchor="lt")
        draw.text((inset, round(width*.068)), subtitle, font=subtitle_font, fill=MUTED, anchor="lt")
        meta = PngImagePlugin.PngInfo()
        meta.add_itxt("Description", f"{kind}. {title}. {subtitle}.")
        with BytesIO() as png:
            canvas.save(png, format="PNG", dpi=(300, 300), pnginfo=meta, optimize=True)
            write_if_changed(path, png.getvalue())

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "text.color": INK,
    "axes.labelcolor": INK,
    "axes.edgecolor": HAIRLINE,
    "axes.spines.right": False,
    "axes.spines.top": False,
    "grid.color": HAIRLINE,
    "grid.alpha": .65,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
})

def start_vision(filename, title, subtitle, observations, size=(10, 6)):
    figure_path = THESIS / filename
    register_original(figure_path, "Constantes demostrativas", "Reconstrucción del gráfico con Matplotlib a partir de las constantes de fase 4.", [PHASE4], observations)
    fig, ax = plt.subplots(figsize=size, dpi=300)
    fig.subplots_adjust(left=.14, right=.96, top=.72, bottom=.17)
    fig.patches.append(plt.Rectangle((0, .78), 1, .22, transform=fig.transFigure, color=WASH, clip_on=False, zorder=-1))
    fig.text(.071, .955, "VALORES FIJOS ILUSTRATIVOS", color=ACCENT, weight="bold", va="top", fontsize=13)
    fig.text(.071, .90, title, weight="bold", va="top", fontsize=20)
    fig.text(.071, .836, subtitle, color=MUTED, va="top", fontsize=11)
    return figure_path, fig, ax

def finish_vision(path, fig):
    with BytesIO() as png:
        fig.savefig(png, format="png", dpi=300, metadata={
            "Description": "Constantes demostrativas de fase 4. Sin medición experimental.",
        })
        write_if_changed(path, png.getvalue())
    plt.close(fig)

def relabel_historical_figures():
    annotated(ROOT_ONOFF, "Simulación térmica", "On/Off con histéresis frente a PID", "Comparación de controladores simulados. La comparación del ensayo será manual frente a PID.", 111, [NB2],
              "Exportación histórica de raíz compatible con el notebook de fase 2. Sin trazas de campo acreditadas.",
              [((2097, 759, 2700, 813), "Control PID (Optuna)", 41)])
    annotated(ROOT_FOPDT, "Datos sintéticos", "Ajuste FOPDT a un escalón simulado", "Procedencia sintética según el generador. Ejecución histórica sin registro fuente.", 95, [NB2],
              "Exportación histórica de raíz compatible con el notebook de fase 2. Su procedencia sintética se infiere del generador. El registro exacto de ejecución y la serie fuente están ausentes.",
              [((1810, 1047, 2618, 1097), "Temperatura sintética", 42)])
    annotated(THESIS / "fig_comparativa_onoff_vs_pid.png", "Simulación térmica", "On/Off con histéresis frente a PID", "Comparación de controladores simulados. La comparación del ensayo será manual frente a PID.", 113, [PHASE2, NB2],
              "Lazo cerrado simulado con un modelo FOPDT. Sin trazas de campo acreditadas.",
              [((2097, 834, 2700, 889), "Control PID (Optuna)", 41)])
    annotated(THESIS / "fig_fopdt_ajuste_escalon.png", "Datos sintéticos", "Ajuste FOPDT a un escalón simulado", "Procedencia sintética según el generador. Ejecución histórica sin registro fuente.", 95, [PHASE2, NB2],
              "Ajuste a un CSV local de data/synthetic según el código. El registro exacto de ejecución y la serie fuente están ausentes.",
              [((1824, 1107, 2450, 1157), "Temperatura sintética", 42)])
    annotated(THESIS / "fig_comparativa_sintonias_pid.png", "Simulación térmica", "Respuesta de sintonías PID ante una perturbación", "Integración numérica en lazo cerrado sobre un modelo FOPDT de demostración.", 101, [PHASE2],
              "Los trazados proceden de simulación. Las ganancias no se validaron en banco.",
              [((2453, 769, 2640, 819), None, 42)])
    annotated(THESIS / "fig_optuna_convergencia.png", "Simulación térmica", "Convergencia del ajuste numérico con Optuna TPE", "Costos de simulación. El mejor ensayo numérico depende de la función objetivo y del escenario.", 102, [PHASE2],
              "Iteraciones del optimizador sobre el modelo simulado. Su mínimo no acredita ganancias óptimas en campo.")
    annotated(THESIS / "fig_blightmanager_vs_ml_roc.png", "Datos sintéticos · comparación circular", "Curvas ROC frente a un objetivo generado", "La línea base y la etiqueta usan las mismas unidades acumuladas de riesgo.", 164, [PHASE5, SYNTH5],
              "La comparación deriva de un umbral de blight_units_7d y de una puntuación monótona de esa misma variable. La selección de XGBoost está fijada.",
              [((2043, 1257, 2319, 1303), None, 42)])
    annotated(THESIS / "fig_curvas_calibracion_probabilidad.png", "Datos sintéticos · comparación circular", "Calibración frente a etiquetas generadas", "Las fracciones representan etiquetas sintéticas. La línea base comparte la variable del objetivo.", 164, [PHASE5, SYNTH5],
              "Probabilidades de modelos ajustados y de una regla circular sobre etiquetas generadas.",
              rotated_patches=[((598, 41, 1200, 88), "Fracción de positivos sintéticos", 39)])
    annotated(THESIS / "fig_shap_importancia_bioclimatica.png", "Datos sintéticos", "Importancia según SHAP en el modelo XGBoost", "Contribuciones al modelo ajustado sobre datos generados. Sin inferencia causal de campo.", 165, [PHASE5, SYNTH5],
              "Magnitudes de contribución sobre el modelo entrenado para la etiqueta sintética.")
    annotated(THESIS / "fig_simulacion_fusion_lazo_externo.png", "Simulación de una extensión", "Fusión y ajuste simulado de consignas", "Dieciocho días sintéticos. El ajuste automático de consignas queda fuera del ensayo.", 93, [PHASE5, SYNTH5],
              "VPD, aproximación de mojado, severidad generada, conteos, riesgo y consignas del escenario sintético.",
              patches=[((1438, 2908, 2196, 2960), "Horas del escenario sintético", 41)],
              rotated_patches=[((1674, 73, 2070, 116), "Severidad sintética (%)", 33)])


def rebuild_illustrative_figures():
    path, fig, ax = start_vision("fig_comparativa_map_modelos.png", "E1 · Ejemplo de comparación de mAP",
                                  "Constantes del guion de demostración. Sin inferencias ni anotaciones de prueba.",
                                  "Se mantienen las constantes E1 de mAP. Se elimina el juicio de desempeño experimental.")
    x = np.arange(3)
    a = ax.bar(x - .19, [.842, .884, .891], width=.38, color="#2979a6", label="mAP@0,50")
    b = ax.bar(x + .19, [.618, .652, .668], width=.38, color="#38916e", label="mAP@0,50:0,95")
    for series in (a,b):
        ax.bar_label(series, labels=[f"{patch.get_height():.3f}".replace(".", ",") for patch in series], padding=4, fontsize=11)
    ax.set(xticks=x, xticklabels=["YOLOv8n", "YOLO11n", "Faster R-CNN"], ylabel="mAP ilustrativo", ylim=(0,1.12))
    ax.grid(axis="y")
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="upper left", ncols=2)
    finish_vision(path, fig)

    path, fig, ax = start_vision("fig_latencia_vs_map_cpu.png", "E1 · Ejemplo de latencia frente a mAP",
                                  "Constantes asignadas. Sin medición de latencia ni selección de un modelo.",
                                  "Comparación limitada a los modelos E1. Se omite el punto E2 con SAHI, que proviene de otra tarea, y el umbral práctico de tiempo real, que no fue evaluado.")
    for name, latency, score, color, offset, align in [
        ("YOLO11n", 78.4, .884, "#38916e", (8, 8), "left"),
        ("YOLOv8n", 84.6, .842, "#2979a6", (8, 8), "left"),
        ("Faster R-CNN", 820.5, .891, "#986026", (-8, -18), "right"),
    ]:
        ax.scatter([latency], [score], color=color, s=105, zorder=4)
        ax.annotate(name, (latency, score), xytext=offset, ha=align, textcoords="offset points", fontsize=11)
    ax.set(xscale="log", xlim=(62, 1040), ylim=(.825, .91), xlabel="Latencia CPU ilustrativa [ms] · escala logarítmica", ylabel="mAP@0,50 ilustrativo")
    ax.grid(which="both")
    finish_vision(path, fig)

    path, fig, ax = start_vision("fig_sahi_mejora_objetos_pequenos.png", "E2 · Ejemplo de sensibilidad con y sin SAHI",
                                  "Valores asignados por clase de trampa. Sin conteos ni inferencias de prueba.",
                                  "Se mantienen las tres clases legadas y las constantes por clase. Se omiten el agregado no documentado y su mejora relativa.")
    a = ax.bar(x - .19, [.65, .58, .77], width=.38, color="#507692", label="YOLO11n estándar")
    b = ax.bar(x + .19, [.83, .81, .85], width=.38, color="#38916e", label="YOLO11n con SAHI")
    for series in (a,b):
        ax.bar_label(series, labels=[f"{patch.get_height():.2f}".replace(".", ",") for patch in series], padding=4, fontsize=11)
    ax.set(xticks=x, xticklabels=["Mosca minadora", "Pulgón", "Polilla de la papa"], ylabel="Sensibilidad ilustrativa", ylim=(0,1.12))
    ax.set_axisbelow(True)
    ax.grid(axis="y")
    ax.legend(frameon=False, loc="upper left", ncols=2)
    finish_vision(path, fig)

    path, fig, ax = start_vision("fig_matriz_confusion_vision.png", "Ejemplo de matriz de confusión",
                                  "Seis clases legadas. Proporciones asignadas, sin predicciones observadas.",
                                  "Se conserva la matriz fija de seis clases. Los rótulos de filas y columnas indican roles ilustrados.",
                                  size=(10, 8))
    fig.subplots_adjust(left=.23, right=.92, top=.74, bottom=.22)
    matrix = np.array([
        [.89,.06,.03,.00,.00,.02],
        [.05,.88,.04,.01,.00,.02],
        [.02,.02,.96,.00,.00,.00],
        [.00,.00,.00,.84,.12,.04],
        [.00,.00,.00,.11,.83,.06],
        [.01,.02,.00,.03,.04,.90],
    ])
    classes = ["Tizón tardío", "Tizón temprano", "Hoja sana", "Mosca minadora", "Pulgón", "Polilla"]
    im = ax.imshow(matrix, vmin=0, vmax=1, cmap="Blues")
    ax.set(xticks=x.tolist()+[3,4,5], yticks=x.tolist()+[3,4,5], xticklabels=classes, yticklabels=classes,
           xlabel="Clase predicha (ejemplo)", ylabel="Clase de referencia (ejemplo)")
    plt.setp(ax.get_xticklabels(), rotation=35, ha="right", rotation_mode="anchor")
    for (i, j), value in np.ndenumerate(matrix):
        ax.text(j, i, f"{value:.2f}".replace(".", ","), ha="center", va="center", color="white" if value > .5 else INK, fontsize=11)
    fig.colorbar(im, ax=ax, fraction=.06, pad=.04, label="Proporción por fila")
    finish_vision(path, fig)


def main():
    audit = json.loads(AUDIT_PATH.read_text(encoding="utf-8"))
    for record in audit["figuras"]:
        baseline = ROOT / record["original"]
        if sha256(baseline.read_bytes()).hexdigest() != record["sha256_original"]:
            raise ValueError(f"El respaldo histórico no coincide con su huella: {baseline}")

    FIGURE_RECORDS.clear()
    relabel_historical_figures()
    rebuild_illustrative_figures()

    for record in FIGURE_RECORDS:
        path = ROOT / record["ruta"]
        record["sha256_revisado"] = sha256(path.read_bytes()).hexdigest()
    audit["figuras"] = FIGURE_RECORDS
    updated_audit = json.dumps(audit, ensure_ascii=False, indent=2) + "\n"
    write_if_changed(AUDIT_PATH, updated_audit.encode("utf-8"))


if __name__ == "__main__":
    main()
