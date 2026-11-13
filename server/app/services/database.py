"""
Servicio Asíncrono de Persistencia Relacional (SQLite WAL + aiosqlite)
Proyecto de Tesis - Invernadero de Papa
"""

from contextlib import asynccontextmanager
from pathlib import Path
from typing import List, Dict, Any, Optional
import aiosqlite

from server.app.core.config import settings

DEFAULT_SCHEMA_PATH = Path(__file__).resolve().parent.parent / "models" / "schemas.sql"
DEFAULT_BUSY_TIMEOUT_MS = 5000
DEFAULT_CONNECT_TIMEOUT_S = 20.0


class DatabaseService:
    """Gestor asíncrono de SQLite en modo WAL endurecido para acceso multi-proceso."""

    def __init__(
        self,
        db_path: str = settings.SQLITE_DB_PATH,
        timeout: float = DEFAULT_CONNECT_TIMEOUT_S,
        busy_timeout_ms: int = DEFAULT_BUSY_TIMEOUT_MS,
    ):
        self.db_path = str(db_path)
        self.timeout = float(timeout)
        self.busy_timeout_ms = int(busy_timeout_ms)
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

    @asynccontextmanager
    async def get_connection(self):
        """Abre una conexión aiosqlite configurada con WAL, busy_timeout y FK."""
        conn = await aiosqlite.connect(self.db_path, timeout=self.timeout)
        conn.row_factory = aiosqlite.Row
        await conn.execute(f"PRAGMA busy_timeout = {self.busy_timeout_ms};")
        await conn.execute("PRAGMA journal_mode = WAL;")
        await conn.execute("PRAGMA synchronous = NORMAL;")
        await conn.execute("PRAGMA foreign_keys = ON;")
        try:
            yield conn
        finally:
            await conn.close()

    @asynccontextmanager
    async def obtener_conexion(self):
        """Alias compatible en español de get_connection()."""
        async with self.get_connection() as conn:
            yield conn

    async def init_db(self, schema_path: Optional[Path] = None) -> None:
        """Inicializa el esquema relacional y habilita WAL si aún no existe."""
        ruta_schema = Path(schema_path) if schema_path else DEFAULT_SCHEMA_PATH
        schema_sql = ruta_schema.read_text(encoding="utf-8")
        async with self.get_connection() as conn:
            await conn.executescript(schema_sql)
            await conn.commit()

    async def registrar_deteccion(
        self,
        nodo_camara: str,
        tipo_origen: str,
        ruta_original: str,
        ruta_anotada: Optional[str],
        clase_detectada: str,
        confianza: float,
        bbox_json: str,
        conteo_insectos: int = 1,
        severidad_porcentaje: float = 0.0,
        tiempo_inferencia_ms: float = 0.0,
        procesado_con_sahi: bool = False
    ) -> int:
        async with self.get_connection() as conn:
            # Auto-registrar el nodo de cámara si aún no existe en nodos_sensores
            await conn.execute(
                """
                INSERT OR IGNORE INTO nodos_sensores (nodo_id, nombre, descripcion)
                VALUES (?, 'Cámara Invernadero', 'Dispositivo de captura de visión artificial');
                """,
                (nodo_camara,)
            )
            cursor = await conn.execute(
                """
                INSERT INTO detecciones_vision (
                    nodo_camara, tipo_origen, ruta_imagen_original, ruta_imagen_anotada,
                    clase_detectada, confianza, bbox_json, conteo_insectos,
                    severidad_porcentaje, tiempo_inferencia_ms, procesado_con_sahi
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    nodo_camara, tipo_origen, ruta_original, ruta_anotada,
                    clase_detectada, confianza, bbox_json, conteo_insectos,
                    severidad_porcentaje, tiempo_inferencia_ms, int(procesado_con_sahi)
                )
            )
            await conn.commit()
            return cursor.lastrowid

    async def registrar_evento_alarma(
        self,
        tipo_evento: str,
        nivel_severidad: str,
        mensaje: str,
        valor_disparador: Optional[float] = None,
        accion_ejecutada: Optional[str] = None,
        notificado_telegram: bool = False
    ) -> int:
        async with self.get_connection() as conn:
            cursor = await conn.execute(
                """
                INSERT INTO eventos_alarmas (
                    tipo_evento, nivel_severidad, mensaje,
                    valor_disparador, accion_ejecutada, notificado_telegram
                ) VALUES (?, ?, ?, ?, ?, ?);
                """,
                (
                    tipo_evento, nivel_severidad, mensaje,
                    valor_disparador, accion_ejecutada, int(notificado_telegram)
                )
            )
            await conn.commit()
            return cursor.lastrowid

    async def registrar_alerta(
        self,
        tipo_evento: str,
        nivel_severidad: str,
        mensaje: str,
        valor_disparador: Optional[float] = None,
        accion_ejecutada: Optional[str] = None,
        notificado_telegram: bool = False
    ) -> int:
        """Alias compatible de registrar_evento_alarma()."""
        return await self.registrar_evento_alarma(
            tipo_evento=tipo_evento,
            nivel_severidad=nivel_severidad,
            mensaje=mensaje,
            valor_disparador=valor_disparador,
            accion_ejecutada=accion_ejecutada,
            notificado_telegram=notificado_telegram,
        )

    async def registrar_auditoria_setpoint(
        self,
        variable_control: str,
        sp_anterior: float,
        sp_nuevo: float,
        usuario_origen: str = "SISTEMA_IA",
        kp: Optional[float] = None,
        ki: Optional[float] = None,
        kd: Optional[float] = None,
        justificacion: Optional[str] = None
    ) -> int:
        async with self.get_connection() as conn:
            cursor = await conn.execute(
                """
                INSERT INTO auditoria_control_pid (
                    usuario_origen, variable_control, sp_anterior, sp_nuevo,
                    kp, ki, kd, justificacion
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    usuario_origen, variable_control, sp_anterior, sp_nuevo,
                    kp, ki, kd, justificacion
                )
            )
            await conn.commit()
            return cursor.lastrowid

    async def registrar_auditoria_pid(
        self,
        variable_control: str,
        sp_anterior: float,
        sp_nuevo: float,
        usuario_origen: str = "SISTEMA_IA",
        kp: Optional[float] = None,
        ki: Optional[float] = None,
        kd: Optional[float] = None,
        justificacion: Optional[str] = None
    ) -> int:
        """Alias compatible de registrar_auditoria_setpoint()."""
        return await self.registrar_auditoria_setpoint(
            variable_control=variable_control,
            sp_anterior=sp_anterior,
            sp_nuevo=sp_nuevo,
            usuario_origen=usuario_origen,
            kp=kp,
            ki=ki,
            kd=kd,
            justificacion=justificacion,
        )

    async def obtener_ultimo_setpoint(
        self,
        default: float = 18.0,
        variable_control: Optional[str] = None,
    ) -> float:
        """
        Consulta el último setpoint registrado en auditoria_control_pid.
        Retorna `default` si no existen registros o la tabla aún no está creada.
        """
        try:
            async with self.get_connection() as conn:
                if variable_control:
                    query = (
                        "SELECT sp_nuevo FROM auditoria_control_pid "
                        "WHERE variable_control = ? ORDER BY id DESC LIMIT 1;"
                    )
                    params = (variable_control,)
                else:
                    query = (
                        "SELECT sp_nuevo FROM auditoria_control_pid "
                        "WHERE variable_control != 'HUMEDAD' ORDER BY id DESC LIMIT 1;"
                    )
                    params = ()
                async with conn.execute(query, params) as cursor:
                    row = await cursor.fetchone()
                    if row is not None and row["sp_nuevo"] is not None:
                        return float(row["sp_nuevo"])
        except aiosqlite.OperationalError:
            return float(default)
        return float(default)

    async def obtener_ultimas_detecciones(self, limit: int = 20) -> List[Dict[str, Any]]:
        async with self.get_connection() as conn:
            async with conn.execute(
                """
                SELECT id, timestamp, nodo_camara, tipo_origen, clase_detectada,
                       confianza, conteo_insectos, severidad_porcentaje,
                       tiempo_inferencia_ms, procesado_con_sahi
                FROM detecciones_vision
                ORDER BY timestamp DESC
                LIMIT ?;
                """,
                (limit,)
            ) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]

    async def obtener_ultimas_alarmas(self, limit: int = 20) -> List[Dict[str, Any]]:
        async with self.get_connection() as conn:
            async with conn.execute(
                """
                SELECT id, timestamp, tipo_evento, nivel_severidad, mensaje,
                       valor_disparador, accion_ejecutada, notificado_telegram
                FROM eventos_alarmas
                ORDER BY timestamp DESC
                LIMIT ?;
                """,
                (limit,)
            ) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]


db_service = DatabaseService()


async def init_db(schema_path: Optional[Path] = None) -> None:
    """Inicializa la base de datos usando el servicio global."""
    await db_service.init_db(schema_path=schema_path)


def obtener_conexion():
    """Retorna el context manager asíncrono de conexión SQLite WAL."""
    return db_service.obtener_conexion()


async def registrar_deteccion(*args, **kwargs) -> int:
    return await db_service.registrar_deteccion(*args, **kwargs)


async def registrar_alerta(*args, **kwargs) -> int:
    return await db_service.registrar_alerta(*args, **kwargs)


async def registrar_auditoria_pid(*args, **kwargs) -> int:
    return await db_service.registrar_auditoria_pid(*args, **kwargs)


async def obtener_ultimo_setpoint(
    default: float = 18.0,
    variable_control: Optional[str] = None,
) -> float:
    return await db_service.obtener_ultimo_setpoint(
        default=default,
        variable_control=variable_control,
    )
