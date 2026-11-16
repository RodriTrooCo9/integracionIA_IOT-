#!/usr/bin/env python3
"""
Pruebas internas de verificación Hardware-Software (sin requerir ESP32 conectado).
Valida:
1. Auditoría de pines, temporización y cobertura operativa de firmware/esp32_control.
2. Simulación matemática del lazo PID exacto de main.cpp (Hampel + EMA + Split-Range + Anti-Windup)
   acoplado al modelo térmico FOPDT identificado de La Paz.
3. Puente completo: Telemetría ESP32 -> SupervisorWorker (Fusión Multimodal) ->
   Dual-publish MQTT_COMPAT_ESP32_LEGACY=true -> FastAPI + Visión.
4. Ejecución real del simulador_esp32_mqtt.py en --dry-run --compat-esp32.
"""

from __future__ import annotations

import json
import math
import os
import re
import subprocess
import sys
import tempfile
from collections import deque
from pathlib import Path
from unittest.mock import MagicMock

import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))


def test_1_auditoria_estatica_firmware() -> dict:
    hdr = (BASE_DIR / "firmware/esp32_control/include/config_invernadero.h").read_text(encoding="utf-8")
    cpp = (BASE_DIR / "firmware/esp32_control/src/main.cpp").read_text(encoding="utf-8")

    pines = {
        m.group(1): int(m.group(2))
        for m in re.finditer(r"#define\s+(PIN_\w+)\s+(\d+)", hdr)
    }
    gpios = list(pines.values())
    sin_colisiones = len(gpios) == len(set(gpios))

    # Extraer el cuerpo a partir de loop() / funciones operativas excluyendo setup()
    antes_setup, sep_setup, resto = cpp.partition("void setup()")
    usos_operativos = {
        "PIN_I2C_SDA (Wire/SHT31/BH1750)": ("sht31.read()" in antes_setup and "luxometro.readLightLevel()" in antes_setup),
        "PIN_I2C_SCL (Wire/SHT31/BH1750)": ("sht31.read()" in antes_setup and "luxometro.readLightLevel()" in antes_setup),
        "PIN_ONEWIRE_DS18B20 (sensorSuelo)": ("sensorSuelo.requestTemperatures()" in antes_setup),
        "PIN_ADC_SUELO": ("analogRead(PIN_ADC_SUELO)" in antes_setup),
        "PIN_SSR_CALEFACTOR": ("digitalWrite(PIN_SSR_CALEFACTOR" in antes_setup),
        "PIN_PWM_EXTRACTOR (PWM_LEDC_CHANNEL)": ("ledcWrite(PWM_LEDC_CHANNEL" in antes_setup),
        "PIN_DIGITAL_FLOTADOR": ("PIN_DIGITAL_FLOTADOR" in antes_setup),
        "PIN_RELE_HUMIDIF": ("PIN_RELE_HUMIDIF" in antes_setup),
        "PIN_RELE_BOMBA": ("PIN_RELE_BOMBA" in antes_setup),
        "PIN_LED_ESTADO": ("PIN_LED_ESTADO" in resto),
    }
    activos_en_loop = [k for k, v in usos_operativos.items() if v]
    pendientes_regla_loop = [k for k, v in usos_operativos.items() if not v]

    # Verificar pins input-only de ESP32 (GPIO 34..39)
    input_only_pins = {k: v for k, v in pines.items() if v >= 34}
    pwm_freq = int(re.search(r"#define\s+PWM_LEDC_FREQ_HZ\s+(\d+)", hdr).group(1))
    pid_ms = int(re.search(r"#define\s+PERIODO_PID_MS\s+(\d+)", hdr).group(1))
    ssr_ms = int(re.search(r"#define\s+SSR_VENTANA_TIEMPO_MS\s+(\d+)", hdr).group(1))
    wdt_s = int(re.search(r"#define\s+WDT_TIMEOUT_SECONDS\s+(\d+)", hdr).group(1))

    assert sin_colisiones, f"Colisión de pines detectada: {pines}"
    assert pwm_freq == 25000
    assert pid_ms == 100
    assert ssr_ms == 2000
    assert wdt_s == 10

    return {
        "total_pines": len(pines),
        "sin_colisiones": sin_colisiones,
        "input_only_sin_pullup_interno": input_only_pins,
        "activos_en_loop": activos_en_loop,
        "solo_inicializados_en_setup_sin_regla_en_loop": pendientes_regla_loop,
        "pwm_hz": pwm_freq,
        "pid_periodo_ms": pid_ms,
        "ssr_ventana_ms": ssr_ms,
        "wdt_s": wdt_s,
    }


def _hampel_3(buf: list[float], idx: int, val: float) -> tuple[float, int]:
    buf[idx] = val
    idx = (idx + 1) % 3
    a, b, c = buf[0], buf[1], buf[2]
    mediana = (b if b > c else (c if a > c else a)) if a > b else (a if a > c else (c if b > c else b))
    if abs(val - mediana) > 3.5:
        return mediana, idx
    return val, idx


def test_2_simulacion_firmware_pid_sobre_fopdt() -> dict:
    """Replica exactamente las ecuaciones de main.cpp a dt=0.1 s sobre FOPDT La Paz."""
    dt = 0.1
    t_total = 1200.0  # 20 min simulados
    pasos = int(t_total / dt)

    # FOPDT identificado de la tesis (00_contrato_tesis.md)
    K = 0.1639
    tau = 242.96
    theta = 33.33
    delay_steps = int(round(theta / dt))
    t_amb = 8.2
    temp_real = 10.0  # arranque nocturno frío en La Paz

    # Estado idéntico a main.cpp
    temp_filtrada = temp_real
    pv_previa = temp_real
    termino_i = 0.0
    cv_salida = 0.0
    sp = 20.0
    kp, ki, kd = 6.5, 0.08, 1.2
    deadband = 0.25

    buf_hampel = [temp_real, temp_real, temp_real]
    buf_idx = 0
    hist_u = deque([0.0] * delay_steps, maxlen=delay_steps)

    inyecto_pico = False
    pico_rechazado = False
    activo_calefactor = False
    activo_extractor = False
    antiwindup_activado = False
    errores_fin = []

    for step in range(pasos):
        t_s = step * dt
        # Simular carga térmica solar (mediodía) a partir de t = 700 s + ajuste setpoint a 18.0 °C
        if abs(t_s - 700.0) < 1e-6:
            sp = 18.0
        carga_solar_c = 16.0 if t_s >= 700.0 else 0.0

        lectura = temp_real
        # Inyectar pico eléctrico espurio a los 200 s para validar filtro Hampel
        if step == 2000:
            lectura = temp_real + 12.0
            inyecto_pico = True

        sin_pico, buf_idx = _hampel_3(buf_hampel, buf_idx, lectura)
        if step == 2000 and abs(sin_pico - temp_real) < 0.5:
            pico_rechazado = True

        temp_filtrada = 0.15 * sin_pico + 0.85 * temp_filtrada

        error = sp - temp_filtrada
        if abs(error) < deadband:
            error = 0.0

        p_term = kp * error
        d_term = -kd * ((temp_filtrada - pv_previa) / dt)
        pv_previa = temp_filtrada

        sat_alto = cv_salida >= 100.0 and error > 0
        sat_bajo = cv_salida <= -100.0 and error < 0
        if not sat_alto and not sat_bajo:
            termino_i += ki * error * dt
        else:
            antiwindup_activado = True
        termino_i = max(-100.0, min(100.0, termino_i))

        cv_salida = max(-100.0, min(100.0, p_term + termino_i + d_term))
        pwm_calef = cv_salida if cv_salida > 0.0 else 0.0
        pwm_ext = abs(cv_salida) if cv_salida < 0.0 else 0.0
        if pwm_calef > 0.0:
            activo_calefactor = True
        if pwm_ext > 0.0:
            activo_extractor = True

        u_neta = pwm_calef - 0.55 * pwm_ext
        hist_u.append(u_neta)
        u_retardada = hist_u[0]
        dT_dt = (-(temp_real - (t_amb + carga_solar_c)) + K * u_retardada) / tau
        temp_real += dT_dt * dt

        if 600.0 <= t_s < 700.0:
            errores_fin.append(abs(20.0 - temp_real))

    temp_estable_20 = sum(errores_fin) / len(errores_fin)
    assert pico_rechazado, "Filtro Hampel no rechazó el pico espurio"
    assert activo_calefactor and activo_extractor, "No se probaron ambas ramas Split-Range"
    assert antiwindup_activado, "No se validó anti-windup durante la rampa inicial"
    assert temp_estable_20 < 1.2, f"Error estacionario muy alto: {temp_estable_20}"

    return {
        "hampel_pico_12C_rechazado": pico_rechazado and inyecto_pico,
        "antiwindup_activado_en_saturacion": antiwindup_activado,
        "rama_calefactor_ssr_activada": activo_calefactor,
        "rama_extractor_pwm_activada_con_carga_solar": activo_extractor,
        "error_medio_abs_600_700s_C": round(temp_estable_20, 4),
        "temp_final_tras_carga_solar_18C": round(temp_real, 2),
    }


def test_3_puente_worker_y_fastapi() -> dict:
    """Verifica el lazo externo: Telemetría ESP32 -> SupervisorWorker -> Dual-publish legacy -> FastAPI."""
    from fastapi.testclient import TestClient
    from server.app.main import app
    from server.app.worker import SupervisorWorker

    os.environ["MQTT_COMPAT_ESP32_LEGACY"] = "true"
    os.environ["WORKER_USE_XGBOOST"] = "false"

    worker = SupervisorWorker(interval_s=1.0, use_xgboost=False)
    publicaciones: list[tuple[str, dict]] = []
    worker.client = MagicMock()
    worker.client.publish.side_effect = lambda topic, payload, **kw: publicaciones.append((topic, json.loads(payload)))

    class FakeMsg:
        def __init__(self, topic: str, payload: dict):
            self.topic = topic
            self.payload = json.dumps(payload).encode("utf-8")

    # Simular telemetría alta en humedad/mojadura foliar enviada por ESP32 físico + detección visión
    for i in range(12):
        worker._on_message(
            None,
            None,
            FakeMsg(
                "invernadero/telemetria/microclima",
                {
                    "nodo_id": "esp32_invernadero_nodo01",
                    "zona": "zona_a_central",
                    "timestamp_ms": 1000 * (i + 1),
                    "temp_aire": 15.2,
                    "hum_aire": 93.0,
                    "vpd_kpa": 0.12,
                    "lwh_continuo_horas": 12.0,
                    "punto_rocio": 14.1,
                },
            ),
        )
    worker._on_message(
        None,
        None,
        FakeMsg("invernadero/vision/detecciones", {"severidad_porcentaje": 14.0, "conteo_insectos": 8}),
    )

    score, nivel, sp_t, sp_h, accion = worker.calcular_fusion_multimodal()
    worker._publicar_setpoints_mqtt(sp_t, sp_h)

    topics_pub = {t: p for t, p in publicaciones}
    assert nivel in {"ALTO", "CRÍTICO"}, f"Esperado riesgo alto, obtenido {nivel} ({score})"
    assert "invernadero/control/setpoints" in topics_pub
    assert "invernadero/control/setpoint" in topics_pub  # tópico exacto de config_invernadero.h
    assert topics_pub["invernadero/control/setpoint"]["sp_temp"] == sp_t
    assert topics_pub["invernadero/control/setpoint"]["sp_hum"] == sp_h

    # Probar API REST FastAPI (Health + Setpoints)
    with TestClient(app) as client:
        r_health = client.get("/api/v1/health")
        assert r_health.status_code == 200
        r_sp = client.post(
            "/api/v1/control/setpoints",
            json={"sp_temperatura": sp_t, "sp_humedad": sp_h, "justificacion": "Prueba interna HW-SW"},
        )
        assert r_sp.status_code == 200

    return {
        "score_fusion": round(score, 4),
        "nivel_riesgo": nivel,
        "sp_comandado_C": sp_t,
        "sp_comandado_HR": sp_h,
        "dual_publish_topic_esp32_ok": "invernadero/control/setpoint" in topics_pub,
        "api_health_status": r_health.status_code,
        "api_setpoints_status": r_sp.status_code,
    }


def test_4_simulador_mqtt_dry_run() -> dict:
    res = subprocess.run(
        [
            sys.executable,
            str(BASE_DIR / "scripts/simulador_esp32_mqtt.py"),
            "--dry-run",
            "--scale-nodos",
            "1",
            "--max-steps",
            "3",
            "--interval",
            "0.05",
            "--compat-esp32",
        ],
        cwd=str(BASE_DIR),
        capture_output=True,
        text=True,
        check=True,
    )
    assert "Iniciando Simulador ESP32 (1 nodo(s)) | compat_esp32=True" in res.stdout
    return {"exit_code": res.returncode, "nodos": 1, "pasos": 3, "compat_esp32": True}


def main() -> int:
    reporte = {
        "test_1_auditoria_firmware": test_1_auditoria_estatica_firmware(),
        "test_2_simulacion_pid_main_cpp_vs_fopdt": test_2_simulacion_firmware_pid_sobre_fopdt(),
        "test_3_puente_worker_dual_publish_y_fastapi": test_3_puente_worker_y_fastapi(),
        "test_4_simulador_esp32_dry_run": test_4_simulador_mqtt_dry_run(),
    }
    out_path = BASE_DIR / "hardware" / "resultado_pruebas_internas.json"
    out_path.write_text(json.dumps(reporte, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(reporte, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
