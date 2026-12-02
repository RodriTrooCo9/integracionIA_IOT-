#!/usr/bin/env python3
"""
Ensamblador final del documento Word unificado de la tesis:
  - Conserva Portada, Preliminares y Capítulo I del borrador original (solo lectura).
  - Aplica únicamente en la copia nueva las correcciones limpias (INC-07 a INC-23,
    eliminación de comentario id="0" y fuentes residuales Gungsuh/Cardo/Roboto,
    unificación APA 7 / USB: A4, márgenes 2.54 cm, Times New Roman 12 pt, interlineado 2.0).
  - Retira 2. ANTECEDENTES duplicados del Cap. I y renumera Cap. I sin saltos.
  - Reemplaza el antiguo Cap. II + BIOGRAFÍAS + enlace final por el nuevo
    CAPÍTULO II. FUNDAMENTACIÓN TEÓRICA Y LEGAL + REFERENCIAS (92 entradas APA 7),
    con numeración continua de Tablas (Tabla 1..7) y Figuras (Figura 1..5).

Salida:
  /home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/TG-I_Tesis_alvaro_rodrigo_PROPUESTA_UNIFICADA.docx
"""

import os
import re
import shutil
import sys
import zipfile
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPTS_DIR)

from compilar_cap2_docx import (
    latex_to_unicode,
    add_formatted_runs,
    set_paragraph_format,
    set_apa_table_borders,
    set_row_bottom_border,
    set_row_cant_split,
)

BORRADOR_PATH = "/home/rodrigo/Desktop/IOTtesis/thesis/borrador/TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx"
CAP2_MD_PATH = "/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/capitulo_02_marco_teorico_PROPUESTA.md"
OUTPUT_PATH = "/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/TG-I_Tesis_alvaro_rodrigo_PROPUESTA_UNIFICADA.docx"


def force_tnr_on_rpr(rPr, font_size_pt=None):
    """Fuerza Times New Roman en todos los atributos w:rFonts de un w:rPr."""
    if rPr is None:
        return
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), "Times New Roman")
    for theme_attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if qn(theme_attr) in rFonts.attrib:
            del rFonts.attrib[qn(theme_attr)]
    if font_size_pt is not None:
        half_pts = str(int(font_size_pt * 2))
        for tag in ("w:sz", "w:szCs"):
            el = rPr.find(qn(tag))
            if el is None:
                el = OxmlElement(tag)
                rPr.append(el)
            el.set(qn("w:val"), half_pts)


def set_paragraph_text_preserve_format(p, new_text, bold=None, italic=None, font_size_pt=12):
    """Reemplaza el texto de un párrafo conservando un run limpio en Times New Roman."""
    first_bold = bold
    first_italic = italic
    if p.runs:
        if first_bold is None:
            first_bold = p.runs[0].bold
        if first_italic is None:
            first_italic = p.runs[0].italic
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    run = p.add_run(new_text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(font_size_pt)
    if first_bold is not None:
        run.bold = first_bold
    if first_italic is not None:
        run.italic = first_italic
    rPr = run._r.get_or_add_rPr()
    force_tnr_on_rpr(rPr, font_size_pt=font_size_pt)


def remove_comments_xml_elements(root_el):
    """Elimina commentRangeStart, commentRangeEnd y commentReference del árbol XML."""
    tags_to_remove = {
        qn("w:commentRangeStart"),
        qn("w:commentRangeEnd"),
        qn("w:commentReference"),
    }
    for el in list(root_el.iter()):
        if el.tag in tags_to_remove:
            parent = el.getparent()
            if parent is not None:
                parent.remove(el)


def strip_comments_from_docx_zip(docx_path):
    """Elimina word/comments*.xml del archivo .docx final si existieran."""
    tmp_path = docx_path + ".tmp.zip"
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(tmp_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename.startswith("word/comments"):
                continue
            data = zin.read(item.filename)
            if item.filename == "[Content_Types].xml":
                text = data.decode("utf-8")
                text = re.sub(r'<Override[^>]*PartName="/word/comments[^"]*"[^>]*/>', "", text)
                data = text.encode("utf-8")
            elif item.filename == "word/_rels/document.xml.rels":
                text = data.decode("utf-8")
                text = re.sub(r'<Relationship[^>]*Target="comments[^"]*"[^>]*/>', "", text)
                data = text.encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp_path, docx_path)


def normalize_styles_and_sections(doc):
    """Unifica página A4, márgenes 2.54 cm y fuente Times New Roman en estilos base."""
    for sec in doc.sections:
        sec.page_width = Cm(20.99)
        sec.page_height = Cm(29.7)
        sec.top_margin = Cm(2.54)
        sec.bottom_margin = Cm(2.54)
        sec.left_margin = Cm(2.54)
        sec.right_margin = Cm(2.54)
        sec.header_distance = Cm(1.27)
        sec.footer_distance = Cm(1.27)

    for st in doc.styles:
        if hasattr(st, "font") and st.font is not None:
            st.font.name = "Times New Roman"
            st.font.color.rgb = RGBColor(0, 0, 0)
        if st._element is not None:
            rPr = st._element.find(qn("w:rPr"))
            if rPr is not None:
                force_tnr_on_rpr(rPr)


def apply_cap1_and_prelim_fixes(doc):
    """Aplica las correcciones limpias en Resumen, Índice y Capítulo I."""
    # 1) Resumen [78] y [79]
    p78 = doc.paragraphs[78]
    t78 = p78.text
    t78 = t78.replace("YOLOv 26", "YOLO26")
    t78 = t78.replace(
        "mediante actuadores de ventilación y nebulización",
        "mediante actuadores de calefacción y ventilación en rango partido (split-range) y humidificación supervisada",
    )
    t78 = t78.replace(
        "agentes dañinos como la mosca blanca (Bemisia tabaci)",
        "patógenos y plagas foliares como el tizón tardío (Phytophthora infestans) y el tizón temprano (Alternaria solani)",
    )
    set_paragraph_text_preserve_format(p78, t78, bold=False, italic=False, font_size_pt=12)

    p79 = doc.paragraphs[79]
    t79 = p79.text.replace("Palabras clave: Palabras clave:", "Palabras clave:").replace("YOLOv 26", "YOLO26")
    set_paragraph_text_preserve_format(p79, t79, bold=False, italic=False, font_size_pt=12)

    # 2) Correcciones puntuales en Capítulo I (antes de borrar párrafos para mantener índices exactos)
    # [213] -> 2. DESCRIPCIÓN Y FORMULACIÓN DEL PROBLEMA
    set_paragraph_text_preserve_format(doc.paragraphs[213], "2. DESCRIPCIÓN Y FORMULACIÓN DEL PROBLEMA", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[214], "2.1 Síntomas, causas y efectos respaldados", bold=True, font_size_pt=12)

    # [215] INC-08: oración duplicada
    t215 = doc.paragraphs[215].text
    t215 = t215.replace(
        "la falta de telemetría ambiental continua, y la eficiencia en la regulación protegida tradicional: la falta de telemetría ambiental continua, la ineficiencia en la regulación",
        "la falta de telemetría ambiental continua, la ineficiencia en la regulación",
    )
    t215 = t215.replace("IoT(Chanchi", "IoT (Chanchi").replace("cerrado(Mejía", "cerrado (Mejía").replace("fitosanitaria(Pineda", "fitosanitaria (Pineda")
    set_paragraph_text_preserve_format(doc.paragraphs[215], t215, bold=False, font_size_pt=12)

    # [216] INC-18: alinear plagas/patógenos
    t216 = doc.paragraphs[216].text.replace(
        "el tizón tardío (Phytophthora infestans) o la mosca blanca (Bemisia tabaci)",
        "el tizón tardío (Phytophthora infestans), el tizón temprano (Alternaria solani) o plagas foliares asociadas",
    )
    set_paragraph_text_preserve_format(doc.paragraphs[216], t216, bold=False, font_size_pt=12)

    # [217] -> 2.2 Problema principal y pregunta general
    set_paragraph_text_preserve_format(doc.paragraphs[217], "2.2 Problema principal y pregunta general", bold=True, font_size_pt=12)

    # [218] INC-18 + erratas tipográficas
    t218 = doc.paragraphs[218].text
    t218 = t218.replace(
        "tales como la mosca blanca o tizón tardío en el cultivo de papa(Solanum tuberosum)",
        "tales como el tizón tardío (Phytophthora infestans), el tizón temprano (Alternaria solani) y plagas foliares en el cultivo de papa (Solanum tuberosum)",
    )
    t218 = t218.replace("su delimitación operativa", "Su delimitación operativa")
    t218 = t218.replace("por una lazo de control PID", "por un lazo de control PID")
    t218 = t218.replace("mediantes visión por computadora en el borde(EDGE AI)", "mediante visión por computadora en el borde (Edge AI)")
    set_paragraph_text_preserve_format(doc.paragraphs[218], t218, bold=False, font_size_pt=12)

    # [220] -> 2.2.1 Pregunta general
    set_paragraph_text_preserve_format(doc.paragraphs[220], "2.2.1 Pregunta general", bold=True, font_size_pt=12)
    # [223] -> 2.2.2 Problemas secundarios y preguntas específicas
    set_paragraph_text_preserve_format(doc.paragraphs[223], "2.2.2 Problemas secundarios y preguntas específicas", bold=True, font_size_pt=12)

    # [230], [231], [233] INC-09: numeración repetida 3.2 -> 2.3, 3.2.1 -> 2.3.1, 3.2.2 -> 2.3.2
    set_paragraph_text_preserve_format(doc.paragraphs[230], "2.3 Soluciones propuestas", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[231], "2.3.1 Solución al problema principal", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[233], "2.3.2 Solución de problemas secundarios", bold=True, font_size_pt=12)

    # [241], [242], [244] -> 3. OBJETIVOS DE INVESTIGACIÓN
    set_paragraph_text_preserve_format(doc.paragraphs[241], "3. OBJETIVOS DE INVESTIGACIÓN", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[242], "3.1 Objetivo general", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[244], "3.1.1 Objetivos específicos", bold=True, font_size_pt=12)

    # [245] alinear sensores reales
    t245 = doc.paragraphs[245].text.replace(
        "incluyendo la temperatura, la humedad relativa y la humedad del suelo.",
        "incluyendo la temperatura del aire (SHT31), la humedad relativa (SHT31), la iluminancia (BH1750), la temperatura del sustrato (DS18B20) y la humedad volumétrica del suelo sobre nodo ESP32.",
    )
    set_paragraph_text_preserve_format(doc.paragraphs[245], t245, bold=False, font_size_pt=12)

    # [247] YOLO26
    t247 = doc.paragraphs[247].text.replace("YOLOv 26", "YOLO26 (YOLO26n + SAHI)")
    set_paragraph_text_preserve_format(doc.paragraphs[247], t247, bold=False, font_size_pt=12)

    # [251], [252], [255], [256] -> 4. HIPÓTESIS
    set_paragraph_text_preserve_format(doc.paragraphs[251], "4. HIPÓTESIS", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[252], "4.1 Formulación de la hipótesis", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[255], "4.2 Marco metodológico operacional", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[256], "4.2.1 Definición de variables", bold=True, font_size_pt=12)

    # [260] Nivel 1 alinear arquitectura real
    set_paragraph_text_preserve_format(
        doc.paragraphs[260],
        "Nivel 1 (Condición Experimental / Grupo de Tratamiento): Sistema Automatizado Integrado IoT–PID–IA activo en bucle cerrado. "
        "Se caracteriza por la telemetría continua mediante nodo ESP32 (SHT31, BH1750, DS18B20 y sensor capacitivo de suelo) hacia Mosquitto, Telegraf, InfluxDB, Grafana, FastAPI, Django y SQLite WAL; "
        "la regulación automática de la temperatura mediante controlador PID discreto en rango partido (split-range) y supervisión en cascada de humedad y riego; "
        "la fusión multimodal de riesgo bioclimático con XGBoost calibrado y SHAP; y el monitoreo fitosanitario mediante inferencia con YOLO26n + SAHI.",
        bold=False,
        font_size_pt=12,
    )

    # [266] INC-12 símbolos faltantes
    t266 = doc.paragraphs[266].text.replace("Latencia de transmisión ():", "Latencia de transmisión (L_t):")
    set_paragraph_text_preserve_format(doc.paragraphs[266], t266, bold=False, font_size_pt=12)

    # [268] INC-12 símbolos faltantes
    t268 = doc.paragraphs[268].text.replace(
        "temperatura del aire ( en °C), la humedad relativa ( en %) y el contenido volumétrico de agua en el sustrato/suelo ( en %).",
        "temperatura del aire (T_a en °C), la humedad relativa (HR en %), la iluminancia (E_v en lx), la temperatura del sustrato (T_s en °C) y el contenido volumétrico de agua en el sustrato/suelo (θ_v en %).",
    )
    set_paragraph_text_preserve_format(doc.paragraphs[268], t268, bold=False, font_size_pt=12)

    # [272], [273], [274] INC-12 + INC-17 split-range PID
    set_paragraph_text_preserve_format(
        doc.paragraphs[272],
        "La estructura de control y los mecanismos de actuación se organizan en un lazo interno PID en rango partido y un lazo supervisor en cascada de la siguiente manera:",
        bold=False,
        font_size_pt=12,
    )
    set_paragraph_text_preserve_format(
        doc.paragraphs[273],
        "Lazo 1 (Temperatura del Aire — Control PID en rango partido / split-range): Variable regulada: T_a (°C). "
        "Estrategia: Algoritmo PID discreto de lazo cerrado (10 Hz) con anti-windup por clamping condicional. "
        "Mecanismo de actuación: Calefactor eléctrico modulado mediante relé de estado sólido (SSR) para u > 0 y extractor de aire modulado por PWM (25 kHz) para u < 0.",
        bold=False,
        font_size_pt=12,
    )
    set_paragraph_text_preserve_format(
        doc.paragraphs[274],
        "Lazo 2 (Supervisión en cascada de Humedad Relativa y Riego): Variables supervisadas: HR (%) y humedad volumétrica del sustrato θ_v (%). "
        "Estrategia: Control supervisor en cascada con banda muerta desde el servidor (FastAPI/worker) acoplado al riesgo bioclimático XGBoost + SHAP. "
        "Mecanismo de actuación: Humidificador y bomba de riego comandados por relés Active-LOW.",
        bold=False,
        font_size_pt=12,
    )

    # [278], [280], [282] INC-18 y INC-12
    set_paragraph_text_preserve_format(
        doc.paragraphs[278],
        "Para evitar ambigüedades, la detección visual prioriza las enfermedades foliares Tizón Tardío (Phytophthora infestans) y Tizón Temprano (Alternaria solani), "
        "manteniendo soporte extensible en la taxonomía del servicio de visión para plagas entomológicas (mosca minadora, pulgón y polilla de la papa).",
        bold=False,
        font_size_pt=12,
    )
    t280 = doc.paragraphs[280].text.replace(
        "(=<5% del área foliar afectada por planta) o presencia de ninfas/adultos de mosca blanca en el envés foliar",
        "(≤ 5 % del área foliar afectada por planta) o signos visuales de las clases fitosanitarias objetivo",
    )
    set_paragraph_text_preserve_format(doc.paragraphs[280], t280, bold=False, font_size_pt=12)

    t282 = doc.paragraphs[282].text.replace("fijado en un umbral ,", "fijado en un umbral ≤ 30 min,")
    set_paragraph_text_preserve_format(doc.paragraphs[282], t282, bold=False, font_size_pt=12)

    # [285] INC-12
    t285 = doc.paragraphs[285].text.replace("expresado estrictamente en .", "expresado estrictamente en L/m²/semana.")
    set_paragraph_text_preserve_format(doc.paragraphs[285], t285, bold=False, font_size_pt=12)

    # [287] -> 4.2.2 Operacionalización de variables
    set_paragraph_text_preserve_format(doc.paragraphs[287], "4.2.2 Operacionalización de variables", bold=True, font_size_pt=12)

    # [288] referencia a sección 4.2
    t288 = doc.paragraphs[288].text.replace(
        "La matriz unificada de operacionalizar y articular las variables del estudio",
        "La matriz unificada de operacionalización y articulación de las variables del estudio",
    )
    set_paragraph_text_preserve_format(doc.paragraphs[288], t288, bold=False, font_size_pt=12)

    # Tabla 1 (doc.tables[0])
    tbl1 = doc.tables[0]
    tbl1.rows[0].cells[3].paragraphs[0].text = "Indicadores"
    tbl1.rows[2].cells[5].paragraphs[0].text = (
        "Broker MQTT (Mosquitto) + Telegraf + InfluxDB / SQLite WAL. "
        "Sensor capacitivo calibrado por gravimetría."
    )
    tbl1.rows[3].cells[2].paragraphs[0].text = "Respuesta dinámica del lazo PID split-range y supervisión en cascada para mantener T y HR en los setpoints de la papa."
    tbl1.rows[3].cells[5].paragraphs[0].text = "Datalogger de prueba. Sensores SHT31 / BH1750 / DS18B20 de referencia."
    tbl1.rows[4].cells[2].paragraphs[0].text = "Concordancia entre las predicciones de YOLO26 (YOLO26n + SAHI) y la verdad de campo, y precocidad de la alerta."
    tbl1.rows[5].cells[5].paragraphs[0].text = "[DATO FALTANTE: caudalímetro digital no implementado en firmware; registro por volumen dosificado]."

    # [298], [299], [313] -> 5. JUSTIFICACIÓN, DELIMITACIÓN Y ALCANCE
    set_paragraph_text_preserve_format(doc.paragraphs[298], "5. JUSTIFICACIÓN, DELIMITACIÓN Y ALCANCE", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[299], "5.1 Relevancia y aportes esperados", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[305], doc.paragraphs[305].text.replace("requerirá resolver la decisión pendiente y comparar", "requerirá comparar"), bold=False, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[313], "5.1.1 Delimitación y alcance del trabajo", bold=True, font_size_pt=12)

    # [315] hardware real
    set_paragraph_text_preserve_format(
        doc.paragraphs[315],
        "El subsistema de hardware e Internet de las Cosas (IoT) constituye la capa de percepción física y actuación mecatrónica del prototipo a escala de laboratorio sobre nodo ESP32. "
        "Su función principal comprende la adquisición continua y no destructiva de las magnitudes microclimáticas (temperatura del aire con SHT31, humedad relativa con SHT31 e iluminancia con BH1750) "
        "y edáficas (temperatura del sustrato con DS18B20 y humedad volumétrica del suelo con sensor capacitivo), así como la ejecución del control PID en rango partido (calefactor SSR y extractor PWM) y relés de humidificación y riego.",
        bold=False,
        font_size_pt=12,
    )
    # [320] software real
    set_paragraph_text_preserve_format(
        doc.paragraphs[320],
        "Se desarrollará una plataforma web y de telemetría basada en servicios locales contenerizados: Mosquitto (MQTT), Telegraf, InfluxDB y Grafana para series temporales, "
        "FastAPI y SQLite en modo WAL para inferencia, supervisión en cascada y fusión multimodal XGBoost + SHAP, y Django para la interfaz web integral y gestión de alertas.",
        bold=False,
        font_size_pt=12,
    )
    # [326] límites IA
    set_paragraph_text_preserve_format(
        doc.paragraphs[326],
        "El modelo de Inteligencia Artificial (YOLO26n + SAHI) estará entrenado para identificar un número limitado de patógenos y plagas foliares definidas en el cultivo de papa "
        "(prioritariamente tizón tardío y tizón temprano, con soporte extensible en taxonomía), por lo que no reconocerá otras enfermedades o deficiencias nutricionales fuera del conjunto de datos utilizado en su entrenamiento.",
        bold=False,
        font_size_pt=12,
    )

    # [328], [329], [332] -> 6. IDEA PRELIMINAR DE SOLUCIÓN O INTERVENCIÓN SISTÉMICA
    set_paragraph_text_preserve_format(doc.paragraphs[328], "6. IDEA PRELIMINAR DE SOLUCIÓN O INTERVENCIÓN SISTÉMICA", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[329], "6.1 Concepto, beneficiarios y relación con el problema", bold=True, font_size_pt=12)
    set_paragraph_text_preserve_format(doc.paragraphs[332], "6.2 Sistema, componentes e interacciones principales", bold=True, font_size_pt=12)

    # [334] INC-11
    set_paragraph_text_preserve_format(
        doc.paragraphs[334],
        "La Figura 1 presenta la arquitectura del prototipo y sus relaciones funcionales: nodo ESP32 con sensores SHT31, BH1750, DS18B20 y capacitivo de suelo, "
        "lazo PID en rango partido (calefactor SSR y extractor PWM), supervisión en cascada sobre Mosquitto, Telegraf, InfluxDB, Grafana, FastAPI, Django y SQLite WAL, "
        "inferencia visual con YOLO26n + SAHI y fusión de riesgo bioclimático con XGBoost + SHAP.",
        bold=False,
        font_size_pt=12,
    )


def remove_antecedentes_and_old_cap2(doc):
    """Elimina 2. ANTECEDENTES [156..211] y todo desde CAPÍTULO II [343] hasta sectPr."""
    body = doc.element.body

    # Primero eliminar desde [343] hasta sectPr
    start_cap2_el = doc.paragraphs[343]._p
    children = list(body)
    idx_cap2 = children.index(start_cap2_el)
    for el in children[idx_cap2:]:
        if el.tag != qn("w:sectPr"):
            body.remove(el)

    # Luego eliminar [156..212) (2. ANTECEDENTES y su párrafo vacío previo si corresponde)
    els_to_remove = [doc.paragraphs[i]._p for i in range(156, 213)]
    for el in els_to_remove:
        if el.getparent() is body:
            body.remove(el)


def normalize_prelim_and_cap1_formatting(doc):
    """Unifica Times New Roman, 12 pt (10 pt en tablas/notas) y doble espacio APA 7."""
    # Párrafos
    for idx, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        is_cover = idx <= 30
        is_note = txt.startswith("Nota.")
        is_table_or_fig_title = (
            txt == "Tabla 1"
            or txt == "Figura 1"
            or txt.startswith("Matriz de operacionalización")
            or txt.startswith("Arquitectura preliminar")
        )
        target_sz = 10 if is_note else 12

        if not is_cover:
            pf = p.paragraph_format
            pf.line_spacing = 2.0 if not is_note else 1.5
            if p.style.name.startswith("Heading") or is_table_or_fig_title:
                pf.keep_with_next = True

        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.color.rgb = RGBColor(0, 0, 0)
            if not is_cover:
                r.font.size = Pt(target_sz)
            rPr = r._r.get_or_add_rPr()
            force_tnr_on_rpr(rPr, font_size_pt=(None if is_cover else target_sz))

    # Tabla 1 (10 pt, bordes APA)
    for tbl in doc.tables:
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        for r_idx, row in enumerate(tbl.rows):
            set_row_cant_split(row, is_header=(r_idx == 0))
            for cell in row.cells:
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                for cp in cell.paragraphs:
                    cp.paragraph_format.line_spacing = 1.15
                    for r in cp.runs:
                        r.font.name = "Times New Roman"
                        r.font.size = Pt(10)
                        r.font.color.rgb = RGBColor(0, 0, 0)
                        if r_idx == 0:
                            r.bold = True
                        rPr = r._r.get_or_add_rPr()
                        force_tnr_on_rpr(rPr, font_size_pt=10)


def clean_math_line(text: str) -> str:
    """Normaliza \\% y -- dentro de expresiones matemáticas $...$."""
    def _sub(m):
        inner = m.group(1).replace(r"\%", "%").replace("--", "–")
        return f"${inner}$"
    return re.sub(r"\$([^$]+)\$", _sub, text)


def renumber_cap2_tables_and_figures(text: str) -> str:
    """Renumera Tabla 1..6 -> Tabla 2..7 y Figura 1..4 -> Figura 2..5 en Cap. II."""
    text = clean_math_line(text)
    # Tablas (de mayor a menor para evitar colisiones)
    for old, new in [(6, 7), (5, 6), (4, 5), (3, 4), (2, 3), (1, 2)]:
        text = re.sub(rf"\bTabla\s+{old}\b", f"Tabla {new}", text)
    # Tablas 1 y 2 -> Tablas 2 y 3
    text = text.replace("Tablas 1 y 2", "Tablas 2 y 3")
    text = text.replace("Tablas 4 y 5", "Tablas 5 y 6")
    # Figuras (de mayor a menor)
    for old, new in [(4, 5), (3, 4), (2, 3), (1, 2)]:
        text = re.sub(rf"\bFigura\s+{old}\b", f"Figura {new}", text)
    return text


def append_cap2_and_references(doc):
    """Compila capitulo_02_marco_teorico_PROPUESTA.md al final del Document unificado."""
    doc.add_page_break()

    with open(CAP2_MD_PATH, "r", encoding="utf-8") as f:
        raw_lines = [line.rstrip("\n") for line in f]

    lines = [renumber_cap2_tables_and_figures(l) for l in raw_lines]

    in_references = False
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i].strip()

        if not line or line == "---":
            i += 1
            continue

        # Título de Capítulo (# CAPÍTULO II...)
        if line.startswith("# "):
            p = doc.add_paragraph()
            set_paragraph_format(
                p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=2.0,
                space_before=0, space_after=6, keep_with_next=True,
            )
            add_formatted_runs(p, line[2:].strip(), font_size=12, base_bold=True)
            i += 1
            continue

        # Nivel 1 / 2 (## 2.1 ..., ## Síntesis..., ## Referencias)
        if line.startswith("## "):
            title_txt = line[3:].strip()
            if title_txt.lower().startswith("referencias"):
                doc.add_page_break()
                in_references = True
                p = doc.add_paragraph()
                set_paragraph_format(
                    p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=2.0,
                    space_before=0, space_after=6, keep_with_next=True,
                )
                add_formatted_runs(p, "REFERENCIAS", font_size=12, base_bold=True)
            else:
                p = doc.add_paragraph()
                set_paragraph_format(
                    p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                    space_before=6, space_after=0, keep_with_next=True,
                )
                add_formatted_runs(p, title_txt, font_size=12, base_bold=True)
            i += 1
            continue

        # Nivel 3 (### 2.1.1 ...)
        if line.startswith("### "):
            p = doc.add_paragraph()
            set_paragraph_format(
                p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                space_before=6, space_after=0, keep_with_next=True,
            )
            add_formatted_runs(p, line[4:].strip(), font_size=12, base_bold=True)
            i += 1
            continue

        # Nivel 4 (#### ...)
        if line.startswith("#### "):
            p = doc.add_paragraph()
            set_paragraph_format(
                p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                space_before=4, space_after=0, keep_with_next=True,
            )
            add_formatted_runs(p, line[5:].strip(), font_size=12, base_bold=True, base_italic=True)
            i += 1
            continue

        # Ecuaciones en bloque $$ ... $$
        if line.startswith("$$") and line.endswith("$$"):
            eq_raw = line[2:-2].strip()
            m_tag = re.search(r"\\tag\{([^}]+)\}$", eq_raw)
            tag_str = ""
            if m_tag:
                tag_str = f"({m_tag.group(1)})"
                eq_raw = eq_raw[:m_tag.start()].strip()
            eq_uni = latex_to_unicode(eq_raw)

            p = doc.add_paragraph()
            set_paragraph_format(
                p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.5,
                space_before=4, space_after=4,
            )
            run_eq = p.add_run(eq_uni + (f"        {tag_str}" if tag_str else ""))
            run_eq.font.name = "Times New Roman"
            run_eq.font.size = Pt(12)
            run_eq.italic = False
            i += 1
            continue

        # Tablas Markdown
        if line.startswith("|"):
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i].strip())
                i += 1
            rows_data = []
            for tl in tbl_lines:
                cells = [c.strip() for c in tl.strip("|").split("|")]
                if all(re.fullmatch(r":?-+:?", c) for c in cells):
                    continue
                rows_data.append(cells)

            if rows_data:
                ncols = len(rows_data[0])
                table = doc.add_table(rows=len(rows_data), cols=ncols)
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                table.autofit = True
                set_apa_table_borders(table)

                for r_idx, r_cells in enumerate(rows_data):
                    row = table.rows[r_idx]
                    set_row_cant_split(row, is_header=(r_idx == 0))
                    if r_idx == 0:
                        set_row_bottom_border(row, sz="6")
                    for c_idx, c_text in enumerate(r_cells):
                        cell = row.cells[c_idx]
                        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                        cp = cell.paragraphs[0]
                        set_paragraph_format(
                            cp,
                            align=WD_ALIGN_PARAGRAPH.LEFT,
                            line_spacing=1.15,
                            space_before=2,
                            space_after=2,
                        )
                        add_formatted_runs(cp, c_text, font_size=10, base_bold=(r_idx == 0))
            continue

        # Imágenes Markdown ![alt](path)
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", line)
        if m_img:
            img_path = m_img.group(2).strip()
            p = doc.add_paragraph()
            set_paragraph_format(
                p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.0,
                space_before=4, space_after=4, keep_with_next=True,
            )
            run = p.add_run()
            run.add_picture(img_path, width=Cm(14.0))
            i += 1
            continue

        # Etiquetas Tabla N / Figura N (APA 7)
        if re.match(r"^\*\*(Tabla|Figura)\s+\d+\*\*$", line):
            p = doc.add_paragraph()
            set_paragraph_format(
                p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                space_before=6, space_after=0, keep_with_next=True,
            )
            add_formatted_runs(p, line, font_size=12, base_bold=True)
            i += 1
            if i < n and lines[i].strip().startswith("*") and lines[i].strip().endswith("*"):
                p2 = doc.add_paragraph()
                set_paragraph_format(
                    p2, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                    space_before=0, space_after=2, keep_with_next=True,
                )
                add_formatted_runs(p2, lines[i].strip(), font_size=12)
                i += 1
            continue

        # Notas de tabla o figura (*Nota.* ...)
        if line.startswith("*Nota.*"):
            p = doc.add_paragraph()
            set_paragraph_format(
                p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5,
                space_before=2, space_after=6,
            )
            add_formatted_runs(p, line, font_size=10)
            i += 1
            continue

        # Listas numeradas (1. ...)
        m_num = re.match(r"^(\d+\.)\s+(.*)$", line)
        if m_num:
            p = doc.add_paragraph()
            set_paragraph_format(
                p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=2.0,
                left_cm=0.63, hanging_cm=0.64,
                space_before=0, space_after=0,
            )
            add_formatted_runs(p, f"{m_num.group(1)} {m_num.group(2)}", font_size=12)
            i += 1
            continue

        # Referencias (sangría francesa 1.27 cm)
        if in_references:
            p = doc.add_paragraph()
            set_paragraph_format(
                p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                left_cm=0.0, hanging_cm=1.27,
                space_before=0, space_after=0,
            )
            add_formatted_runs(p, line, font_size=12)
            i += 1
            continue

        # Párrafo narrativo estándar
        p = doc.add_paragraph()
        set_paragraph_format(
            p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=2.0,
            first_line_cm=1.27, space_before=0, space_after=0,
        )
        add_formatted_runs(p, line, font_size=12)
        i += 1


def assemble():
    doc = Document(BORRADOR_PATH)
    normalize_styles_and_sections(doc)
    remove_comments_xml_elements(doc.element.body)
    apply_cap1_and_prelim_fixes(doc)
    remove_antecedentes_and_old_cap2(doc)
    normalize_prelim_and_cap1_formatting(doc)
    append_cap2_and_references(doc)

    doc.save(OUTPUT_PATH)
    strip_comments_from_docx_zip(OUTPUT_PATH)
    print("Documento unificado generado:", OUTPUT_PATH)


if __name__ == "__main__":
    assemble()
