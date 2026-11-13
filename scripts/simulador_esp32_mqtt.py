#!/usr/bin/env python3
"""
simulador_esp32_mqtt.py
Simulador de nodo(s) ESP32 con lazo térmico FOPDT para pruebas sin hardware.
Soporta paho-mqtt 2.x (CallbackAPIVersion.VERSION2), escalado 1x/10x (--scale-nodos)
y modo compatible con tópicos legacy del firmware ESP32 (--compat-esp32).
Proyecto: Tesis IoT-PID-IA Papa Invernadero
"""

import argparse
import json
import math
import os
import random
import time
from dataclasses import dataclass
from typing import Dict, List

import paho.mqtt.client as mqtt

# Parámetros del Broker MQTT
MQTT_BROKER = os.getenv("MQTT_BROKER_HOST", "localhost")
MQTT_PORT = int(os.getenv("MQTT_BROKER_PORT", 1883))
MQTT_USER = os.getenv("MQTT_USERNAME", "esp32_nodo")
MQTT_PASS = os.getenv("MQTT_PASSWORD", "Esp32MicroclimaPass2026!")
CLIENT_ID = "simulador_esp32_la_paz"

# Tópicos estándar y legacy ESP32
TOPIC_TELEMETRIA_CLIMA = "invernadero/telemetria/microclima"
TOPIC_TELEMETRIA_PID = "invernadero/telemetria/pid"
TOPIC_CONTROL_SP = "invernadero/control/setpoints"
TOPIC_CONTROL_SP_LEGACY = "invernadero/control/setpoint"
TOPIC_CONTROL_GANANCIAS_LEGACY = "invernadero/control/ganancias"
TOPIC_CONTROL_MODO = "invernadero/control/modo"

# Variables de Estado del Proceso (FOPDT Térmico) para compatibilidad global
temperatura_actual = 14.5
humedad_actual = 78.0
setpoint_temp = 20.0
modo_operativo = "AUTO"

K_ganancia = 0.15
tau_constante_tiempo = 45.0
temp_ambiente_ext = 8.0

kp = 6.0
ki = 0.08
kd = 1.2
error_acumulado = 0.0
error_previo = 0.0
dt = 1.0
_COMPAT_ESP32 = False


@dataclass
class NodoESP32Simulado:
    nodo_id: str
    zona: str
    temperatura: float = 14.5
    humedad: float = 78.0
    setpoint_temp: float = 20.0
    kp: float = 6.0
    ki: float = 0.08
    kd: float = 1.2
    error_acumulado: float = 0.0
    error_previo: float = 0.0
    modo: str = "AUTO"

    def step(self, dt_s: float) -> Dict[str, dict]:
        error = self.setpoint_temp - self.temperatura
        if -100.0 <= self.error_acumulado <= 100.0:
            self.error_acumulado += error * dt_s
        derivada = (error - self.error_previo) / max(1e-3, dt_s)
        p_term = self.kp * error
        i_term = self.ki * self.error_acumulado
        d_term = self.kd * derivada
        cv_salida = max(-100.0, min(100.0, p_term + i_term + d_term))
        self.error_previo = error

        pwm_calefactor = max(0.0, cv_salida)
        pwm_extractor = abs(min(0.0, cv_salida))

        delta_calor = (
            -(self.temperatura - temp_ambiente_ext)
            + (K_ganancia * pwm_calefactor)
            - (0.10 * pwm_extractor)
        ) / tau_constante_tiempo

        self.temperatura += delta_calor * dt_s + random.uniform(-0.02, 0.02)
        self.humedad = max(40.0, min(95.0, self.humedad - (delta_calor * 1.5) + random.uniform(-0.1, 0.1)))

        vpd = calcular_vpd(self.temperatura, self.humedad)
        rocio = calcular_punto_rocio(self.temperatura, self.humedad)
        ts_ms = int(time.time() * 1000)

        payload_clima = {
            "nodo_id": self.nodo_id,
            "zona": self.zona,
            "timestamp_ms": ts_ms,
            "temp_aire": round(self.temperatura, 2),
            "hum_aire": round(self.humedad, 2),
            "temp_suelo": round(self.temperatura - 1.8, 2),
            "hum_suelo": 63.5,
            "luz_lux": 31500.0 if 6 <= time.localtime().tm_hour <= 18 else 0.0,
            "co2_ppm": 415.0,
            "vpd_kpa": vpd,
            "punto_rocio": rocio,
            "sensores_ok": True,
        }
        payload_pid = {
            "nodo_id": self.nodo_id,
            "timestamp_ms": ts_ms,
            "variable": "TEMPERATURA",
            "sp_temp": round(self.setpoint_temp, 2),
            "pv_temp": round(self.temperatura, 2),
            "error": round(error, 2),
            "cv_salida": round(cv_salida, 2),
            "termino_p": round(p_term, 2),
            "termino_i": round(i_term, 2),
            "termino_d": round(d_term, 2),
            "modo": self.modo,
            "pwm_calefactor": round(pwm_calefactor, 2),
            "pwm_extractor": round(pwm_extractor, 2),
            "antiwindup_activo": abs(cv_salida) >= 99.9,
        }
        return {"clima": payload_clima, "pid": payload_pid}


def calcular_vpd(temp, hum):
    """Calcula el Déficit de Presión de Vapor en kPa."""
    vp_sat = 0.61078 * math.exp((17.27 * temp) / (temp + 237.3))
    vp_act = vp_sat * (hum / 100.0)
    return round(vp_sat - vp_act, 3)


def calcular_punto_rocio(temp, hum):
    """Aproximación de Magnus para punto de rocío en °C."""
    a = 17.27
    b = 237.7
    alpha = ((a * temp) / (b + temp)) + math.log(max(hum, 1.0) / 100.0)
    return round((b * alpha) / (a - alpha), 2)


def on_connect(client, userdata, flags, reason_code, properties=None):
    """Callback compatible con paho-mqtt 1.x y 2.x (CallbackAPIVersion.VERSION2)."""
    rc_ok = reason_code == 0 or (hasattr(reason_code, "is_failure") and not reason_code.is_failure)
    if rc_ok:
        print(f"[✔] Conectado exitosamente al broker MQTT en {MQTT_BROKER}:{MQTT_PORT}")
        client.subscribe(TOPIC_CONTROL_SP)
        client.subscribe(TOPIC_CONTROL_MODO)
        if _COMPAT_ESP32:
            client.subscribe(TOPIC_CONTROL_SP_LEGACY)
            client.subscribe(TOPIC_CONTROL_GANANCIAS_LEGACY)
            print(f"[*] Compatibilidad ESP32 activa: {TOPIC_CONTROL_SP_LEGACY}, {TOPIC_CONTROL_GANANCIAS_LEGACY}")
    else:
        print(f"[⚠] Falla al conectar con código {reason_code}")


def on_message(client, userdata, msg):
    global setpoint_temp, modo_operativo, kp, ki, kd
    nodos: List[NodoESP32Simulado] = userdata if isinstance(userdata, list) else []
    try:
        payload = json.loads(msg.payload.decode("utf-8"))
        if msg.topic in {TOPIC_CONTROL_SP, TOPIC_CONTROL_SP_LEGACY}:
            val_sp = payload.get("sp_temperatura", payload.get("sp_temp", None))
            if val_sp is not None:
                setpoint_temp = float(val_sp)
                for n in nodos:
                    n.setpoint_temp = setpoint_temp
                print(f"[INFO] Nuevo setpoint recibido ({msg.topic}): {setpoint_temp} °C")
        elif msg.topic == TOPIC_CONTROL_GANANCIAS_LEGACY:
            kp = float(payload.get("kp", kp))
            ki = float(payload.get("ki", ki))
            kd = float(payload.get("kd", kd))
            for n in nodos:
                n.kp, n.ki, n.kd = kp, ki, kd
        elif msg.topic == TOPIC_CONTROL_MODO and "modo" in payload:
            modo_operativo = str(payload["modo"])
            for n in nodos:
                n.modo = modo_operativo
            print(f"[INFO] Nuevo modo operativo: {modo_operativo}")
    except Exception as e:
        print(f"[ERROR] Error al procesar mensaje MQTT: {e}")


def parse_args():
    parser = argparse.ArgumentParser(description="Simulador de nodos ESP32 MQTT (1x/10x)")
    parser.add_argument("--scale-nodos", type=int, default=1, help="Número de nodos ESP32 simulados (ej. 1 o 10)")
    parser.add_argument("--compat-esp32", action="store_true", help="Suscribe también a tópicos legacy del firmware")
    parser.add_argument("--interval", type=float, default=1.0, help="Periodo de muestreo en segundos")
    parser.add_argument("--max-steps", type=int, default=0, help="Pasos máximos a ejecutar (0 = infinito)")
    parser.add_argument("--dry-run", action="store_true", help="Ejecuta simulación sin conectar al broker MQTT")
    return parser.parse_args()


def crear_nodos_simulados(scale_nodos: int) -> List[NodoESP32Simulado]:
    total = max(1, int(scale_nodos))
    zonas = ["zona_a_central", "zona_b_norte", "zona_c_sur", "zona_d_este", "zona_e_oeste"]
    return [
        NodoESP32Simulado(
            nodo_id=f"esp32_invernadero_{idx:02d}",
            zona=zonas[(idx - 1) % len(zonas)],
            temperatura=14.5 + (idx - 1) * 0.2,
            humedad=78.0 - (idx - 1) * 0.4,
        )
        for idx in range(1, total + 1)
    ]


def main():
    global _COMPAT_ESP32, temperatura_actual, humedad_actual
    args = parse_args()
    _COMPAT_ESP32 = bool(args.compat_esp32)
    nodos = crear_nodos_simulados(args.scale_nodos)

    print("=" * 60)
    print(f"Iniciando Simulador ESP32 ({len(nodos)} nodo(s)) | compat_esp32={_COMPAT_ESP32}")
    print(f"Destino Broker: {MQTT_BROKER}:{MQTT_PORT} (Usuario: {MQTT_USER})")
    print("=" * 60)

    client = None
    if not args.dry_run:
        try:
            client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=CLIENT_ID, userdata=nodos)
        except AttributeError:
            client = mqtt.Client(client_id=CLIENT_ID, userdata=nodos)

        if MQTT_USER and MQTT_PASS:
            client.username_pw_set(MQTT_USER, MQTT_PASS)

        client.on_connect = on_connect
        client.on_message = on_message
        try:
            client.connect(MQTT_BROKER, MQTT_PORT, 60)
        except Exception as e:
            print(f"[ERROR] No se pudo conectar al broker ({e}). Verifica que Mosquitto esté corriendo.")
            return
        client.loop_start()

    step = 0
    try:
        while args.max_steps <= 0 or step < args.max_steps:
            t_inicio = time.time()
            for nodo in nodos:
                paquetes = nodo.step(args.interval)
                if client is not None:
                    client.publish(TOPIC_TELEMETRIA_CLIMA, json.dumps(paquetes["clima"]), qos=1)
                    client.publish(TOPIC_TELEMETRIA_PID, json.dumps(paquetes["pid"]), qos=1)
            temperatura_actual = nodos[0].temperatura
            humedad_actual = nodos[0].humedad
            step += 1
            t_ejecucion = time.time() - t_inicio
            if args.max_steps <= 0 or step < args.max_steps:
                time.sleep(max(0.01, args.interval - t_ejecucion))
    except KeyboardInterrupt:
        print("\n[!] Deteniendo simulador.")
    finally:
        if client is not None:
            client.loop_stop()
            client.disconnect()


if __name__ == "__main__":
    main()
