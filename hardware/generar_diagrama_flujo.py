#!/usr/bin/env python3
"""Genera diagrama de flujo técnico limpio (sin cruces ni desbordes) en hardware/diagrama_flujo_funcionamiento.png."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent / "diagrama_flujo_funcionamiento.png"

fig, ax = plt.subplots(figsize=(16.5, 12.0), dpi=220)
ax.set_xlim(0, 16.5)
ax.set_ylim(0, 12.0)
ax.axis("off")


def caja(x, y, w, h, texto, fc="#eef5ff", ec="#1f3a5f", fw="normal", fs=8.3):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.05,rounding_size=0.12",
        fc=fc,
        ec=ec,
        lw=1.35,
    )
    ax.add_patch(patch)
    ax.text(x + w / 2, y + h / 2, texto, ha="center", va="center", fontsize=fs, fontweight=fw, color="#111111")


def flecha(x1, y1, x2, y2, etiqueta="", tx=None, ty=None, color="#222222", fs=7.7):
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>", lw=1.5, color=color, shrinkA=2, shrinkB=2),
    )
    if etiqueta:
        mx = (x1 + x2) / 2 if tx is None else tx
        my = (y1 + y2) / 2 if ty is None else ty
        ax.text(
            mx,
            my,
            etiqueta,
            ha="center",
            va="center",
            fontsize=fs,
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#cccccc", lw=0.6, alpha=0.95),
            color=color,
        )


def linea(x1, y1, x2, y2, color="#222222"):
    ax.plot([x1, x2], [y1, y2], lw=1.5, color=color)


ax.text(
    8.25,
    11.65,
    "Diagrama de Flujo Operativo del Sistema (ESP32 Local 10 Hz + Lazo Supervisor IA en Cascada)",
    ha="center",
    va="center",
    fontsize=13,
    fontweight="bold",
    color="#0f2942",
)

# --- COLUMNA IZQUIERDA (x=0.6 a 8.2) ---
ax.text(4.4, 11.15, "NODO DE BORDE: ESP32 DevKit V1 (firmware/esp32_control/src/main.cpp)", ha="center", va="center", fontsize=9.8, fontweight="bold", color="#1b4965")

caja(
    1.1,
    9.95,
    6.6,
    0.92,
    "1. ARRANQUE SEGURO (setup())\n"
    "SSR=LOW (OFF) | Relés Active-LOW=HIGH (OFF) | Extractor PWM 25 kHz = 0\n"
    "I2C (GPIO 21/22): SHT31(0x44) + BH1750(0x23) | OneWire GPIO 4 | WDT = 10 s",
    fc="#dceeff",
    fw="bold",
)

caja(
    1.5,
    8.75,
    5.8,
    0.72,
    "2. BUCLE PRINCIPAL (loop())\n"
    "esp_task_wdt_reset() + heartbeat LED (GPIO 2 cada 500 ms)",
    fc="#eaf4ff",
)
flecha(4.4, 9.95, 4.4, 9.47)

caja(
    0.7,
    7.15,
    3.45,
    1.0,
    "3a. ¿Wi-Fi == WL_CONNECTED?\n"
    "Sí -> reconectar_mqtt() cada 5 s\n"
    "Suscribe: setpoint, ganancias, modo\n"
    "No -> Modo Local Seguro autónomo",
    fc="#fff4db",
    ec="#8a5a00",
)

caja(
    4.6,
    7.15,
    3.55,
    1.0,
    "3b. ¿Δt >= 100 ms? (10 Hz)\n"
    "leer_sensores(): SHT31 + DS18B20\n"
    "+ Capacitivo GPIO 34 + BH1750\n"
    "Hampel(±3,5 °C) + EMA + Tetens VPD",
    fc="#e1f7e7",
    ec="#1e6b3a",
)

flecha(3.2, 8.75, 2.45, 8.15, "Red", tx=2.45, ty=8.48)
flecha(5.6, 8.75, 6.35, 8.15, "Tick 100 ms", tx=6.35, ty=8.48)

caja(
    4.5,
    5.4,
    3.7,
    1.18,
    "4. PID DISCRETO (dt = 0,1 s)\n"
    "error = SP - T_aire (banda ±0,25 °C)\n"
    "D sobre PV + Clamping Anti-Windup\n"
    "cv_salida = constrain(P+I+D, -100, +100)",
    fc="#d7f3dc",
    ec="#1e6b3a",
    fw="bold",
)
flecha(6.35, 7.15, 6.35, 6.58)

caja(
    0.7,
    3.6,
    2.35,
    1.15,
    "cv > 0 % (Calentar)\n"
    "Ventana SSR = 2,0 s\n"
    "GPIO 23 HIGH/LOW\n"
    "Calefactor PTC 220 V\n"
    "(Extractor = 0 %)",
    fc="#ffe1d6",
    ec="#a63612",
)
caja(
    3.25,
    3.6,
    2.15,
    1.15,
    "|error| < 0,25 °C\n"
    "(Banda muerta)\n"
    "SSR = LOW (0 %)\n"
    "Extractor = 0 %\n"
    "Sin desgaste",
    fc="#f2f4f7",
    ec="#555555",
)
caja(
    5.6,
    3.6,
    2.6,
    1.15,
    "cv < 0 % (Enfriar)\n"
    "PWM 25 kHz (8 bits)\n"
    "GPIO 19 -> XY-MOS\n"
    "Extractores 12 V DC\n"
    "(SSR = LOW)",
    fc="#dff0ff",
    ec="#175287",
)

flecha(4.75, 5.4, 1.9, 4.75, "cv > 0", tx=2.9, ty=5.12)
flecha(5.9, 5.4, 4.35, 4.75, "cv = 0", tx=5.0, ty=5.12)
flecha(7.1, 5.4, 6.9, 4.75, "cv < 0", tx=7.4, ty=5.12)

caja(
    0.7,
    1.85,
    7.5,
    1.15,
    "5. TELEMETRÍA MQTT CADA 1000 ms (1 Hz)\n"
    "Publica JSON en:  invernadero/telemetria/microclima  y  invernadero/telemetria/pid\n"
    "Nota: GPIO 35 (flotador), GPIO 18 (humidif.) y GPIO 26 (bomba) se inicializan apagados en setup();\n"
    "su activación automática según nivel/humedad requiere añadir la regla en loop() al instalar bomba.",
    fc="#fff9db",
    ec="#8a6d00",
    fs=8.0,
)
flecha(4.35, 3.6, 4.35, 3.0)

caja(
    0.7,
    0.35,
    7.5,
    0.9,
    "6. RECEPCIÓN ASÍNCRONA DESDE SERVIDOR (callback_mqtt)\n"
    "Actualiza al instante SP (invernadero/control/setpoint), Kp/Ki/Kd o modo (AUTO/MANUAL/SAFE)",
    fc="#e8eaf6",
    ec="#3949ab",
)

# Realimentación ortogonal limpia de Box 6 -> Box 4 por margen izquierdo x=0.25
linea(0.7, 0.8, 0.28, 0.8, color="#3949ab")
linea(0.28, 0.8, 0.28, 5.99, color="#3949ab")
flecha(0.28, 5.99, 4.5, 5.99, "Nuevo SP", tx=2.3, ty=6.18, color="#3949ab")

# --- COLUMNA DERECHA (x=10.2 a 15.9) ---
ax.text(13.05, 11.15, "SERVIDOR LOCAL (Docker / FastAPI / Worker / Visión)", ha="center", va="center", fontsize=9.8, fontweight="bold", color="#3a1c5c")

caja(
    10.2,
    9.25,
    5.7,
    1.62,
    "7. BROKER MOSQUITTO + INGESTA HISTÓRICA\n"
    "• Mosquitto (1883, auth passwd local PBKDF2)\n"
    "• Telegraf -> InfluxDB v2 -> Grafana (series 1 Hz)\n"
    "• SQLite WAL (busy_timeout=5000) para auditoría\n"
    "• Cámara USB / Django sube foto a FastAPI",
    fc="#f3ecff",
    ec="#5b2c91",
)

caja(
    10.2,
    6.8,
    5.7,
    1.62,
    "8. SERVICIO DE VISIÓN IA (vision_service.py)\n"
    "• Modelo YOLO26n (PyTorch o ONNX opt-in)\n"
    "• + SAHI (320×320) para trampas/insectos\n"
    "• Publica detección en: invernadero/vision/detecciones\n"
    "  (severidad % y conteo de vectores)",
    fc="#fce8f3",
    ec="#8e245c",
)
flecha(13.05, 9.25, 13.05, 8.42, "Foto hoja / trampa", tx=13.05, ty=8.83, color="#5b2c91")

caja(
    10.2,
    3.95,
    5.7,
    2.05,
    "9. LAZO SUPERVISOR MULTIMODAL (worker.py c/15 s)\n"
    "Buffer thread-safe 48 muestras + última detección\n"
    "Score = 0,45·P_clima + 0,35·S_visión + 0,20·Tendencia\n"
    "BAJO (<0,30): 18,0 °C / 75 % | MEDIO (<0,55): 18,5 °C / 70 %\n"
    "ALTO (<0,75): 19,5 °C / 65 % | CRÍTICO (>=0,75): 20,0 °C / 60 %",
    fc="#ede7f6",
    ec="#4527a0",
    fw="bold",
)
flecha(13.05, 6.8, 13.05, 6.0, "Score visión", tx=13.05, ty=6.4, color="#8e245c")

caja(
    10.2,
    1.25,
    5.7,
    1.85,
    "10. DECISIÓN EN CASCADA Y ALERTAS\n"
    "Si Nivel cambia a ALTO o CRÍTICO:\n"
    "• Registra auditoría en SQLite WAL\n"
    "• Envía alerta + foto vía Bot de Telegram\n"
    "• Publica setpoints vía MQTT (dual-publish legacy)",
    fc="#ffebee",
    ec="#b71c1c",
)
flecha(13.05, 3.95, 13.05, 3.1, "Si ALTO/CRÍTICO", tx=13.05, ty=3.52, color="#b71c1c")

# Pasillo central limpio (x = 8.95) entre columnas: cero cruces con cajas
linea(8.2, 2.42, 8.95, 2.42, color="#0d6e6e")
linea(8.95, 2.42, 8.95, 10.05, color="#0d6e6e")
flecha(8.95, 10.05, 10.2, 10.05, "MQTT 1 Hz", tx=8.95, ty=6.2, color="#0d6e6e")

# Retorno de comandos MQTT de Box 10 -> Box 6 por abajo limpio
linea(10.2, 1.85, 9.45, 1.85, color="#b71c1c")
linea(9.45, 1.85, 9.45, 0.8, color="#b71c1c")
flecha(9.45, 0.8, 8.2, 0.8, "Dual-publish\nsetpoint", tx=9.45, ty=1.35, color="#b71c1c")

fig.savefig(OUT, dpi=220, bbox_inches="tight")
print(f"Diagrama generado en {OUT}")
