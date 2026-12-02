#!/usr/bin/env python3
"""
Compila capitulo_02_marco_teorico_PROPUESTA.md a DOCX con formato exacto USB / APA 7.
Salida: /home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/capitulo_02_marco_teorico_PROPUESTA.docx
"""

import os
import re
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

MD_PATH = "/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/capitulo_02_marco_teorico_PROPUESTA.md"
DOCX_PATH = "/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/capitulo_02_marco_teorico_PROPUESTA.docx"


def latex_to_unicode(expr: str) -> str:
    """Convierte expresiones LaTeX simples a Unicode legible en Times New Roman."""
    s = expr.strip()
    # \text{...} -> contenido
    s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\big\(([^)]*)\\big\)", r"(\1)", s)
    s = s.replace(r"\big(", "(").replace(r"\big)", ")")
    s = s.replace(r"\left(", "(").replace(r"\right)", ")")
    s = s.replace(r"\left[", "[").replace(r"\right]", "]")
    s = s.replace(r"\,", " ").replace(r"\;", " ").replace(r"\qquad", "    ")
    s = s.replace(r"^\circ\text{C}", "°C").replace(r"^\circ C", "°C").replace(r"^\circ", "°")

    replacements = {
        r"\ge": "≥", r"\le": "≤", r"\approx": "≈", r"\to": "→",
        r"\in": "∈", r"\times": "×", r"\cdot": "·", r"\pm": "±",
        r"\infty": "∞", r"\int": "∫", r"\sum": "∑",
        r"\alpha": "α", r"\beta": "β", r"\gamma": "γ", r"\Delta": "Δ",
        r"\theta": "θ", r"\tau": "τ", r"\lambda": "λ", r"\mu": "μ",
        r"\xi": "ξ", r"\varepsilon": "ε", r"\Phi": "Φ", r"\boldsymbol{\phi}": "φ",
        r"\phi": "φ", r"\exp": "exp", r"\ln": "ln", r"\min": "min",
        r"\mid": "|", r"\ldots": "…",
    }
    for k, v in replacements.items():
        s = s.replace(k, v)

    # \frac{a}{b} -> (a) / (b)
    while r"\frac{" in s:
        m = re.search(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", s)
        if not m:
            break
        num, den = m.group(1), m.group(2)
        s = s[:m.start()] + f"({num})/({den})" + s[m.end():]

    # Subíndices y superíndices simples
    s = re.sub(r"_\{([^}]*)\}", r"_\1", s)
    s = re.sub(r"\^\{([^}]*)\}", r"^\1", s)
    s = s.replace("^2", "²").replace("^-2", "⁻²").replace("^-1", "⁻¹")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def add_formatted_runs(p, text: str, font_size=12, base_bold=False, base_italic=False):
    """Parsea **negrita**, *cursiva*, `código` y $math$ en runs de Times New Roman."""
    # Primero reemplazar $...$ por Unicode limpio
    def _math_sub(m):
        return latex_to_unicode(m.group(1))

    text = re.sub(r"\$([^$]+)\$", _math_sub, text)

    # Tokenizar **...**, *...*, `...`
    pattern = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            run = p.add_run(text[pos:m.start()])
            run.font.name = "Times New Roman"
            run.font.size = Pt(font_size)
            run.bold = base_bold
            run.italic = base_italic
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            inner = tok[2:-2]
            run = p.add_run(inner)
            run.font.name = "Times New Roman"
            run.font.size = Pt(font_size)
            run.bold = True
            run.italic = base_italic
        elif tok.startswith("*") and tok.endswith("*"):
            inner = tok[1:-1]
            run = p.add_run(inner)
            run.font.name = "Times New Roman"
            run.font.size = Pt(font_size)
            run.bold = base_bold
            run.italic = True
        elif tok.startswith("`") and tok.endswith("`"):
            inner = tok[1:-1]
            run = p.add_run(inner)
            run.font.name = "Times New Roman"
            run.font.size = Pt(font_size)
            run.bold = base_bold
            run.italic = base_italic
        pos = m.end()

    if pos < len(text):
        run = p.add_run(text[pos:])
        run.font.name = "Times New Roman"
        run.font.size = Pt(font_size)
        run.bold = base_bold
        run.italic = base_italic


def set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=2.0,
                         first_line_cm=0.0, left_cm=0.0, hanging_cm=0.0,
                         space_before=0, space_after=0, keep_with_next=False):
    pf = p.paragraph_format
    p.alignment = align
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.keep_with_next = keep_with_next
    if hanging_cm > 0:
        pf.left_indent = Cm(left_cm + hanging_cm)
        pf.first_line_indent = Cm(-hanging_cm)
    else:
        pf.left_indent = Cm(left_cm)
        pf.first_line_indent = Cm(first_line_cm)


def set_apa_table_borders(table):
    """Aplica bordes horizontales APA 7 (superior, bajo encabezado, inferior; sin verticales)."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>
            <w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>
            <w:insideH w:val="none"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)


def set_row_bottom_border(row, sz="6"):
    for cell in row.cells:
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(f'''
            <w:tcBorders {nsdecls("w")}>
                <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="000000"/>
            </w:tcBorders>
        ''')
        tcPr.append(tcBorders)


def set_row_cant_split(row, is_header=False):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    if is_header:
        trPr.append(OxmlElement("w:tblHeader"))


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p.add_run()
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def compile_docx():
    with open(MD_PATH, "r", encoding="utf-8") as f:
        lines = [line.rstrip("\n") for line in f]

    doc = Document()

    # Configurar página A4 (20.99 cm x 29.7 cm) y márgenes 2.54 cm
    sec = doc.sections[0]
    sec.page_width = Cm(20.99)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(2.54)
    sec.right_margin = Cm(2.54)
    sec.header_distance = Cm(1.27)
    sec.footer_distance = Cm(1.27)
    add_page_number_footer(sec)

    # Estilo Normal base
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)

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
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=2.0,
                                 space_before=0, space_after=6, keep_with_next=True)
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
                set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=2.0,
                                     space_before=0, space_after=6, keep_with_next=True)
                add_formatted_runs(p, title_txt, font_size=12, base_bold=True)
            else:
                p = doc.add_paragraph()
                set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                                     space_before=6, space_after=0, keep_with_next=True)
                add_formatted_runs(p, title_txt, font_size=12, base_bold=True)
            i += 1
            continue

        # Nivel 3 (### 2.1.1 ...)
        if line.startswith("### "):
            p = doc.add_paragraph()
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                                 space_before=6, space_after=0, keep_with_next=True)
            add_formatted_runs(p, line[4:].strip(), font_size=12, base_bold=True)
            i += 1
            continue

        # Nivel 4 (#### ...)
        if line.startswith("#### "):
            p = doc.add_paragraph()
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                                 space_before=4, space_after=0, keep_with_next=True)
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
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.5,
                                 space_before=4, space_after=4)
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
            # Parsear filas (ignorar separador | :--- |)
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
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.0,
                                 space_before=4, space_after=4, keep_with_next=True)
            run = p.add_run()
            run.add_picture(img_path, width=Cm(14.0))
            i += 1
            continue

        # Etiquetas Tabla N / Figura N (APA 7)
        if re.match(r"^\*\*(Tabla|Figura)\s+\d+\*\*$", line):
            p = doc.add_paragraph()
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                                 space_before=6, space_after=0, keep_with_next=True)
            add_formatted_runs(p, line, font_size=12, base_bold=True)
            i += 1
            # Siguiente línea suele ser el título en cursiva
            if i < n and lines[i].strip().startswith("*") and lines[i].strip().endswith("*"):
                p2 = doc.add_paragraph()
                set_paragraph_format(p2, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                                     space_before=0, space_after=2, keep_with_next=True)
                add_formatted_runs(p2, lines[i].strip(), font_size=12)
                i += 1
            continue

        # Notas de tabla o figura (*Nota.* ...)
        if line.startswith("*Nota.*"):
            p = doc.add_paragraph()
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5,
                                 space_before=2, space_after=6)
            add_formatted_runs(p, line, font_size=10)
            i += 1
            continue

        # Listas numeradas (1. ...)
        m_num = re.match(r"^(\d+\.)\s+(.*)$", line)
        if m_num:
            p = doc.add_paragraph()
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=2.0,
                                 left_cm=0.63, hanging_cm=0.64,
                                 space_before=0, space_after=0)
            add_formatted_runs(p, f"{m_num.group(1)} {m_num.group(2)}", font_size=12)
            i += 1
            continue

        # Referencias (sangría francesa 1.27 cm)
        if in_references:
            p = doc.add_paragraph()
            set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=2.0,
                                 left_cm=0.0, hanging_cm=1.27,
                                 space_before=0, space_after=0)
            add_formatted_runs(p, line, font_size=12)
            i += 1
            continue

        # Párrafo narrativo estándar (sangría primera línea 1.27 cm, doble espacio)
        p = doc.add_paragraph()
        set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=2.0,
                             first_line_cm=1.27, space_before=0, space_after=0)
        add_formatted_runs(p, line, font_size=12)
        i += 1

    doc.save(DOCX_PATH)
    print("DOCX generado:", DOCX_PATH)


if __name__ == "__main__":
    compile_docx()
