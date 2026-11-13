# Prototipo Integrado IoT–PID–IA para Papa bajo Invernadero (La Paz, Bolivia)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Docker Compose](https://img.shields.io/badge/docker--compose-v2+-blue)](https://docs.docker.com/compose/)
[![PlatformIO](https://img.shields.io/badge/PlatformIO-ESP32-orange)](https://platformio.org/)
[![Thesis Baseline](https://img.shields.io/badge/baseline-tesis--v1-green)](mejoras/00_contrato_tesis.md)

Repositorio oficial del proyecto de grado / tesis:  
**"Prototipo de Sistema Integrado IoT–PID–Inteligencia Artificial para la Regulación Microclimática y Detección Temprana de Plagas en el Cultivo de Papa bajo Invernadero"**  
*Contexto agronómico y geográfico:* Departamento de La Paz, Bolivia (altitud ~3600 msnm, clima frío nocturno, alta amplitud térmica y radiación solar diurna).

---

## 1. Puesta en Marcha Reproducible (< 30 minutos)

Esta guía permite a un tercero instalar dependencias, generar credenciales locales de Mosquitto sin secretos en Git, verificar la integridad inmutable de la tesis (`tesis-v1`), ejecutar pruebas y levantar la infraestructura completa.

### Prerrequisitos
- **Python 3.10+** (verificado en `.venv` con Python 3.14.4)
- **Docker Engine 24+** y **Docker Compose v2+** (opcional para pila completa Mosquitto + InfluxDB + Telegraf + Grafana + FastAPI + Worker)
- **Git**

### Paso 1 — Clonar y preparar entorno Python + `.env` (~5 min)
```bash
git clone <URL_DEL_REPOSITORIO> IOTtesis
cd IOTtesis

python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt

cp .env.example .env
```

### Paso 2 — Generar credenciales locales de Mosquitto (~1 min)
`config/mosquitto/passwd` está excluido de Git (`.gitignore`). Genéralo localmente a partir de `.env` y `config/mosquitto/passwd.example` sin exponer contraseñas:
```bash
.venv/bin/python scripts/cli.py gen-passwd
# Equivalente con Makefile:
make gen-passwd
```

### Paso 3 — Verificar integridad de la tesis y correr pruebas (~2 min)
Comprueba que los **77 archivos** protegidos por SHA-256 y el tag Git `tesis-v1` están intactos, e inicializa SQLite WAL + suite Pytest:
```bash
.venv/bin/python scripts/cli.py verify-tesis
.venv/bin/python scripts/cli.py status
make init-db
make test
```

### Paso 4 — Arrancar la pila de servicios (~5–10 min)
**Opción A — Aplicación Web Django + Simulador MQTT (local sin contenedores de backend):**
```bash
make up          # Levanta mosquitto, influxdb, telegraf, grafana, fastapi_server, inference_worker
make server      # Inicia interfaz Django en http://localhost:8000
make simulador   # En otra terminal: simula telemetría ESP32 FOPDT vía MQTT
```
**Opción B — Solo stack Docker completo:**
```bash
make docker-build
make up
docker compose ps
```
Accesos locales por defecto:
- **Panel Web Django:** `http://localhost:8000`
- **API FastAPI / Docs:** `http://localhost:8000/docs` (si levantas FastAPI en `:8000` en lugar de Django) y `GET /api/v1/health`
- **Broker MQTT Mosquitto:** `localhost:1883` (WebSockets `:9001`)
- **InfluxDB v2:** `http://localhost:8086`
- **Grafana:** `http://localhost:3001` (configurable con `GRAFANA_PORT` en `.env`)

---

## 2. Modo Tesis vs. Modo Mejorado Opt-In (y Reversión a `tesis-v1`)

Por contrato ([`mejoras/00_contrato_tesis.md`](mejoras/00_contrato_tesis.md)), **el comportamiento por defecto del sistema es 100% compatible con la línea base de la tesis** (`tesis-v1`): métricas de Colab, pesos PyTorch `.pt`, heurística de fusión de riesgo en `SupervisorWorker`, particiones `data/processed/*` y `firmware.bin` permanecen inalterados.

Las optimizaciones de ingeniería de la rama `mejoras/escalabilidad` se activan de forma **explícita (Opt-In)** mediante variables en `.env` o flags CLI:

| Capacidad | Modo Tesis (Default) | Modo Mejorado (Opt-In) | Beneficio Medido |
| :--- | :--- | :--- | :--- |
| **Carga de Visión** | `VISION_LAZY_LOAD=false` | `VISION_LAZY_LOAD=true` | Reduce RSS startup FastAPI de `304.8 MB` a `95.1 MB` (`-89.2%` vs baseline `881.2 MB`) |
| **Backend Visión CPU** | `VISION_BACKEND=pytorch` | `VISION_BACKEND=onnx` | `3.12×`–`10.76×` más rápido en CPU y `-65%` a `-79.8%` de RAM (`onnxruntime`) |
| **Caché de Modelos** | `VISION_MAX_CACHED_MODELS=2` | `VISION_MAX_CACHED_MODELS=2` | Evicción LRU acotada para prevenir crecimiento ilimitado de RAM |
| **Worker de Riesgo** | `WORKER_USE_XGBOOST=false` | `WORKER_USE_XGBOOST=true` | Activa modelo XGBoost calibrado + explicabilidad SHAP (`RIESGO_MODEL_PATH`) |
| **Puente Firmware ESP32** | `MQTT_COMPAT_ESP32_LEGACY=false` | `MQTT_COMPAT_ESP32_LEGACY=true` | Traduce tópicos hacia el firmware ESP32 congelado (`invernadero/control/setpoint`) |
| **Seguridad FastAPI** | `API_AUTH_TOKEN=` (abierto) | `API_AUTH_TOKEN=<secreto>` | Exige `Bearer` / `X-API-Key` en endpoints protegidos (`/health` abierto) |
| **Seguridad Django Prod** | `DJANGO_ENV=development` | `DJANGO_ENV=production` | Exige `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=false` y `DJANGO_ALLOWED_HOSTS` estricto |
| **Pipeline Datos** | CSV clásico (`1x`) | `scripts/pipeline_datos.py` Parquet ZSTD | Hasta `6.77×` menos disco y memoria O(1) (`~1.7 MB` heap en `1.08 M` filas) |
| **Entrenamiento Fase 5** | `cli.py tesis-fase5` (`Brier=0.1878`) | `cli.py mejorado-fase5` | Optuna + `TimeSeriesSplit` + Early Stopping LSTM (`Brier=0.1661`, `-37.3%`) |

### Reversión instantánea a la línea base de la tesis
Si en cualquier momento deseas volver exactamente al estado congelado antes de las mejoras:
```bash
git checkout tesis-v1
.venv/bin/python mejoras/_baseline/verificar_integridad.py
```

---

## 3. CLI Operativa Unificada y Panel de Mejoras

El repositorio incluye una CLI unificada (`scripts/cli.py`) y un generador de panel HTML interactivo autocontenido (`scripts/dashboard_mejoras.py`):

```bash
.venv/bin/python scripts/cli.py --help
.venv/bin/python scripts/cli.py status                # Entorno, RAM, Git, modelos y flags
.venv/bin/python scripts/cli.py verify-tesis          # Verifica 77/77 SHA-256 + tag tesis-v1
.venv/bin/python scripts/cli.py tesis-fase5           # Reproduce Fase 5 (--modo tesis en carpeta segura)
.venv/bin/python scripts/cli.py mejorado-fase5        # Ejecuta Fase 5 (--modo mejorado + export)
.venv/bin/python scripts/cli.py bench-onnx            # Dry-run o --modo benchmark-onnx
.venv/bin/python scripts/cli.py pipeline --help       # Pipeline CSV/Parquet/anti-fuga
.venv/bin/python scripts/cli.py gen-passwd            # Genera config/mosquitto/passwd local
.venv/bin/python scripts/cli.py dashboard-mejoras --out mejoras/benchmarks/panel_mejoras.html
```

Para abrir un servidor HTTP local ligero con el panel consolidado de benchmarks y gráficas:
```bash
.venv/bin/python scripts/dashboard_mejoras.py --serve --port 8050
```

---

## 4. Colab y YOLO26

Abre [00_inicio_y_datasets.ipynb](notebooks/00_inicio_y_datasets.ipynb), celdas 1–4.
Para usarlo en Colab, sube `colab_yolo26_listo.zip` a Mi unidad y abre el cuaderno
actualizado: su celda 1 monta Drive y extrae el paquete si falta el proyecto.

**Ruta corta:** `00 → 01 → 02 → 04`.  
**Comparación de tesis:** `00 → 01 → 02 → 03 → 04`.

| Paso | Función |
| --- | --- |
| 00 | Proyecto, datasets reales y pendientes. Sin entrenamiento. |
| 01 | Clasificador YOLO26n-cls / PlantVillage. |
| 02 | Detector YOLO26n / PlantDoc. |
| 03 | Opcional: comparación por validación; reutiliza entrenamientos equivalentes. |
| 04 | Test final una vez, resumen y exportación opcional. |

El [índice de celdas](notebooks/README.md) y la [guía completa](docs/orden_cuadernos_colab.md)
indican exactamente qué ejecutar. PID y riesgo están separados en `notebooks/control/`
y `notebooks/riesgo/`; los cuadernos previos se conservan en `notebooks/archivo/`.

```bash
make colab-status    # qué hay listo y qué falta, sin entrenar
make colab-package   # paquete local con datos preparados para subir a Drive
```

Los datasets locales están preparados; los pesos y su evaluación se generan al
entrenar. No se suben automáticamente a Drive. Instala `requirements-vision.txt`
en el entorno de inferencia; consulta [la entrega de pesos al backend](docs/yolo26.md).

---

## 5. Arquitectura General del Sistema

La [guía de hardware e infraestructura](docs/README_hardware_infraestructura.md)
reúne los componentes, conexiones, alimentación, montaje, presupuesto y datos
pendientes para construir y documentar el prototipo.

El sistema implementa una arquitectura en cascada desacoplada:
1. **Lazo Rápido Local (ESP32):** Ejecuta control PID continuo a 10 Hz para temperatura y humedad con modulación por ancho de pulso proporcional a tiempo (SSR) y PWM (extractores). Si se interrumpe la red o el servidor central, el nodo sigue operando en modo autónomo.
2. **Lazo de Supervisión (Servidor IoT / Docker):** Ingesta datos mediante Mosquitto y Telegraf hacia InfluxDB v2, permitiendo visualización en Grafana. Un servicio FastAPI orquesta la inferencia de visión (YOLO + SAHI) y el modelo de riesgo fitopatológico (BlightManager + ML/XGBoost opt-in), ajustando los setpoints del lazo rápido por MQTT.

```mermaid
graph TD
    subgraph Invernadero_Fisico ["Invernadero Físico (La Paz)"]
        S1["Sensor SHT31 (Aire)"]
        S2["Sensor DS18B20 (Suelo)"]
        S3["Sensor Suelo Capacitivo"]
        S4["Sensor BH1750 (Luz)"]
        C1["Cámara USB 1080p / ESP32-CAM"]
        A1["Calefactor Cerámico (SSR 220V)"]
        A2["Extractor 12V DC (PWM)"]
        A3["Humidificador / Bomba 12V"]
        T1["Trampas Adhesivas Amarillas"]
    end

    subgraph Nodo_Control ["Nodo de Control Embebido"]
        ESP["ESP32 DevKit V1<br/>- Filtrado EMA/Hampel<br/>- PID Split-Range<br/>- Fail-Safe Local"]
    end

    subgraph Pila_Servidor ["Servidor Local (Docker Compose)"]
        MQ["Broker Mosquitto<br/>(MQTT :1883 / WS :9001)"]
        TG["Telegraf Agent"]
        INF["InfluxDB v2 (:8086)<br/>(Series de Tiempo)"]
        SQL["SQLite WAL (:local)<br/>(Visión & Ensayos)"]
        GF["Grafana (:3001)<br/>(Telemetría en Vivo)"]
        API["FastAPI Backend (:8000)<br/>- YOLO + SAHI / ONNX<br/>- FOPDT Twin<br/>- Fusión de Riesgo"]
        BOT["Bot Telegram<br/>(Alertas con Foto)"]
    end

    subgraph Nube_Google_Colab ["Entrenamiento Pesado (Nube)"]
        COL["Google Colab (GPU)<br/>- YOLO Training<br/>- Hyperparameter Tuning<br/>- Google Drive Storage"]
    end

    S1 & S2 & S3 & S4 --> ESP
    ESP --> A1 & A2 & A3
    C1 -. Fotos .-> API
    ESP -- MQTT QoS 1 --> MQ
    MQ --> TG --> INF
    MQ <--> API
    API --> SQL
    API -. Alertas .-> BOT
    INF --> GF
    API -- Ajuste Setpoints (MQTT) --> ESP
    COL -. Pesos PT / ONNX .-> API
```

---

## 6. Estructura de Directorios del Repositorio

```
IOTtesis/
├── config/                         # Configuraciones declarativas de servicios
│   ├── mosquitto/                  # Configuración y plantilla passwd.example de Mosquitto
│   ├── telegraf/                   # Mapeo MQTT a InfluxDB v2
│   └── grafana/                    # Aprovisionamiento automático de datasources/dashboards
├── data/                           # Almacenamiento local de datos (contratos preservados)
│   ├── raw/                        # Imágenes sin procesar (ignoradas en git)
│   ├── processed/                  # Datasets preparados (ignorados en git)
│   ├── synthetic/                  # Datos de simulación para pruebas
│   ├── models/                     # Pesos entrenados (.pt)
│   └── invernadero_relacional.db   # Base de datos relacional SQLite WAL
├── docs/                           # Documentación técnica y metodológica
├── experiments/                    # Protocolos y registros de experimentos E1 a E8
├── firmware/                       # Código fuente embebido (ESP32 PlatformIO + Wokwi)
├── mejoras/                        # Auditoría, contrato tesis-v1, benchmarks y comparativas
│   ├── 00_contrato_tesis.md        # Inventario exacto de invariantes congelados
│   ├── 01_diagnostico.md           # Auditoría técnica base
│   ├── _baseline/                  # Snapshot inmutable y verificar_integridad.py
│   ├── benchmarks/                 # Resultados JSON y panel_mejoras.html
│   └── comparativas/               # Reportes comparativos y figuras 300 DPI
├── notebooks/                      # Cuadernos Jupyter para Google Colab
├── scripts/                        # Utilidades, pipelines, CLI y simuladores
│   ├── cli.py                      # CLI operativa unificada (rich + argparse)
│   ├── dashboard_mejoras.py        # Generador/servidor de panel HTML de mejoras
│   ├── pipeline_datos.py           # Pipeline out-of-core CSV/Parquet + anti-fuga
│   ├── tracking_experimentos.py    # Tracking reproducible SQLite WAL + JSON
│   ├── init_db.py                  # Creación de tablas SQLite
│   └── simulador_esp32_mqtt.py     # Simulador FOPDT 1x/10x y puente legacy
├── server/                         # Backend FastAPI, visión LRU/ONNX y workers
├── tesis/ y thesis/                # Memoria de grado (SOLO LECTURA)
├── tests/                          # Suites Pytest (unitarias, integración, seguridad, QA)
├── web/                            # Frontend interactivo Django 6.1.2
├── .env.example                    # Plantilla documentada de variables de entorno
├── Makefile                        # Targets unificados (setup, test, lint, security, up)
├── docker-compose.yml              # Pila de contenedores con límites y healthchecks
└── requirements*.txt               # Dependencias base, visión y datasets
```

---

## 7. Tópicos MQTT y Esquemas de Datos

Consulta la especificación técnica completa en [`docs/especificacion_iot_protocolos.md`](docs/especificacion_iot_protocolos.md).

Principales canales:
- `invernadero/telemetria/microclima`: Temperatura, Humedad, Suelo, Luz, CO2, VPD, Punto de Rocío.
- `invernadero/telemetria/pid`: Setpoint, Variable de Proceso, Señal de Control (%), Salidas PWM.
- `invernadero/control/setpoints` (y puente opt-in `invernadero/control/setpoint` con `MQTT_COMPAT_ESP32_LEGACY=true`): Comandos de ajuste remoto desde lazo IA o panel web.
- `invernadero/vision/detecciones`: Conteo e inferencia de insectos y lesiones (YOLO + SAHI).
- `invernadero/alarmas/eventos` (y `invernadero/alerta` en firmware ESP32): Eventos críticos canalizados al bot de Telegram.

---

## 8. Licencia y Cita Académica

Este proyecto se distribuye bajo la licencia **MIT** para fines académicos y de investigación.  
Para citar este trabajo o hacer referencia a los algoritmos y metodología, remitirse a la memoria formal de tesis disponible en el directorio [`thesis/`](thesis/) y [`tesis/`](tesis/).
