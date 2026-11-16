#!/usr/bin/env python3
"""Genera mapa de pines, diagrama de bloques y plantillas BOM/potencia desde config_invernadero.h.
No inventa marcas, potencias ni precios: esos campos quedan vacios (DATO FALTANTE)."""
import csv
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

BASE = Path(__file__).resolve().parent.parent
HDR = BASE / "firmware/esp32_control/include/config_invernadero.h"
OUT = Path(__file__).resolve().parent

pines = []
for m in re.finditer(r"#define\s+(PIN_\w+)\s+(\d+)\s*(?://\s*(.*))?", HDR.read_text(encoding="utf-8")):
    pines.append((m.group(1), int(m.group(2)), (m.group(3) or "").strip()))

with open(OUT / "mapa_pines.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["define", "gpio", "comentario_firmware"])
    w.writerows(pines)

md = ["# Mapa de pines (generado desde `config_invernadero.h`)\n", "| Define | GPIO | Comentario del firmware |", "|---|---|---|"]
md += [f"| `{d}` | {g} | {c} |" for d, g, c in pines]
(OUT / "mapa_pines.md").write_text("\n".join(md) + "\n", encoding="utf-8")

# BOM y potencia: solo filas derivadas del firmware; campos reales vacios.
filas = [
    ("Controlador", "ESP32 DevKit V1 30 pines", "-", ""),
    ("Sensor", "SHT31 (I2C, temp/HR aire)", "21/22", ""),
    ("Sensor", "BH1750 (I2C, luz)", "21/22", ""),
    ("Sensor", "DS18B20 (OneWire, temp suelo)", "4", ""),
    ("Sensor", "Capacitivo suelo v1.2 (ADC)", "34", ""),
    ("Sensor", "Flotador nivel de agua", "35", ""),
    ("Actuador", "Calefactor + SSR", "23", ""),
    ("Actuador", "Extractor 12 V + MOSFET PWM 25 kHz", "19", ""),
    ("Actuador", "Humidificador + rele (active-LOW)", "18", ""),
    ("Actuador", "Bomba de agua + rele (active-LOW)", "26", ""),
    ("Potencia", "Fuente 12 V", "-", ""),
    ("Potencia", "Buck 12 V a 5 V", "-", ""),
    ("Potencia", "Fusibles / diodos flyback / borneras", "-", ""),
    ("Proteccion", "Caja IP65 + diferencial (si hay 220 V)", "-", ""),
]
cols = ["categoria", "componente_segun_firmware", "gpio", "marca", "modelo", "potencia_W", "tension_V",
        "corriente_A", "cantidad", "precio_unit_Bs", "precio_unit_USD", "proveedor", "foto", "estado"]
with open(OUT / "bom_hardware.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(cols)
    for cat, comp, gpio, _ in filas:
        w.writerow([cat, comp, gpio] + ["[DATO FALTANTE]"] * 2 + [""] * 8 + ["pendiente"])

# Diagrama de bloques
fig, ax = plt.subplots(figsize=(11, 6.5))
ax.set_xlim(0, 11); ax.set_ylim(0, 6.5); ax.axis("off")

def box(x, y, w, h, t, c):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc=c, ec="black"))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=8)

box(4.1, 2.7, 2.8, 1.2, "ESP32 DevKit V1\nPID 10 Hz | telemetria 1 Hz\nWDT 10 s", "#cfe8ff")
sens = ["SHT31 + BH1750\nI2C GPIO21/22", "DS18B20\nGPIO4", "Capacitivo suelo\nADC GPIO34", "Flotador\nGPIO35"]
for i, t in enumerate(sens):
    box(0.2, 5.2 - i * 1.4, 2.4, 0.9, t, "#d7f5d0")
    ax.annotate("", xy=(4.1, 3.3), xytext=(2.6, 5.65 - i * 1.4), arrowprops=dict(arrowstyle="->"))
act = ["SSR calefactor\nGPIO23", "MOSFET extractor\nPWM 25 kHz GPIO19", "Rele humidificador\nGPIO18", "Rele bomba\nGPIO26"]
for i, t in enumerate(act):
    box(8.4, 5.2 - i * 1.4, 2.4, 0.9, t, "#ffe0b8")
    ax.annotate("", xy=(8.4, 5.65 - i * 1.4), xytext=(6.9, 3.3), arrowprops=dict(arrowstyle="->"))
box(4.1, 0.3, 2.8, 1.0, "Wi-Fi 2.4 GHz -> Mosquitto\nMQTT 1883 -> FastAPI / Influx / Grafana", "#eee")
ax.annotate("", xy=(5.5, 1.3), xytext=(5.5, 2.7), arrowprops=dict(arrowstyle="<->"))
ax.set_title("Arquitectura fisica (derivada de config_invernadero.h)")
fig.savefig(OUT / "diagrama_bloques.png", dpi=200, bbox_inches="tight")
print("OK", len(pines), "pines")
