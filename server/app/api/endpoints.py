"""
Endpoints RESTful de la API FastAPI para Invernadero IoT-PID-IA
Proyecto de Tesis - Cultivo de Papa (La Paz, Bolivia)
"""

import asyncio
import hmac
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional

from fastapi import APIRouter, Depends, File, Form, Header, HTTPException, Query, UploadFile, status
from pydantic import BaseModel, Field

from server.app.core.config import settings
from server.app.services.database import db_service
from server.app.services.mqtt_client import mqtt_service
from server.app.services.telegram_bot import telegram_service
from server.app.services.vision_service import (
    UploadValidationError,
    VisionUnavailable,
    ejecutar_inferencia_ruta,
    guardar_imagen_validada,
    obtener_resumen_modelos_entrenados,
    vision_service,
)

router = APIRouter()
_HTTP_413 = getattr(status, "HTTP_413_CONTENT_TOO_LARGE", 413)


# ------------------------------------------------------------------------------
# Seguridad Opt-In (desactivada por defecto en modo tesis / pytest)
# ------------------------------------------------------------------------------
def verificar_api_token(
    authorization: Optional[str] = Header(default=None),
    x_api_key: Optional[str] = Header(default=None, alias="X-API-Key"),
) -> None:
    """Exige Bearer token o X-API-Key únicamente cuando API_AUTH_TOKEN está configurado."""
    token_esperado = (settings.API_AUTH_TOKEN or "").strip()
    if not token_esperado:
        return
    candidato = (x_api_key or "").strip()
    if not candidato and authorization:
        scheme, _, rest = authorization.partition(" ")
        if scheme.lower() == "bearer":
            candidato = rest.strip()
    if not candidato or not hmac.compare_digest(candidato, token_esperado):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de autenticación inválido o ausente",
        )


def _validar_ruta_foto_permitida(ruta_foto: Optional[str]) -> Optional[str]:
    """Restringe ruta_foto a directorios de datos/subidas para bloquear LFI."""
    if not ruta_foto:
        return None
    candidato = Path(ruta_foto).resolve()
    permitidos = [
        Path(settings.UPLOAD_DIR).resolve(),
        Path(settings.BASE_DIR_DATA).resolve(),
    ]
    if not any(candidato.is_relative_to(base) for base in permitidos):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Ruta de fotografía fuera de los directorios permitidos",
        )
    return str(candidato)


async def _leer_upload_acotado(imagen: UploadFile, max_mb: float) -> bytes:
    """Lee el upload en memoria aplicando límite estricto de tamaño antes de procesar."""
    max_bytes = int(max_mb * 1024 * 1024)
    chunks = []
    total = 0
    while True:
        chunk = await imagen.read(65536)
        if not chunk:
            break
        total += len(chunk)
        if total > max_bytes:
            raise HTTPException(
                status_code=_HTTP_413,
                detail=f"El archivo excede el tamaño máximo permitido ({max_mb:g} MB)",
            )
        chunks.append(chunk)
    return b"".join(chunks)


async def _obtener_ultimo_setpoint_seguro(default: float = 18.0) -> float:
    """Obtiene el último setpoint registrado usando database.obtener_ultimo_setpoint o fallback SQL."""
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


async def _evaluar_y_notificar_alerta(resultado: Dict[str, Any]) -> bool:
    """Registra alarma y envía alerta Telegram si la detección es apta y crítica."""
    apto = resultado.get("apto_supervision", False)
    sev = resultado["severidad_porcentaje"]
    conteo = resultado["conteo_insectos"]
    if not apto or (sev < 15.0 and conteo < 15):
        return False

    nivel_alerta = "CRÍTICO" if (sev >= 25.0 or conteo >= 25) else "ALTO"
    await db_service.registrar_evento_alarma(
        tipo_evento="DETECCION_PATOGENO_ALTA",
        nivel_severidad=nivel_alerta,
        mensaje=(
            f"Detección visual de {resultado['clase_detectada']}: "
            f"Severidad {sev}% | Conteo {conteo}"
        ),
        valor_disparador=sev,
        accion_ejecutada="NOTIFICACION_TELEGRAM",
        notificado_telegram=True,
    )
    resumen_clima = (
        f"• Clase: {resultado['clase_detectada']}\n"
        f"• Severidad: {sev}%\n"
        f"• Conteo: {conteo} insectos"
    )
    await telegram_service.enviar_alerta_con_foto(
        titulo=f"Detección de {resultado['clase_detectada'].replace('_', ' ').capitalize()}",
        score_riesgo=min(1.0, sev / 30.0),
        nivel=nivel_alerta,
        clima_resumen=resumen_clima,
        accion_recomendada="Inspección visual inmediata y preparación de aplicación dirigida.",
        ruta_foto=resultado["ruta_imagen_anotada"],
    )
    return True


# ------------------------------------------------------------------------------
# Modelos Pydantic para Validación de Esquemas
# ------------------------------------------------------------------------------
class SetpointsRequest(BaseModel):
    sp_temperatura: float = Field(..., ge=5.0, le=35.0, description="Setpoint de temperatura en °C")
    sp_humedad: float = Field(..., ge=30.0, le=95.0, description="Setpoint de humedad relativa en %")
    usuario_origen: str = Field(default="OPERADOR_WEB", description="SISTEMA_IA, OPERADOR_WEB o VALOR_DEFECTO")
    justificacion: Optional[str] = Field(default="Ajuste manual desde dashboard", description="Motivo del cambio")


class SetpointsResponse(BaseModel):
    status: str
    sp_temperatura: float
    sp_humedad: float
    timestamp: str
    publicado_mqtt: bool


class TelegramNotificationRequest(BaseModel):
    titulo: str = Field(..., description="Encabezado del reporte")
    mensaje: str = Field(..., description="Cuerpo del mensaje")
    nivel: str = Field(default="ALTO", description="BAJO, MEDIO, ALTO, CRÍTICO")
    ruta_foto: Optional[str] = Field(default=None, description="Ruta local opcional de imagen a adjuntar")


# ------------------------------------------------------------------------------
# 1. Healthcheck
# ------------------------------------------------------------------------------
@router.get("/health", tags=["Sistema"])
async def health_check():
    """Verifica estado de salud del backend, base de datos y conexión MQTT."""
    return {
        "status": "online",
        "proyecto": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "mqtt_conectado": mqtt_service.conectado,
        "sqlite_db": Path(settings.SQLITE_DB_PATH).exists(),
        "vision": {
            "disponible": vision_service.modelo is not None,
            "tarea": vision_service.tarea,
            "error": vision_service.error_modelo,
        },
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }


# ------------------------------------------------------------------------------
# 2. Inferencia de Visión Artificial (YOLO26 / YOLO11 + SAHI)
# ------------------------------------------------------------------------------
@router.get("/vision/modelos", tags=["Visión Artificial"], dependencies=[Depends(verificar_api_token)])
async def listar_modelos_vision():
    """Retorna el catálogo y métricas de validación/test de los checkpoints entrenados."""
    return {
        "modelo_por_defecto": settings.MODEL_WEIGHTS_PATH,
        "modelos": await asyncio.to_thread(obtener_resumen_modelos_entrenados),
    }


@router.post("/vision/inferir", tags=["Visión Artificial"], dependencies=[Depends(verificar_api_token)])
async def inferir_imagen(
    imagen: UploadFile = File(..., description="Archivo de imagen (JPEG, PNG)"),
    nodo_camara: str = Form("cam_invernadero_01"),
    tipo_origen: str = Form("HOJA_FOLLAJE", description="HOJA_FOLLAJE o TRAMPA_AMARILLA"),
    usar_sahi: bool = Form(False, description="Forzar segmentación SAHI"),
    modelo_id: Optional[str] = Form(
        None,
        description="ID opcional del modelo (yolo26n_plantdoc_detect, yolo26n_plantvillage_classify, yolo11n_plantdoc_detect)",
    ),
):
    """
    Recibe una imagen validada, ejecuta detección/clasificación fuera del event loop,
    persiste en BD y publica en MQTT solo métricas válidas para supervisión.
    """
    raw_bytes = await _leer_upload_acotado(imagen, settings.MAX_UPLOAD_MB)
    try:
        ruta_destino = await asyncio.to_thread(
            guardar_imagen_validada,
            raw_bytes,
            imagen.filename or "image.jpg",
            Path(settings.UPLOAD_DIR),
            settings.MAX_UPLOAD_MB,
        )
    except UploadValidationError as exc:
        raise HTTPException(status_code=exc.status_code, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Error guardando imagen subida: {exc}") from exc

    try:
        resultado = await asyncio.to_thread(
            ejecutar_inferencia_ruta,
            str(ruta_destino),
            tipo_origen,
            usar_sahi,
            modelo_id,
            False,
            vision_service,
        )
    except VisionUnavailable as exc:
        ruta_destino.unlink(missing_ok=True)
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except ValueError as exc:
        ruta_destino.unlink(missing_ok=True)
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        ruta_destino.unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail=f"Error en inferencia de visión: {exc}") from exc

    id_registro = await db_service.registrar_deteccion(
        nodo_camara=nodo_camara,
        tipo_origen=tipo_origen,
        ruta_original=resultado["ruta_imagen_original"],
        ruta_anotada=resultado["ruta_imagen_anotada"],
        clase_detectada=resultado["clase_detectada"],
        confianza=resultado["confianza"],
        bbox_json=resultado["bbox_json"],
        conteo_insectos=resultado["conteo_insectos"],
        severidad_porcentaje=resultado["severidad_porcentaje"],
        tiempo_inferencia_ms=resultado["tiempo_inferencia_ms"],
        procesado_con_sahi=resultado["procesado_con_sahi"],
    )

    mqtt_payload = {
        "id": id_registro,
        "timestamp": datetime.now().isoformat(),
        "nodo_camara": nodo_camara,
        "tipo_origen": tipo_origen,
        "clase_detectada": resultado["clase_detectada"],
        "confianza": resultado["confianza"],
        "conteo_insectos": resultado["conteo_insectos"],
        "severidad_porcentaje": resultado["severidad_porcentaje"],
        "tiempo_ms": resultado["tiempo_inferencia_ms"],
    }
    apto_supervision = resultado.get("apto_supervision", False)
    publicado_mqtt = mqtt_service.publicar(settings.TOPIC_VISION_DETECCIONES, mqtt_payload) if apto_supervision else False
    disparo_alerta = await _evaluar_y_notificar_alerta(resultado)

    return {
        "id_registro": id_registro,
        "resultado": resultado,
        "publicado_mqtt": publicado_mqtt,
        "alerta_telegram_disparada": disparo_alerta,
    }


# ------------------------------------------------------------------------------
# 3. Control de Setpoints y Auditoría PID
# ------------------------------------------------------------------------------
@router.post(
    "/control/setpoints",
    response_model=SetpointsResponse,
    tags=["Control PID"],
    dependencies=[Depends(verificar_api_token)],
)
async def actualizar_setpoints(req: SetpointsRequest):
    """
    Actualiza los setpoints de temperatura y humedad, audita la transacción
    en SQLite y publica en el tópico MQTT para comando del ESP32.
    """
    timestamp_actual = datetime.now().isoformat()
    sp_anterior = await _obtener_ultimo_setpoint_seguro(default=18.0)

    await db_service.registrar_auditoria_setpoint(
        usuario_origen=req.usuario_origen,
        variable_control="TEMPERATURA_Y_HUMEDAD",
        sp_anterior=sp_anterior,
        sp_nuevo=req.sp_temperatura,
        justificacion=f"{req.justificacion} | SP_Hum: {req.sp_humedad}%",
    )

    payload_mqtt = {
        "sp_temperatura": req.sp_temperatura,
        "sp_humedad": req.sp_humedad,
        "usuario_origen": req.usuario_origen,
        "timestamp": timestamp_actual,
    }
    publicado = mqtt_service.publicar(settings.TOPIC_CONTROL_SETPOINTS, payload_mqtt, qos=1, retain=True)
    if settings.MQTT_COMPAT_ESP32_LEGACY:
        payload_legacy = {
            "sp_temp": req.sp_temperatura,
            "sp_hum": req.sp_humedad,
            "usuario_origen": req.usuario_origen,
            "timestamp": timestamp_actual,
        }
        mqtt_service.publicar(settings.TOPIC_ESP32_SETPOINT_LEGACY, payload_legacy, qos=1, retain=True)

    return SetpointsResponse(
        status="success",
        sp_temperatura=req.sp_temperatura,
        sp_humedad=req.sp_humedad,
        timestamp=timestamp_actual,
        publicado_mqtt=publicado,
    )


# ------------------------------------------------------------------------------
# 4. Consultas Históricas y Alarmas
# ------------------------------------------------------------------------------
@router.get("/vision/historial", tags=["Visión Artificial"], dependencies=[Depends(verificar_api_token)])
async def obtener_historial_vision(limit: int = Query(20, ge=1, le=100)):
    """Obtiene las últimas detecciones de visión registradas en SQLite."""
    return await db_service.obtener_ultimas_detecciones(limit=limit)


@router.get("/alertas", tags=["Alertas"], dependencies=[Depends(verificar_api_token)])
async def obtener_alarmas(limit: int = Query(20, ge=1, le=100)):
    """Obtiene el historial de eventos críticos y alarmas del invernadero."""
    return await db_service.obtener_ultimas_alarmas(limit=limit)


# ------------------------------------------------------------------------------
# 5. Telegram Notificación Directa
# ------------------------------------------------------------------------------
@router.post("/telegram/notificar", tags=["Alertas"], dependencies=[Depends(verificar_api_token)])
async def notificar_telegram(req: TelegramNotificationRequest):
    """Permite el envío manual o de prueba de alertas a Telegram (ruta_foto restringida)."""
    ruta_segura = _validar_ruta_foto_permitida(req.ruta_foto)
    resp = await telegram_service.enviar_alerta_con_foto(
        titulo=req.titulo,
        score_riesgo=0.85,
        nivel=req.nivel,
        clima_resumen=req.mensaje,
        accion_recomendada="Verificación de sistema.",
        ruta_foto=ruta_segura,
    )
    return {"status": "ok", "telegram_response": resp}
