#!/usr/bin/env python3
"""
Validador de extensión y calidad estructural para el Capítulo II (Marco Teórico)
de tesis en Ingeniería de Sistemas (rango objetivo: 26 a 32 hojas APA 7.ª ed.).

Uso:
    python3 validar_marco_teorico.py <archivo.md | directorio>
"""

import re
import sys
from datetime import date
from pathlib import Path

CURRENT_YEAR = date.today().year
RECENT_YEAR = CURRENT_YEAR - 5

WORDS_PER_PAGE_APA7 = 265.0
TABLE_PAGE_EQUIV = 0.65
FIGURE_PAGE_EQUIV = 0.55
HEADING_PAGE_EQUIV = 0.08

MIN_PAGES = 26.0
MAX_PAGES = 32.0

REQUIRED_SECTIONS = [
    ("2.1 Antecedentes / Estado del Arte", r"(2\.1|antecedentes|estado del arte)"),
    ("2.2 Bases Teóricas", r"(2\.2|bases te[oó]ricas)"),
    ("2.3 Operacionalización de Variables", r"(2\.3|operacionalizaci[oó]n)"),
    ("2.4 Marco Conceptual / Términos", r"(2\.4|marco conceptual|definici[oó]n de t[eé]rminos)"),
    ("2.5 Síntesis / Posicionamiento Teórico", r"(2\.5|s[ií]ntesis|posicionamiento te[oó]rico|modelo te[oó]rico)"),
]


def load_markdown_files(target: Path):
    if target.is_file():
        return [target]
    if target.is_dir():
        files = sorted(
            f for f in target.rglob("*.md")
            if f.name.lower() not in {"readme.md", "indice-vertebrado.md", "agents.md", "skill.md"}
        )
        return files
    return []


def analyze_text(text: str):
    tables = len(re.findall(r"(?m)^\|[\s:\-\|]+\|\s*$", text))
    figures = len(re.findall(r"!\[[^\]]*\]\([^\)]+\)|^\*\*figura\s+\d+", text, flags=re.MULTILINE | re.IGNORECASE))
    headings = len(re.findall(r"(?m)^#{1,6}\s+.+$", text))
    apa_citations = re.findall(r"\b(?:19|20)\d{2}[a-z]?\b", text)
    pending_sources = re.findall(r"\[FUENTE PENDIENTE[^\]]*\]|\[VERIFICAR[^\]]*\]", text, flags=re.IGNORECASE)
    code_blocks = len(re.findall(r"```[a-zA-Z0-9_+-]*\n", text))

    clean = re.sub(r"```[\s\S]*?```", " ", text)
    clean = re.sub(r"!\[[^\]]*\]\([^\)]+\)", " ", clean)
    clean = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", clean)
    clean = re.sub(r"[#*>`|_~]", " ", clean)
    words = re.findall(r"\b[0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ'-]+\b", clean)

    word_count = len(words)
    est_pages = (
        (word_count / WORDS_PER_PAGE_APA7)
        + (tables * TABLE_PAGE_EQUIV)
        + (figures * FIGURE_PAGE_EQUIV)
        + (headings * HEADING_PAGE_EQUIV)
    )

    years = [int(y[:4]) for y in apa_citations if 1950 <= int(y[:4]) <= CURRENT_YEAR]
    recent_years = [y for y in years if y >= RECENT_YEAR]
    recent_ratio = (len(recent_years) / len(years) * 100.0) if years else 0.0

    return {
        "words": word_count,
        "tables": tables,
        "figures": figures,
        "headings": headings,
        "est_pages": est_pages,
        "pending_sources": len(pending_sources),
        "code_blocks": code_blocks,
        "year_mentions": len(years),
        "recent_ratio": recent_ratio,
    }


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 validar_marco_teorico.py <archivo.md | carpeta>")
        sys.exit(1)

    target = Path(sys.argv[1])
    files = load_markdown_files(target)
    if not files:
        print(f"[ERROR] No se encontraron archivos .md válidos en: {target}")
        sys.exit(1)

    combined_text = ""
    print("=" * 72)
    print("AUDITORÍA AUTOMÁTICA — CAPÍTULO II: MARCO TEÓRICO (META: 26–32 HOJAS)")
    print("=" * 72)

    for f in files:
        content = f.read_text(encoding="utf-8", errors="ignore")
        combined_text += "\n\n" + content
        stats = analyze_text(content)
        print(
            f"- {f.name:<32} | {stats['words']:>6} pal. | "
            f"{stats['tables']} tab. | {stats['figures']} fig. | "
            f"~{stats['est_pages']:>4.1f} hojas"
        )

    total = analyze_text(combined_text)
    print("-" * 72)
    print(f"TOTAL PALABRAS      : {total['words']}")
    print(f"TOTAL TABLAS        : {total['tables']}")
    print(f"TOTAL FIGURAS       : {total['figures']}")
    print(f"HOJAS ESTIMADAS APA7: {total['est_pages']:.1f} hojas (rango objetivo: {MIN_PAGES:.0f}–{MAX_PAGES:.0f})")

    if total["est_pages"] < MIN_PAGES:
        print(f"ESTADO EXTENSIÓN    : [BAJO EL MÍNIMO] Faltan aprox. {MIN_PAGES - total['est_pages']:.1f} hojas.")
    elif total["est_pages"] > MAX_PAGES:
        print(f"ESTADO EXTENSIÓN    : [SOBRE EL MÁXIMO] Sobran aprox. {total['est_pages'] - MAX_PAGES:.1f} hojas.")
    else:
        print("ESTADO EXTENSIÓN    : [OK] Dentro del rango obligatorio de 26 a 32 hojas.")

    print("-" * 72)
    print("ENCABEZADOS DEL ESQUEMA PROPUESTO:")
    for label, pattern in REQUIRED_SECTIONS:
        found = bool(re.search(r"^#{1,6}[^\S\n]+.*?" + pattern, combined_text, flags=re.IGNORECASE | re.MULTILINE))
        status = "OK" if found else "FALTA"
        print(f"  [{status:<5}] {label}")

    print("-" * 72)
    print(f"MENCIONES DE AÑO (≥{RECENT_YEAR})     : {total['recent_ratio']:.1f}% ({total['year_mentions']} menciones de año)")
    print("Verificar el porcentaje de fuentes recientes e indizadas en la matriz bibliográfica.")
    print(f"FUENTES PENDIENTES        : {total['pending_sources']}")
    if total["code_blocks"] > 2:
        print(f"[ALERTA] Se detectaron {total['code_blocks']} bloques de código. Verificar que no haya contenido tipo manual de usuario.")
    else:
        print(f"BLOQUES DE CÓDIGO         : {total['code_blocks']} (OK)")
    print("=" * 72)


if __name__ == "__main__":
    main()
