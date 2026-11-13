"""
Worker Asíncrono de Inferencia y Lazo Supervisor en Cascada
Proyecto de Tesis - Invernadero de Papa (La Paz, Bolivia)

Funcionalidad:
1. Suscribe a telemetría de microclima y detecciones de visión en MQTT.
2. Mantiene una ventana temporal deslizante thread-safe (`threading.Lock`).
3. Ejecuta periódicamente la función de Fusión Multimodal de Riesgo
   (heurística exacta por defecto o XGBoost calibrado opt-in).
4. Si el nivel pasa a ALTO o CRÍTICO, comanda nuevos setpoints al ESP32 vía MQTT
   (con puente dual-publish opt-in para firmware legacy) y dispara alertas Telegram.
"""

import asyncio
import json
import logging
import math
import os
import threading
import time
from collections import deque
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import paho.mqtt.client as mqtt

from server.app.core.config import settings
from server.app.services.database import db_service
from server.app.services.telegram_bot import telegram_service

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] [WORKER]: %(message)s"
)
logger = logging.getLogger("inference_worker")

_XGB_FEATURE_COLS = [
    "temp_interior_c", "hum_interior_pct", "vpd_kpa", "punto_rocio_c",
    "depresion_rocio_c", "lwh_continuo_horas", "grados_hora",
    "temp_in_media_6h", "temp_in_media_24h", "temp_in_std_24h", "oscilacion_termica_24h",
    "hum_in_media_6h", "hum_in_media_24h", "hum_in_max_24h", "hum_in_std_24h",
    "vpd_media_6h", "vpd_media_24h", "vpd_min_24h",
    "lwh_max_24h", "lwh_suma_48h",
    "delta_vpd_1h", "delta_temp_1h", "delta_hum_1h", "grados_hora_24h",
]


def _punto_rocio_magnus(temp_c: float, hum_pct: float) -> float:
    h = max(1.0, min(100.0, float(hum_pct)))
    alpha = ((17.27 * temp_c) / (237.3 + temp_c)) + math.log(h / 100.0)
    return (237.3 * alpha) / (17.27 - alpha)


def construir_vector_features_xgb(muestras: List[Dict[str, Any]]) -> np.ndarray:
    """Construye el vector causal de 24 características bioclimáticas desde el buffer."""
    temps = np.array([float(m.get("temp_in", 18.0)) for m in muestras], dtype=float)
    hums = np.array([float(m.get("hum_in", 70.0)) for m in muestras], dtype=float)
    vpds = np.array([float(m.get("vpd_kpa", 0.8)) for m in muestras], dtype=float)
    lwhs = np.array([float(m.get("lwh", 0.0)) for m in muestras], dtype=float)
    rocios = np.array(
        [float(m.get("punto_rocio", _punto_rocio_magnus(t, h))) for m, t, h in zip(muestras, temps, hums)],
        dtype=float,
    )
    grados_h = np.maximum(0.0, temps - 7.0)
    hoja_hum_bin = (lwhs > 0.0).astype(float)

    t_last, h_last, v_last = float(temps[-1]), float(hums[-1]), float(vpds[-1])
    rocio_last = float(rocios[-1])
    dep_rocio = max(0.0, t_last - rocio_last)

    t6, t24 = temps[-6:], temps[-24:]
    h6, h24 = hums[-6:], hums[-24:]
    v6, v24 = vpds[-6:], vpds[-24:]

    delta_vpd = float(vpds[-1] - vpds[-2]) if len(vpds) >= 2 else 0.0
    delta_temp = float(temps[-1] - temps[-2]) if len(temps) >= 2 else 0.0
    delta_hum = float(hums[-1] - hums[-2]) if len(hums) >= 2 else 0.0

    vec = [
        t_last, h_last, v_last, rocio_last,
        dep_rocio, float(lwhs[-1]), float(grados_h[-1]),
        float(np.mean(t6)), float(np.mean(t24)),
        float(np.std(t24, ddof=1)) if len(t24) > 1 else 0.0,
        float(np.max(t24) - np.min(t24)),
        float(np.mean(h6)), float(np.mean(h24)), float(np.max(h24)),
        float(np.std(h24, ddof=1)) if len(h24) > 1 else 0.0,
        float(np.mean(v6)), float(np.mean(v24)), float(np.min(v24)),
        float(np.max(lwhs[-24:])), float(np.sum(hoja_hum_bin[-48:])),
        delta_vpd, delta_temp, delta_hum, float(np.sum(grados_h[-24:])),
    ]
    return np.asarray(vec, dtype=float).reshape(1, -1)


class SupervisorWorker:
    def __init__(self, interval_s: Optional[float] = None, use_xgboost: Optional[bool] = None):
        self._state_lock = threading.Lock()
        self.buffer_clima = deque(maxlen=48)  # Buffer de 48 horas / muestras
        self._buffers_por_nodo: Dict[str, deque] = {}
        self.ultima_deteccion_vision = {
            "severidad_porcentaje": 0.0,
            "conteo_insectos": 0,
            "timestamp": time.time(),
        }
        self.score_riesgo_actual = 0.15
        self.nivel_actual = "BAJO"
        self.interval_s = float(
            interval_s if interval_s is not None else os.getenv("WORKER_INTERVAL_S", str(settings.WORKER_INTERVAL_S))
        )
        env_xgb = os.getenv("WORKER_USE_XGBOOST")
        if use_xgboost is not None:
            self.use_xgboost = bool(use_xgboost)
        elif env_xgb is not None:
            self.use_xgboost = env_xgb.strip().lower() in {"1", "true", "yes", "on"}
        else:
            self.use_xgboost = bool(settings.WORKER_USE_XGBOOST)
        self._xgb_bundle = self._cargar_modelo_xgboost() if self.use_xgboost else None

        # Cliente MQTT dedicado para el Worker
        try:
            self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="supervisor_inference_worker")
        except AttributeError:
            self.client = mqtt.Client(client_id="supervisor_inference_worker")

        if settings.MQTT_USERNAME and settings.MQTT_PASSWORD:
            self.client.username_pw_set(settings.MQTT_USERNAME, settings.MQTT_PASSWORD)

        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        self.running = False

    def _cargar_modelo_xgboost(self) -> Optional[Dict[str, Any]]:
        ruta = Path(os.getenv("RIESGO_MODEL_PATH") or settings.RIESGO_MODEL_PATH)
        if not ruta.is_file():
            logger.warning(f"WORKER_USE_XGBOOST activo pero no existe {ruta}; usando heurística base.")
            return None
        try:
            import joblib
            artefacto = joblib.load(ruta)
            if isinstance(artefacto, dict):
                return artefacto
            return {"model": artefacto}
        except Exception as exc:
            logger.warning(f"No se pudo cargar modelo XGBoost ({exc}); fallback a heurística.")
            return None

    def _on_connect(self, client, userdata, flags, rc, properties=None):
        if rc == 0:
            logger.info("Worker conectado a Mosquitto. Suscribiendo a telemetría y visión...")
            client.subscribe(settings.TOPIC_TELEMETRIA_CLIMA, qos=1)
            client.subscribe(settings.TOPIC_VISION_DETECCIONES, qos=1)
        else:
            logger.warning(f"Error conectando worker a MQTT: {rc}")

    def _on_message(self, client, userdata, msg):
        try:
            payload = json.loads(msg.payload.decode("utf-8"))
            if msg.topic == settings.TOPIC_TELEMETRIA_CLIMA:
                nodo_id = str(payload.get("nodo_id", "default"))
                muestra = {
                    "timestamp": time.time(),
                    "nodo_id": nodo_id,
                    "temp_in": float(payload.get("temp_aire", payload.get("temp_in", 18.0))),
                    "hum_in": float(payload.get("hum_aire", payload.get("hum_in", 70.0))),
                    "vpd_kpa": float(payload.get("vpd_kpa", 0.8)),
                    "lwh": float(payload.get("lwh_continuo_horas", 0.0)),
                }
                if "punto_rocio" in payload:
                    muestra["punto_rocio"] = float(payload["punto_rocio"])
                with self._state_lock:
                    self.buffer_clima.append(muestra)
                    nodo_buf = self._buffers_por_nodo.setdefault(nodo_id, deque(maxlen=48))
                    nodo_buf.append(muestra)
            elif msg.topic == settings.TOPIC_VISION_DETECCIONES:
                with self._state_lock:
                    self.ultima_deteccion_vision = {
                        "severidad_porcentaje": float(payload.get("severidad_porcentaje", 0.0)),
                        "conteo_insectos": int(payload.get("conteo_insectos", 0)),
                        "timestamp": time.time(),
                    }
        except Exception as e:
            logger.error(f"Error parseando mensaje MQTT en tópico {msg.topic}: {e}")

    def _predecir_p_clima_xgboost(self, clima_snapshot: List[Dict[str, Any]]) -> Optional[float]:
        if not self._xgb_bundle or len(clima_snapshot) < 6:
            return None
        try:
            X = construir_vector_features_xgb(clima_snapshot)
            scaler = self._xgb_bundle.get("scaler")
            if scaler is not None:
                X = scaler.transform(X)
            modelo = (
                self._xgb_bundle.get("xgb_base")
                or self._xgb_bundle.get("xgb_model")
                or self._xgb_bundle.get("model")
                or self._xgb_bundle.get("classifier")
            )
            if modelo is None:
                return None
            prob = float(modelo.predict_proba(X)[:, 1][0])
            cal = self._xgb_bundle.get("iso_xgb") or self._xgb_bundle.get("calibrator")
            if cal is not None:
                if hasattr(cal, "predict_proba"):
                    prob = float(cal.predict_proba(np.array([[prob]]))[:, 1][0])
                else:
                    prob = float(cal.predict(np.array([prob]))[0])
            return float(np.clip(prob, 0.0, 1.0))
        except Exception as exc:
            logger.warning(f"Fallo predicción XGBoost en worker ({exc}); usando heurística.")
            return None

    def calcular_fusion_multimodal(self) -> tuple:
        """
        Calcula la Fusión Multimodal de forma thread-safe:
        Score = 0.45 * Clima + 0.35 * Visión + 0.20 * Tendencia
        """
        with self._state_lock:
            clima_snapshot = list(self.buffer_clima)
            vision_snapshot = dict(self.ultima_deteccion_vision)

        # 1. Componente Climática (XGBoost opt-in o heurística exacta de tesis)
        p_clima_xgb = self._predecir_p_clima_xgboost(clima_snapshot) if self.use_xgboost else None
        if p_clima_xgb is not None:
            p_clima = p_clima_xgb
        elif len(clima_snapshot) >= 6:
            recientes = clima_snapshot[-12:]
            hum_media = np.mean([m["hum_in"] for m in recientes])
            lwh_max = np.max([m["lwh"] for m in recientes])
            vpd_min = np.min([m["vpd_kpa"] for m in recientes])

            p_clima = 0.0
            if lwh_max >= 10:
                p_clima += 0.50
            if hum_media >= 88.0:
                p_clima += 0.30
            if vpd_min <= 0.20:
                p_clima += 0.20
            p_clima = float(np.clip(p_clima, 0.0, 1.0))
        else:
            p_clima = 0.20  # Valor nominal por defecto

        # 2. Componente de Visión
        sev = vision_snapshot["severidad_porcentaje"]
        conteo = vision_snapshot["conteo_insectos"]
        score_vision = min(1.0, (sev / 20.0) * 0.65 + (conteo / 25.0) * 0.35)

        # 3. Componente de Tendencia Temporal (derivada en buffer)
        if len(clima_snapshot) >= 12:
            hums = [m["hum_in"] for m in clima_snapshot]
            derivada_hum = (hums[-1] - hums[0]) / len(hums)
            score_tend = float(np.clip(derivada_hum / 15.0, 0.0, 1.0))
        else:
            score_tend = 0.10

        # Fusión ponderada
        score_total = (0.45 * p_clima) + (0.35 * score_vision) + (0.20 * score_tend)
        score_total = float(np.clip(score_total, 0.0, 1.0))

        if score_total < 0.30:
            nivel, sp_temp, sp_hum = "BAJO", 18.0, 75.0
            accion = "Monitoreo rutinario."
        elif score_total < 0.55:
            nivel, sp_temp, sp_hum = "MEDIO", 18.5, 70.0
            accion = "Ventilación preventiva diurna."
        elif score_total < 0.75:
            nivel, sp_temp, sp_hum = "ALTO", 19.5, 65.0
            accion = "Deshumidificación activa nocturna; inhibición de rocío."
        else:
            nivel, sp_temp, sp_hum = "CRÍTICO", 20.0, 60.0
            accion = "Protocolo de choque fitosanitario: extracción forzada y biofungicida."

        return score_total, nivel, sp_temp, sp_hum, accion

    async def _obtener_sp_anterior(self, default: float = 18.0) -> float:
        fn = getattr(db_service, "obtener_ultimo_setpoint", None)
        if callable(fn):
            try:
                return float(await fn(default=default))
            except Exception:
                return default
        try:
            async with db_service.get_connection() as conn:
                async with conn.execute(
                    "SELECT sp_nuevo FROM auditoria_control_pid ORDER BY id DESC LIMIT 1;"
                ) as cursor:
                    row = await cursor.fetchone()
                    if row and row[0] is not None:
                        return float(row[0])
        except Exception:
            pass
        return default

    def _publicar_setpoints_mqtt(self, sp_t: float, sp_h: float) -> None:
        now_iso = datetime.now().isoformat()
        payload_sp = {
            "sp_temperatura": sp_t,
            "sp_humedad": sp_h,
            "usuario_origen": "SISTEMA_IA_SUPERVISOR",
            "timestamp": now_iso,
        }
        self.client.publish(settings.TOPIC_CONTROL_SETPOINTS, json.dumps(payload_sp), qos=1, retain=True)
        compat_env = os.getenv("MQTT_COMPAT_ESP32_LEGACY")
        compat = (
            compat_env.strip().lower() in {"1", "true", "yes", "on"}
            if compat_env is not None
            else bool(settings.MQTT_COMPAT_ESP32_LEGACY)
        )
        if compat:
            payload_legacy = {
                "sp_temp": sp_t,
                "sp_hum": sp_h,
                "usuario_origen": "SISTEMA_IA_SUPERVISOR",
                "timestamp": now_iso,
            }
            self.client.publish(settings.TOPIC_ESP32_SETPOINT_LEGACY, json.dumps(payload_legacy), qos=1, retain=True)

    async def ciclo_supervision(self):
        """Bucle periódico de evaluación y control en cascada."""
        self.running = True
        logger.info(f"Iniciando bucle de supervisión en cascada (período: {self.interval_s:g} segundos)...")

        while self.running:
            try:
                score, nivel, sp_t, sp_h, accion = self.calcular_fusion_multimodal()
                self.score_riesgo_actual = score

                payload_riesgo = {
                    "timestamp": datetime.now().isoformat(),
                    "score_riesgo": round(score, 3),
                    "nivel": nivel,
                    "sp_temperatura_sugerido": sp_t,
                    "sp_humedad_sugerido": sp_h,
                    "accion": accion,
                }
                self.client.publish(settings.TOPIC_RIESGO_INDICE, json.dumps(payload_riesgo), qos=1)

                if nivel in ["ALTO", "CRÍTICO"] and nivel != self.nivel_actual:
                    logger.warning(f"¡Cambio de estado fitosanitario a {nivel}! Score: {score:.3f}. Ajustando setpoints...")
                    self._publicar_setpoints_mqtt(sp_t, sp_h)
                    sp_anterior = await self._obtener_sp_anterior(default=18.0)

                    await db_service.registrar_auditoria_setpoint(
                        variable_control="TEMPERATURA_Y_HUMEDAD",
                        sp_anterior=sp_anterior,
                        sp_nuevo=sp_t,
                        usuario_origen="SISTEMA_IA_SUPERVISOR",
                        justificacion=f"Lazo externo IA por riesgo {nivel} (Score: {score:.3f}) | SP_Hum: {sp_h}%",
                    )
                    await db_service.registrar_evento_alarma(
                        tipo_evento=f"RIESGO_FITOSANITARIO_{nivel}",
                        nivel_severidad=nivel,
                        mensaje=f"Riesgo fúngico elevado. Setpoint temp ajustado a {sp_t}°C y humedad a {sp_h}%.",
                        valor_disparador=score,
                        accion_ejecutada="AJUSTE_SETPOINTS_Y_TELEGRAM",
                        notificado_telegram=True,
                    )

                    resumen_clima = (
                        f"• Nivel: `{nivel}` | Score: `{score:.3f}`\n"
                        f"• SP Temp comandado: `{sp_t}°C`\n"
                        f"• SP Hum comandado: `{sp_h}%`"
                    )
                    await telegram_service.enviar_alerta_con_foto(
                        titulo=f"Transición a Riesgo {nivel}",
                        score_riesgo=score,
                        nivel=nivel,
                        clima_resumen=resumen_clima,
                        accion_recomendada=accion,
                    )

                self.nivel_actual = nivel

            except Exception as e:
                logger.error(f"Error en ciclo de supervisión: {e}")

            await asyncio.sleep(self.interval_s)

    def iniciar(self):
        try:
            self.client.connect_async(settings.MQTT_BROKER_HOST, settings.MQTT_BROKER_PORT, keepalive=60)
            self.client.loop_start()
            asyncio.run(self.ciclo_supervision())
        except KeyboardInterrupt:
            logger.info("Deteniendo worker...")
            self.running = False
            self.client.loop_stop()
            self.client.disconnect()


if __name__ == "__main__":
    worker = SupervisorWorker()
    worker.iniciar()
