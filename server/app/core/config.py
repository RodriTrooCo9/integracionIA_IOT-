"""
Configuración Central del Servidor FastAPI y Microservicios IoT
Proyecto de Tesis - Invernadero de Papa (La Paz, Bolivia)
"""

import os
from pathlib import Path
from typing import List, Literal, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
DATA_DIR = Path(os.getenv("BASE_DIR_DATA") or (BASE_DIR / "data"))


class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore", env_file=".env", case_sensitive=False)

    PROJECT_NAME: str = "Invernadero IoT-PID-IA Papa"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # Base de Datos Relacional SQLite y directorios desacoplables por entorno
    BASE_DIR_DATA: str = str(DATA_DIR)
    DATABASE_PATH: Optional[str] = None
    SQLITE_DB_PATH: str = (
        os.getenv("SQLITE_DB_PATH")
        or os.getenv("DATABASE_PATH")
        or str(DATA_DIR / "invernadero_relacional.db")
    )

    # Seguridad API & CORS (opt-in para mantener compatibilidad con modo tesis/tests)
    API_AUTH_TOKEN: str = ""
    ALLOWED_ORIGINS: str = (
        "http://localhost:8000,http://127.0.0.1:8000,"
        "http://localhost:8080,http://127.0.0.1:8080"
    )
    MAX_UPLOAD_MB: float = 10.0

    # Broker MQTT (Eclipse Mosquitto)
    MQTT_BROKER_HOST: str = os.getenv("MQTT_BROKER_HOST", "localhost")
    MQTT_BROKER_PORT: int = int(os.getenv("MQTT_BROKER_PORT", "1883"))
    MQTT_USERNAME: str = os.getenv("MQTT_USERNAME", "fastapi_server")
    MQTT_PASSWORD: str = os.getenv("MQTT_PASSWORD", "FastApiSecretPass2026!")

    # Tópicos MQTT (estándar servidor + puente opt-in firmware ESP32 congelado)
    TOPIC_TELEMETRIA_CLIMA: str = "invernadero/telemetria/microclima"
    TOPIC_TELEMETRIA_PID: str = "invernadero/telemetria/pid"
    TOPIC_CONTROL_SETPOINTS: str = "invernadero/control/setpoints"
    TOPIC_VISION_DETECCIONES: str = "invernadero/vision/detecciones"
    TOPIC_RIESGO_INDICE: str = "invernadero/riesgo/indice"
    TOPIC_ALARMAS: str = "invernadero/alarmas/eventos"
    MQTT_COMPAT_ESP32_LEGACY: bool = False
    TOPIC_ESP32_SETPOINT_LEGACY: str = "invernadero/control/setpoint"
    TOPIC_ESP32_GANANCIAS_LEGACY: str = "invernadero/control/ganancias"

    # Telegram Bot
    TELEGRAM_BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    TELEGRAM_CHAT_ID: str = os.getenv("TELEGRAM_CHAT_ID", "")

    # Visión Artificial
    _DEFAULT_COLAB_WEIGHTS: Path = (
        DATA_DIR / "models" / "entrenados_colab" / "yolo26n_plantdoc_detect" / "weights" / "best.pt"
    )
    _LEGACY_WEIGHTS: Path = DATA_DIR / "models" / "yolo26n_papa.pt"
    MODEL_WEIGHTS_PATH: str = str(
        _DEFAULT_COLAB_WEIGHTS if _DEFAULT_COLAB_WEIGHTS.is_file() else _LEGACY_WEIGHTS
    )
    VISION_DEMO_MODE: bool = False
    VISION_BOX_SEMANTICS: Literal["unknown", "whole_leaf", "lesion", "none"] = "unknown"
    VISION_LAZY_LOAD: bool = False
    VISION_MAX_CACHED_MODELS: int = 2
    VISION_BACKEND: Literal["pytorch", "onnx"] = "pytorch"
    UPLOAD_DIR: str = str(DATA_DIR / "raw" / "uploads")

    # Worker Supervisor & MLOps opt-in
    WORKER_INTERVAL_S: float = 15.0
    WORKER_USE_XGBOOST: bool = False
    RIESGO_MODEL_PATH: str = str(DATA_DIR / "models" / "riesgo_xgboost_calibrado.joblib")

    # InfluxDB v2
    INFLUXDB_URL: str = os.getenv("INFLUXDB_URL", "http://localhost:8086")
    INFLUXDB_TOKEN: str = os.getenv(
        "INFLUXDB_TOKEN",
        "my-super-secret-admin-auth-token-tesis-2026-lapaz-bolivia",
    )
    INFLUXDB_ORG: str = os.getenv("INFLUXDB_ORG", "agri_iot_tesis")
    INFLUXDB_BUCKET: str = os.getenv("INFLUXDB_BUCKET", "invernadero_data")

    @property
    def allowed_origins_list(self) -> List[str]:
        origins = [item.strip() for item in self.ALLOWED_ORIGINS.split(",") if item.strip()]
        return origins or ["http://localhost:8000", "http://127.0.0.1:8000"]


settings = Settings()
