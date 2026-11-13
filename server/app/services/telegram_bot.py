"""
Servicio del Bot de Telegram para Notificaciones de Alerta y Fotos
Proyecto de Tesis - Invernadero de Papa (La Paz, Bolivia)
"""

import asyncio
import logging
import re
from pathlib import Path
from typing import Optional, Dict, Any
import httpx
from server.app.core.config import settings

logger = logging.getLogger("telegram_bot")

_PLACEHOLDER_RE = re.compile(
    r"^(?:tu_token.*|tu_chat_id.*|your_token.*|changeme.*|placeholder.*|<.*>|none|null)$",
    re.IGNORECASE,
)


class TelegramService:
    def __init__(self, token: str = settings.TELEGRAM_BOT_TOKEN, chat_id: str = settings.TELEGRAM_CHAT_ID):
        self.token = token
        self.chat_id = chat_id
        self.base_url = f"https://api.telegram.org/bot{self.token}" if self.token else ""

    @property
    def esta_configurado(self) -> bool:
        token_str = str(self.token or "").strip()
        chat_str = str(self.chat_id or "").strip()
        if not token_str or not chat_str:
            return False
        if _PLACEHOLDER_RE.match(token_str) or _PLACEHOLDER_RE.match(chat_str):
            return False
        return True

    async def enviar_mensaje(self, texto: str, parse_mode: str = "Markdown") -> Dict[str, Any]:
        """
        Envía un mensaje de texto formateado a Telegram.
        Si las credenciales no están presentes, opera en modo simulación (mock).
        """
        if not self.esta_configurado:
            logger.info(f"[SIMULACIÓN TELEGRAM] Mensaje enviado a {self.chat_id or 'SIN_CHAT_ID'}:\n{texto}")
            return {"status": "mock_sent", "chat_id": self.chat_id, "texto": texto}

        url = f"{self.base_url}/sendMessage"
        payload = {
            "chat_id": self.chat_id,
            "text": texto,
            "parse_mode": parse_mode
        }
        async with httpx.AsyncClient(timeout=10.0) as client:
            try:
                resp = await client.post(url, json=payload)
                resp.raise_for_status()
                return resp.json()
            except Exception as e:
                logger.error(f"Error al enviar mensaje a Telegram: {e}")
                return {"status": "error", "detalle": str(e)}

    async def enviar_alerta_con_foto(
        self,
        titulo: str,
        score_riesgo: float,
        nivel: str,
        clima_resumen: str,
        accion_recomendada: str,
        ruta_foto: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Envía un reporte fitosanitario estructurado con fotografía adjunta anotada por YOLO+SAHI.
        """
        emojis = {
            "BAJO": "🟢",
            "MEDIO": "🟡",
            "ALTO": "🟠",
            "CRÍTICO": "🔴"
        }
        emoji = emojis.get(nivel.upper(), "⚠️")

        caption = (
            f"{emoji} *ALERTA FITOSANITARIA INVERNADERO PAPA*\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"*Nivel:* `{nivel.upper()}` | *Score:* `{score_riesgo:.3f}`\n"
            f"*Evento:* {titulo}\n"
            f"*Condiciones Microclima:*\n{clima_resumen}\n"
            f"*Acción Automatizada:* {accion_recomendada}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📍 _Estación Experimental La Paz (~3600 msnm)_"
        )

        if not self.esta_configurado:
            logger.info(f"[SIMULACIÓN TELEGRAM CON FOTO] Foto: {ruta_foto}\nCaption:\n{caption}")
            return {"status": "mock_sent_with_photo", "ruta_foto": ruta_foto, "caption": caption}

        foto_bytes = None
        foto_name = None
        if ruta_foto:
            foto_path = Path(ruta_foto)
            if await asyncio.to_thread(foto_path.is_file):
                foto_bytes = await asyncio.to_thread(foto_path.read_bytes)
                foto_name = foto_path.name

        if foto_bytes is not None and foto_name:
            url = f"{self.base_url}/sendPhoto"
            async with httpx.AsyncClient(timeout=20.0) as client:
                try:
                    files = {"photo": (foto_name, foto_bytes, "image/jpeg")}
                    data = {"chat_id": self.chat_id, "caption": caption, "parse_mode": "Markdown"}
                    resp = await client.post(url, data=data, files=files)
                    resp.raise_for_status()
                    return resp.json()
                except Exception as e:
                    logger.error(f"Error al enviar foto a Telegram: {e}. Reintentando solo texto.")
                    return await self.enviar_mensaje(caption)
        return await self.enviar_mensaje(caption)


telegram_service = TelegramService()
