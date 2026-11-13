# Diccionario Integral de Datos del Sistema IoT–PID–IA (`diccionario_datos.md`)

**Proyecto:** Sistema prototipo integrado de IoT, control PID e inteligencia artificial para la regulación microclimática y detección temprana de plagas en el cultivo de papa bajo invernadero (La Paz, Bolivia — ~3600 msnm)  
**Fuentes verificadas:** [`schemas.sql`](file:///home/rodrigo/Desktop/IOTtesis/server/app/models/schemas.sql), [`database.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/services/database.py), [`models.py`](file:///home/rodrigo/Desktop/IOTtesis/web/dashboard/models.py), [`generar_dataset_agroclimatico.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/generar_dataset_agroclimatico.py), [`pipeline_datos.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/pipeline_datos.py), [`vision_service.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/services/vision_service.py), [`config.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/core/config.py), [`main.cpp`](file:///home/rodrigo/Desktop/IOTtesis/firmware/esp32_control/src/main.cpp).

---

## 1. Base de Datos Relacional SQLite WAL (`data/invernadero_relacional.db`)

### 1.1 Configuración de Concurrencia y PRAGMAs (`DatabaseService`)
Aplicados automáticamente por conexión en [`database.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/services/database.py):
- `timeout = 20.0` s en `aiosqlite.connect(...)`
- `PRAGMA busy_timeout = 5000;` (espera hasta 5000 ms antes de retornar `SQLITE_BUSY`)
- `PRAGMA journal_mode = WAL;` (lectores y escritores concurrentes sin bloqueo mutuo)
- `PRAGMA synchronous = NORMAL;` (equilibrio durabilidad/rendimiento recomendado para WAL)
- `PRAGMA foreign_keys = ON;` (integridad referencial `detecciones_vision.nodo_camara -> nodos_sensores.nodo_id`)

### 1.2 Tablas Operativas Nucleares (5 tablas + 4 índices)

#### Tabla 1: `nodos_sensores`
Registro de dispositivos ESP32 y cámaras de visión artificial.

| Columna | Tipo SQLite | Nulable | Default / Constraint | Descripción |
| :--- | :--- | :---: | :--- | :--- |
| `nodo_id` | `VARCHAR(32)` | NO | `PRIMARY KEY` | Identificador único del nodo (ej. `esp32_invernadero_01`, `cam_invernadero_01`) |
| `nombre` | `VARCHAR(64)` | NO | — | Nombre legible del dispositivo |
| `descripcion` | `TEXT` | SÍ | `NULL` | Descripción funcional del nodo |
| `ip_asignada` | `VARCHAR(45)` | SÍ | `NULL` | Dirección IPv4/IPv6 local |
| `mac_address` | `VARCHAR(17)` | SÍ | `NULL` | Dirección MAC (`XX:XX:XX:XX:XX:XX`) |
| `firmware_version` | `VARCHAR(16)` | SÍ | `NULL` | Versión de firmware embebido (ej. `v1.0.0`) |
| `estado` | `VARCHAR(16)` | SÍ | `'ACTIVO'` | Estado operativo (`ACTIVO`, `INACTIVO`, `MANTENIMIENTO`) |
| `creado_en` | `TIMESTAMP` | SÍ | `CURRENT_TIMESTAMP` | Marca temporal de alta del nodo |

#### Tabla 2: `detecciones_vision`
Historial de inferencias de visión artificial (YOLO26n / YOLO11n + SAHI / colorimetría HSV).

| Columna | Tipo SQLite | Nulable | Default / Constraint | Descripción |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | `PRIMARY KEY AUTOINCREMENT` | Identificador secuencial |
| `timestamp` | `TIMESTAMP` | SÍ | `CURRENT_TIMESTAMP` | Fecha y hora de registro |
| `nodo_camara` | `VARCHAR(32)` | NO | `FK -> nodos_sensores(nodo_id)` | Nodo o cámara origen de la captura |
| `tipo_origen` | `VARCHAR(16)` | NO | — | `'HOJA_FOLLAJE'` o `'TRAMPA_AMARILLA'` |
| `ruta_imagen_original` | `TEXT` | NO | — | Ruta local a la imagen subida |
| `ruta_imagen_anotada` | `TEXT` | SÍ | `NULL` | Ruta local a la imagen anotada con cajas/etiqueta |
| `clase_detectada` | `VARCHAR(64)` | NO | — | Clase dominante en `CLASES_PAPA` o `'sin_deteccion'` |
| `confianza` | `REAL` | NO | — | Confianza media/top-1 en `[0.0, 1.0]` |
| `bbox_json` | `TEXT` | NO | — | JSON array con cajas `[{"x1", "y1", "x2", "y2", "clase", "confianza"}]` |
| `conteo_insectos` | `INTEGER` | SÍ | `1` | Conteo en trampas amarillas (`0` si `conteo_disponible=False`) |
| `severidad_porcentaje` | `REAL` | SÍ | `0.0` | Porcentaje de área afectada `[0.0, 100.0]` (`0.0` si `whole_leaf`/`classify`) |
| `tiempo_inferencia_ms` | `REAL` | SÍ | `NULL` | Latencia de inferencia en milisegundos |
| `procesado_con_sahi` | `BOOLEAN` | SÍ | `0` | `1` si se aplicó slicing SAHI `320x320`, `0` en caso contrario |

- **Índices:** `idx_detecciones_fecha (timestamp)`, `idx_detecciones_clase (clase_detectada)`.

#### Tabla 3: `eventos_alarmas`
Bitácora de incidentes microclimáticos, fitosanitarios y notificaciones enviadas a Telegram.

| Columna | Tipo SQLite | Nulable | Default / Constraint | Descripción |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | `PRIMARY KEY AUTOINCREMENT` | Identificador secuencial |
| `timestamp` | `TIMESTAMP` | SÍ | `CURRENT_TIMESTAMP` | Marca temporal del evento |
| `tipo_evento` | `VARCHAR(32)` | NO | — | Código de evento (ej. `RIESGO_FITOSANITARIO_ALTO`, `DETECCION_PATOGENO_ALTA`) |
| `nivel_severidad` | `VARCHAR(16)` | NO | — | `'INFO'`, `'WARNING'`, `'ALTO'`, `'CRÍTICO'`, `'CRITICAL'` |
| `mensaje` | `TEXT` | NO | — | Descripción detallada del evento |
| `valor_disparador` | `REAL` | SÍ | `NULL` | Valor numérico que disparó el umbral |
| `accion_ejecutada` | `TEXT` | SÍ | `NULL` | Acción automatizada ejecutada (`NOTIFICACION_TELEGRAM`, etc.) |
| `notificado_telegram` | `BOOLEAN` | SÍ | `0` | `1` si disparó notificación a Telegram |

- **Índice:** `idx_eventos_nivel (nivel_severidad, timestamp)`.

#### Tabla 4: `auditoria_control_pid`
Trazabilidad de cambios de *setpoint* (lazo supervisor IA y operador web) y ganancias PID (`Kp`, `Ki`, `Kd`).

| Columna | Tipo SQLite | Nulable | Default / Constraint | Descripción |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | `PRIMARY KEY AUTOINCREMENT` | Identificador secuencial |
| `timestamp` | `TIMESTAMP` | SÍ | `CURRENT_TIMESTAMP` | Marca temporal del cambio |
| `usuario_origen` | `VARCHAR(32)` | SÍ | `'SISTEMA_IA'` | Actor (`SISTEMA_IA`, `SISTEMA_IA_SUPERVISOR`, `OPERADOR_WEB`, `OPERADOR_DJANGO_WEB`) |
| `variable_control` | `VARCHAR(32)` | NO | — | `'TEMPERATURA'`, `'HUMEDAD'`, `'TEMPERATURA_Y_HUMEDAD'`, `'GANANCIAS_PID'` |
| `sp_anterior` | `REAL` | NO | — | Setpoint térmico previo (°C); consultado mediante `obtener_ultimo_setpoint(default=18.0)` |
| `sp_nuevo` | `REAL` | NO | — | Nuevo setpoint comandado (°C) |
| `kp` | `REAL` | SÍ | `NULL` | Ganancia proporcional PID |
| `ki` | `REAL` | SÍ | `NULL` | Ganancia integral PID |
| `kd` | `REAL` | SÍ | `NULL` | Ganancia derivativa PID |
| `justificacion` | `TEXT` | SÍ | `NULL` | Motivo técnico o score de riesgo |

#### Tabla 5: `experimentos_ensayos`
Registro de los 8 ensayos protocolizados `E1–E8` (total acumulado invariante: `572.0` horas).

| Columna | Tipo SQLite | Nulable | Default / Constraint | Descripción |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | `PRIMARY KEY AUTOINCREMENT` | Identificador secuencial |
| `codigo_experimento` | `VARCHAR(8)` | NO | — | Código `'E1'` a `'E8'` |
| `nombre_ensayo` | `VARCHAR(128)` | NO | — | Título del protocolo experimental |
| `tratamiento` | `VARCHAR(32)` | NO | — | Descripción del tratamiento / grupo |
| `fecha_inicio` | `TIMESTAMP` | NO | — | Inicio del ensayo |
| `fecha_fin` | `TIMESTAMP` | SÍ | `NULL` | Fin del ensayo |
| `duracion_horas` | `REAL` | SÍ | `NULL` | Duración en horas (`E1..E8` suman `572.0 h`) |
| `metricas_resumen_json` | `TEXT` | SÍ | `NULL` | JSON con métricas del protocolo |
| `observaciones` | `TEXT` | SÍ | `NULL` | Notas agronómicas y condiciones |

- **Índice:** `idx_experimentos_codigo (codigo_experimento)`.

*Tablas auxiliares de Django en la misma base:* `auth_user`, `auth_group`, `auth_permission`, `auth_group_permissions`, `auth_user_groups`, `auth_user_user_permissions`, `django_migrations`, `django_content_type`, `django_admin_log`, `django_session`, `control_publicado`, `seed_fixtures`.

---

## 2. Serie Agroclimática Sintética (`CSV` y `Parquet` PyArrow)

### 2.1 Columnas Base (16 columnas en modo tesis 1x; +`nodo_id` en modo multi-nodo)
Línea base congelada: `2.160` registros horarios (`90` días, `seed=42`, `2026-11-01 00:00:00` a `2027-01-29 23:00:00`), SHA-256 `2688aaef075771a8b4a0fa1ce2e07a222a92c6573f07b5706b64883e542b2b45`.

| # | Columna | Tipo Arrow / Pandas | Unidad | Rango Físico Validado | Origen / Ecuación |
| :-: | :--- | :--- | :---: | :---: | :--- |
| 0* | `nodo_id` *(solo `scale_nodos > 1`)* | `pa.string()` | — | `esp32_invernadero_NNN` | Identificador de invernadero/nodo |
| 1 | `timestamp` | `pa.timestamp('ns')` | ISO-8601 | Monotónico creciente (`1 h`) | Serie horaria continua |
| 2 | `temp_exterior_c` | `pa.float64()` | °C | `[-15.0, 45.0]` | Ciclo diurno La Paz + frentes fríos |
| 3 | `radiacion_solar_wm2` | `pa.float64()` | W/m² | `[0.0, 1400.0]` | Irradiancia cenital andina con nubosidad |
| 4 | `temp_interior_c` | `pa.float64()` | °C | `[-5.0, 55.0]` | Balance térmico + ganancia solar + PID |
| 5 | `hum_interior_pct` | `pa.float64()` | % HR | `[0.0, 100.0]` | Anticorrelación térmica + 4 temporales |
| 6 | `temp_suelo_c` | `pa.float64()` | °C | `[-5.0, 50.0]` | Media móvil 12h amortiguada (`0.9*T_in`) |
| 7 | `hum_suelo_pct` | `pa.float64()` | % | `[0.0, 100.0]` | Ciclo de riego semanal (`28 ± 5%`) |
| 8 | `vpd_kpa` | `pa.float64()` | kPa | `[0.0, 10.0]` | Ecuación de Tetens: $\max(0, e_s - e_a)$ |
| 9 | `punto_rocio_c` | `pa.float64()` | °C | `[-20.0, 45.0]` | Fórmula de Magnus-Tetens |
| 10 | `hoja_humeda_bin` | `pa.int64()` | `{0, 1}` | `{0, 1}` | `1` si `HR >= 90%` o `(T_in - T_dew) <= 0.6°C` |
| 11 | `lwh_continuo_horas` | `pa.float64()` | horas | `[0.0, 2160.0]` | Racha continua actual de hoja húmeda |
| 12 | `grados_hora` | `pa.float64()` | °C·h | `[0.0, 50.0]` | $\max(0, T_{\text{in}} - 7.0)$ (base *S. tuberosum*) |
| 13 | `blight_units_7d` | `pa.float64()` | BU | `[0.0, 672.0]` | Suma móvil 168h de Severity Values (Wallin 1962) |
| 14 | `vision_severidad_foliar_pct` | `pa.float64()` | % | `[0.0, 100.0]` | Daño foliar muestreado cada 6h + ruido |
| 15 | `vision_conteo_trampa_amarilla` | `pa.int64()` | insectos | `[0, 10000]` | Conteo muestreado cada 6h en trampa |
| 16 | `riesgo_infeccion_gt` | `pa.int64()` | `{0, 1}` | `{0, 1}` | Ground Truth: `1` si `blight_units_7d >= 14.0` |

### 2.2 Reglas de Partición Temporal y Prevención de Fuga (`Fase 5`)
- **Partición estricta sin *shuffle*:** `train = 60%` (`1.296 h`), `val = 20%` (`432 h`), `test = 20%` (`432 h`).
- **24 variables causales de entrada ML:** 6 base (`temp_interior_c`, `hum_interior_pct`, `vpd_kpa`, `punto_rocio_c`, `lwh_continuo_horas`, `grados_hora`) + 18 derivadas (`depresion_rocio_c`, `temp_in_media_6h/24h`, `temp_in_std_24h`, `oscilacion_termica_24h`, `hum_in_media_6h/24h`, `hum_in_max_24h`, `hum_in_std_24h`, `vpd_media_6h/24h`, `vpd_min_24h`, `lwh_max_24h`, `lwh_suma_48h`, `delta_vpd_1h`, `delta_temp_1h`, `delta_hum_1h`, `grados_hora_24h`).
- **Exclusión anti-fuga obligatoria:** `blight_units_7d` y `riesgo_infeccion_gt` están prohibidas en `feature_cols` (`pipeline_datos.py:verificar_fuga_temporal`). `StandardScaler` se ajusta exclusivamente sobre `train`.

---

## 3. Contratos JSON de Telemetría MQTT y Visión Artificial

### 3.1 Tópicos MQTT (`QoS 1`, Mosquitto `2.0.18`)

| Tópico | Emisor -> Receptor | Llaves JSON Clave | Validación / Rango |
| :--- | :--- | :--- | :--- |
| `invernadero/telemetria/microclima` | ESP32 / Simulador -> Worker / Telegraf | `nodo_id`, `zona`, `timestamp_ms`, `temp_aire`, `hum_aire`, `temp_suelo`, `hum_suelo`, `luz_lux`, `vpd_kpa`, `punto_rocio`, `sensores_ok` | `temp_aire ∈ [-10, 60]`, `hum_aire ∈ [0, 100]`, `vpd_kpa ∈ [0, 10]` |
| `invernadero/telemetria/pid` | ESP32 / Simulador -> Telegraf / InfluxDB | `nodo_id`, `timestamp_ms`, `variable`, `sp_temp`, `pv_temp`, `error`, `cv_salida`, `termino_p/i/d`, `modo`, `pwm_calefactor`, `pwm_extractor`, `antiwindup_activo` | `sp_temp ∈ [5, 35]`, `cv_salida ∈ [-100, 100]`, `pwm_* ∈ [0, 100]` |
| `invernadero/control/setpoints` | FastAPI / Worker -> Simulador / Puente | `sp_temperatura`, `sp_humedad`, `usuario_origen`, `timestamp` | `sp_temperatura ∈ [5.0, 35.0]`, `sp_humedad ∈ [30.0, 95.0]` |
| `invernadero/control/setpoint` | Puente compatible -> Firmware ESP32 congelado | `sp_temp`, `sp_hum` | Consumido por `main.cpp` |
| `invernadero/control/ganancias` | Django / Puente -> Firmware ESP32 | `kp`, `ki`, `kd` | Reales finitos `>= 0.0` |
| `invernadero/control/modo` | Operador -> ESP32 / Simulador | `modo` (`AUTO`, `MANUAL`) | String |
| `invernadero/vision/detecciones` | FastAPI -> Worker (`solo si apto_supervision=true`) | `id`, `timestamp`, `nodo_camara`, `tipo_origen`, `clase_detectada`, `confianza`, `conteo_insectos`, `severidad_porcentaje`, `tiempo_ms` | `clase_detectada` en `CLASES_PAPA` |
| `invernadero/riesgo/indice` | Worker -> Dashboard / Telegraf | `timestamp`, `score_riesgo`, `nivel`, `sp_temperatura_sugerido`, `sp_humedad_sugerido`, `accion` | `score_riesgo ∈ [0.0, 1.0]`, `nivel ∈ {BAJO, MEDIO, ALTO, CRÍTICO}` |

### 3.2 Contrato de Respuesta de Visión (`vision_service.procesar_imagen`)
Validado por `DeteccionVisionPayload` en [`pipeline_datos.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/pipeline_datos.py):
- `clase_detectada`: dominio cerrado `CLASES_PAPA` (`tizon_tardio`, `tizon_temprano`, `hoja_sana`, `mosca_minadora`, `pulgon`, `polilla_papa`) o `sin_deteccion`.
- `confianza`: `float` en `[0.0, 1.0]`.
- `bbox_json`: JSON string serializando una lista de objetos `{x1, y1, x2, y2, clase, confianza}`.
- `tarea_modelo`: `"detect" | "classify" | "colorimetria_hsv_trampa"`.
- `semantica_cajas`: `"unknown" | "whole_leaf" | "lesion" | "none"`.
- **Invariante de seguridad fitosanitaria:** si `tarea_modelo == "classify"` o `semantica_cajas ∈ {"whole_leaf", "unknown"}`, entonces `severidad_disponible == false` y `apto_supervision == false` (prohibido estimar severidad porcentual de lesión a partir de cajas de hoja completa).
