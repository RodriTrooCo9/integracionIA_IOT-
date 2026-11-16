> **AVISO: PROPUESTA DE REDACCIÓN — NO INSERTADO EN LA TESIS**

# Propuesta de Anexo Técnico de Reproducibilidad

*Propuesta de Anexo Técnico lista para revisión por el tribunal evaluador y el tutor académico (redacción en tercera persona impersonal, formato APA 7.ª edición). Documenta la especificación del entorno, el procedimiento de reproducción en menos de 30 minutos, el contrato de congelamiento criptográfico (`tesis-v1`), las invariantes verificables y la matriz de aseguramiento de calidad (`tests/` y `.github/workflows/ci.yml`).*

---

## 1. Especificación de Entorno, Dependencias y Contenedores

### 1.1 Entorno de Cómputo y Versiones de Intérprete

El repositorio admite ejecución reproducible en Python `3.10+`, habiéndose verificado integralmente en el entorno local sobre **`Python 3.14.4`** (`.venv`, arquitectura CPU x86_64 `12th Gen Intel Core i5-12450H` de `12` hilos, `6,92 GiB` de RAM física, sin GPU CUDA) y validado en integración continua (`.github/workflows/ci.yml`) bajo **`Python 3.11`**.

### 1.2 Separación de Dependencias (`requirements.txt` frente a `requirements-dev.txt`)

Con el objetivo de evitar imágenes de producción sobredimensionadas y reducir la deriva de versiones detectada en el diagnóstico base (`01_diagnostico.md`), las dependencias del proyecto se segregaron en dos manifiestos complementarios (y un manifiesto específico para el contenedor API/Worker):

1. **`requirements.txt` (Núcleo / Producción — `22` paquetes):** Reúne exclusivamente las bibliotecas requeridas para el funcionamiento operativo de FastAPI, Django (`django>=5.0,<=6.1.2`, verificado con `Django 6.1.2`), mensajería MQTT (`paho-mqtt>=1.6.1,<3.0.0`), persistencia (`influxdb-client>=1.41.0`, `aiosqlite>=0.20.0`), cálculo numérico/control (`numpy`, `scipy`, `pandas`, `joblib`, `control>=0.10.0`), visión ligera (`opencv-python-headless`, `pillow`), CLI (`rich`) y alertas (`python-telegram-bot>=20.8`). Se excluyeron herramientas de desarrollo (`pytest`, `pytest-asyncio`, `flake8`) y paquetes pesados de entrenamiento fuera de línea.
2. **`requirements-dev.txt` (Desarrollo, QA, Escala y ML — `+15` paquetes sobre `-r requirements.txt`):** Hereda el núcleo de producción e incorpora herramientas de pruebas y cobertura (`pytest>=8.1.1`, `pytest-asyncio>=0.23.6`, `pytest-cov>=5.0.0`), análisis estático y seguridad (`flake8>=7.0.0`, `bandit>=1.7.8`), inferencia CPU optimizada y datos columnares (`onnxruntime>=1.17.0`, `pyarrow>=15.0.0`), y entrenamiento/explicabilidad (`matplotlib`, `scikit-learn`, `xgboost`, `shap`, `optuna`, `torch`, `ultralytics`, `sahi`).
3. **`server/requirements.txt`:** Corrige el nombre del paquete `control>=0.10.0` (en reemplazo del identificador inexistente `python-control==0.10.1`) e incluye `opencv-python-headless`, `ultralytics`, `sahi`, `onnxruntime` y `python-multipart` requeridos por el servidor API y el *worker*.

### 1.3 Empaquetado en Contenedores (`server/Dockerfile`, `.dockerignore` y `docker-compose.yml`)

- **`server/Dockerfile` (usuario no-root y montaje externo de datos):** Construido a partir de `python:3.11-slim`, instala únicamente las librerías de sistema requeridas por OpenCV y diagnóstico (`libgl1`, `libglib2.0-0`, `curl`, `netcat-openbsd`), crea y activa un usuario sin privilegios de administrador (**`USER appuser`**), monta en tiempo de ejecución la base SQLite y los pesos desde volúmenes externos (eliminando la copia rígida de `data/invernadero_relacional.db` dentro de la imagen) e incorpora una sonda de salud nativa (`HEALTHCHECK` sobre `http://127.0.0.1:8000/api/v1/health`). *(Nota de diseño: la definición vigente emplea una única etapa endurecida con usuario no-root `appuser` y contexto depurado mediante `.dockerignore` que excluye `tesis/`, `thesis/`, `mejoras/`, `data/`, `.venv/`, `.env` y `config/mosquitto/passwd`; una compilación multi-etapa para separar compiladores de construcción y runtime puede incorporarse de forma incremental si se añaden dependencias nativas).*
- **`docker-compose.yml` (pila de `6` servicios):** Orquesta los contenedores `mosquitto` (`eclipse-mosquitto:2.0.18`), `influxdb` (`influxdb:2.7.5-alpine`), `telegraf` (`telegraf:1.30.0-alpine`), `grafana` (`grafana/grafana:10.4.1`), `fastapi_server` e `inference_worker` sobre la red puente `net_invernadero_iot`, con cuatro volúmenes persistentes (`mosquitto_data`, `mosquitto_log`, `influxdb_data`, `grafana_data`), límites explícitos de CPU y memoria (`deploy.resources.limits`) y `healthcheck` con condiciones de arranque ordenado (`condition: service_healthy`).

### 1.4 Plantilla de Configuración Segura (`.env.example`) sin Secretos Reales

El archivo `.env.example` documenta en `10` secciones todas las variables operativas manteniendo los valores por defecto compatibles con el **Modo Tesis** (`VISION_LAZY_LOAD=false`, `VISION_BACKEND=pytorch`, `WORKER_USE_XGBOOST=false`, `MQTT_COMPAT_ESP32_LEGACY=false`, `API_AUTH_TOKEN=` vacío, `DJANGO_ENV=development`). No contiene credenciales reales ni tokens productivos (utiliza marcadores explícitos como `TELEGRAM_BOT_TOKEN=tu_token_de_bot_aqui` y valores demostrativos locales). Asimismo, `config/mosquitto/passwd` se encuentra excluido del repositorio (`.gitignore` y `.dockerignore`) y se sustituye por la plantilla `config/mosquitto/passwd.example`, generándose localmente con permisos restrictivos `0600` y formato hash `PBKDF2-SHA512` (`$7$101$`) compatible con Eclipse Mosquitto.

---

## 2. Procedimiento Exacto de Reproducción (`< 30 min`)

### 2.1 Puesta en Marcha Base y Verificación Inicial (~8 min)

Los siguientes comandos preparan el entorno virtual Python, generan credenciales locales sin exponer secretos en Git, validan la integridad de la tesis e inicializan la base SQLite WAL:

```bash
# 1. Clonar repositorio y preparar entorno virtual (.venv)
git clone <URL_DEL_REPOSITORIO> IOTtesis
cd IOTtesis
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip

# Instalación núcleo (o requirements-dev.txt para ejecutar Fase 5, ONNX, PyArrow y QA)
.venv/bin/python -m pip install -r requirements-dev.txt

# 2. Preparar variables de entorno y credenciales Mosquitto (permisos 0600)
cp .env.example .env
.venv/bin/python scripts/cli.py gen-passwd

# 3. Verificar integridad criptográfica (77/77 SHA-256) y estado del sistema
.venv/bin/python scripts/cli.py verify-tesis
.venv/bin/python scripts/cli.py status

# 4. Inicializar tablas SQLite WAL, ensayos E1-E8 y ejecutar suite de pruebas
make init-db
make test
```

*(Nota: los pasos `1` y `2` pueden ejecutarse de manera compacta mediante `make setup` con `requirements.txt`).*

### 2.2 Reproducción en Modo Tesis por Defecto frente a Modo Mejorado Opt-In (~10–15 min)

La Tabla 1 detalla la equivalencia operativa entre los comandos del **Modo Tesis** (comportamiento por defecto preservado en `tesis-v1`) y los comandos o banderas del **Modo Mejorado** (activación explícita *opt-in*).

**Tabla 1**  
*Comandos exactos de reproducción: Modo Tesis por defecto frente a Modo Mejorado opt-in*

| Componente / Flujo | Modo Tesis por Defecto (`tesis-v1`) | Modo Mejorado Opt-In (`mejoras/escalabilidad`) |
| :--- | :--- | :--- |
| **Generación agroclimática (`2.160 h`)** | `.venv/bin/python scripts/generar_dataset_agroclimatico.py --output /tmp/agro_tesis.csv` *(genera CSV `1x` con `SHA-256` idéntico al congelado)* | `.venv/bin/python scripts/generar_dataset_agroclimatico.py --scale-nodos 10 --format parquet --output /tmp/agro_10x.parquet` |
| **Pipeline modular de datos** | Lectura CSV clásica en scripts originales | `.venv/bin/python scripts/cli.py pipeline validate data/synthetic/dataset_agroclimatico_invernadero.csv`<br>`.venv/bin/python scripts/cli.py pipeline convert <in.csv> <out.parquet> --compression zstd`<br>`.venv/bin/python scripts/cli.py pipeline check-leakage <out.parquet> --mode temporal` |
| **Riesgo fitopatológico (Fase 5)** | `.venv/bin/python scripts/cli.py tesis-fase5 --out-dir /tmp/fase5_tesis` *(o `scripts/ejecutar_fase5_riesgo_fusion.py --modo tesis`)* | `.venv/bin/python scripts/cli.py mejorado-fase5 --cv-folds 5 --tune-optuna-trials 20 --out-dir /tmp/fase5_mej --export-model /tmp/xgb_mej.pkl` |
| **Evaluación de visión (Fase 4)** | `.venv/bin/python scripts/ejecutar_fase4_evaluacion_vision.py --source tesis` | `.venv/bin/python scripts/ejecutar_fase4_evaluacion_vision.py --source colab` *(lee dinámicamente `verificacion.json`)* |
| **Visión CPU (PyTorch vs. ONNX)** | `.venv/bin/python scripts/cli.py bench-onnx --modo dry-run-check` *(inferencia por defecto con `VISION_BACKEND=pytorch`)* | `.venv/bin/python scripts/cli.py bench-onnx --modo benchmark-onnx --out-json /tmp/onnx_bench.json`<br>Variables `.env`: `VISION_LAZY_LOAD=true`, `VISION_BACKEND=onnx`, `VISION_MAX_CACHED_MODELS=2` |
| **Supervisor y puente MQTT ESP32** | Variables `.env`: `WORKER_USE_XGBOOST=false`, `MQTT_COMPAT_ESP32_LEGACY=false` | Variables `.env`: `WORKER_USE_XGBOOST=true`, `MQTT_COMPAT_ESP32_LEGACY=true`, `API_AUTH_TOKEN=<secreto>` |
| **Pila Docker + Django + Simulador** | `make up && make server` *(y en otra terminal `make simulador`)* | `make docker-build && make up` *(con `.env` configurado en modo mejorado)* y `make simulador` (`--scale-nodos 10 --compat-esp32` opcional) |
| **Panel de monitoreo de mejoras** | Consulta manual de reportes | `.venv/bin/python scripts/cli.py dashboard-mejoras --out mejoras/benchmarks/panel_mejoras.html` *(o `--serve --port 8050`)* |

### 2.3 Flujo Declarativo `dvc.yaml` y Reversión Instantánea a `tesis-v1`

El archivo `dvc.yaml` formaliza las seis etapas reproducibles locales sin requerir almacenamiento remoto en la nube: `generar_agroclima` (90 días, `seed=42`, `2.160` filas), `validar_agroclima`, `convertir_parquet` (PyArrow ZSTD, `chunk_size = 50.000`), `verificar_fuga_temporal` (particiones `60/20/20`), `entrenar_riesgo_fase5` y `verificar_integridad_tesis`, consignando en su sección `meta.frozen_artifacts_sha256` los resúmenes criptográficos esperados de `11` artefactos clave.

Para revertir el espacio de trabajo exactamente al estado de la tesis previa a las extensiones de ingeniería y comprobar su integridad:

```bash
git checkout tesis-v1
.venv/bin/python mejoras/_baseline/verificar_integridad.py
```

---

## 3. Contrato de Congelamiento Criptográfico (`tesis-v1`)

La inmutabilidad de la memoria escrita y de sus artefactos científicos se garantiza mediante cuatro mecanismos complementarios definidos en `mejoras/00_contrato_tesis.md`:

1. **Etiqueta Git inmutable (`tesis-v1`):** Anclada exactamente sobre el commit base **`b898902fb90c9a02a7aec37fd5aa0b33cd8c392e`** (`b898902`).
2. **Respaldo inmutable local:** Copia íntegra en `mejoras/_baseline/tesis_snapshot/` (con permisos de solo lectura) que resguarda el manuscrito `.docx`, los archivos Markdown principales (`00_auditoria.md` a `04_revision_apa7.md`, `cap1_introduccion.md` a `cap3_diseno_metodologico.md`, `anexos_instrumentos.md`, `referencias_apa7.md`, `pendientes.md`, `registro_evidencias.md`), `tesis/tablas/` y `tesis/figuras/`.
3. **Manifiesto SHA-256 (`mejoras/_baseline/baseline_sha256.json`):** Registra el tamaño exacto en bytes y el resumen `SHA-256` de **`77` archivos** críticos distribuidos en `tesis/`, `thesis/`, `data/models/entrenados_colab/`, `data/processed/*/report.json`, `data/synthetic/*.csv` y `firmware/esp32_control/.pio/build/esp32dev/firmware.bin`.
4. **Verificador reproducible (`mejoras/_baseline/verificar_integridad.py`):** Al ejecutarse directamente o mediante `scripts/cli.py verify-tesis` / `make verify-tesis`, comprueba automáticamente: (a) que el tag `tesis-v1` apunta a `b898902fb90c9a02a7aec37fd5aa0b33cd8c392e`; (b) que los `77/77` archivos mantienen tamaño y `SHA-256` idénticos; (c) que no se han añadido archivos dentro de `/tesis/`; y (d) que `/tesis/` es idéntico byte a byte al respaldo `tesis_snapshot/`, devolviendo código de salida `0` (`[OK] Integridad 100% verificada: 77/77 archivos SHA-256 intactos, tag tesis-v1=b898902, snapshot=/tesis/ idénticos.`).

Verificación alternativa directa desde consola sin dependencias externas:

```bash
git rev-parse --verify tesis-v1 && \
.venv/bin/python -c "import json,hashlib; d=json.load(open('mejoras/_baseline/baseline_sha256.json')); bad=[k for k,v in d['files'].items() if hashlib.sha256(open(k,'rb').read()).hexdigest()!=v['sha256']]; print('OK' if not bad else f'MODIFICADOS: {bad}'); assert not bad"
```

---

## 4. Tabla de Invariantes Verificables y Matriz de Pruebas Automáticas

### 4.1 Invariantes Verificables del Contrato de Tesis

La Tabla 2 concentra las invariantes numéricas, criptográficas y de contrato que deben permanecer inalteradas ante cualquier ejecución en modo por defecto.

**Tabla 2**  
*Invariantes verificables de la línea base (`00_contrato_tesis.md` y `dvc.yaml`)*

| Dominio | Artefacto / Parámetro | Invariante Verificable |
| :--- | :--- | :--- |
| **Integridad global** | `baseline_sha256.json` / tag `tesis-v1` | `77/77` archivos con `SHA-256` íntegro; commit `b898902fb90c9a02a7aec37fd5aa0b33cd8c392e`. |
| **Clasificación foliar (Colab)** | `yolo26n_plantvillage_classify/weights/best.pt` (`3.190.018 B`) | `SHA-256: d148b59f...db90ab`; `Val/Test Top-1 = 1,0000` (`n = 323`); `PlantVillage = 2.152` imgs (`1.506 / 323 / 323`). |
| **Detección foliar (Colab)** | `yolo26n_plantdoc_detect/weights/best.pt` (`5.430.853 B`) | `SHA-256: 24e18b2f...38b57b`; `Val mAP50 = 0,6343`, `Test mAP50 = 0,4926`, `mAP50-95 = 0,3216` (`n = 33`); `PlantDoc = 219` imgs / `569` cajas; `box_semantics = "whole_leaf"`, `severidad_disponible = false`. |
| **Detección comparativa** | `yolo11n_plantdoc_detect/weights/best.pt` (`5.484.122 B`) | `SHA-256: 9dff00d5...8d4508`; `Val mAP50 = 0,5918`, `mAP50-95 = 0,3981`. |
| **Control FOPDT / PID Optuna** | `metricas_comparativa_pid_onoff.csv` (`881 B`) / `prueba_escalon_fopdt.csv` (`42.983 B`) | $K = 0{,}1639\,^\circ\text{C}/\%$, $\tau = 242{,}96\text{ s}$, $\theta = 33{,}33\text{ s}$ ($R^2 = 0{,}9990$, $\text{RMSE} = 0{,}1178\,^\circ\text{C}$); Optuna: $K_p=15{,}9337, K_i=0{,}13589, K_d=1{,}5706$, $\text{IAE} = 1800{,}35$, $M_p = 1{,}61\,\%$, $TV_u = 152{,}87$ vs. On/Off ($\text{IAE} = 2566{,}79$, $M_p = 9{,}27\,\%$, $TV_u = 1900{,}0$). |
| **Simulación agroclimática** | `dataset_agroclimatico_invernadero.csv` (`198.857 B`) | `2.160 × 16` registros (`1.238` negativos / `922` positivos, `seed = 42`), `SHA-256: 2688aaef...b2b45`. |
| **Riesgo Fase 5 (Modo Tesis)** | `metricas_experimentos_fase5_riesgo.csv` (`418 B`) | `XGBoost (Calibrado)`: `ROC-AUC = 0,7123`, `PR-AUC = 0,7641`, `Brier = 0,1878`, `F1 = 0,6497` (`n_test = 432`). |
| **Firmware ESP32** | `firmware/esp32_control/.pio/build/esp32dev/firmware.bin` | `818.992 bytes`; `SHA-256: 147bffa7da79f5ed974305b2b4b3c4efb06a1681c994c9f4f04c9f5cc1011379`. |
| **Protocolo `E1–E8`** | `scripts/seed_experiments.py` / tabla `experimentos_ensayos` | `8` ensayos (`58 + 4 + 72 + 60 + 32 + 34 + 120 + 192`), total invariante `572,0 horas`. |
| **Contratos API / BD / Web** | `endpoints.py`, `schemas.sql`, `web/dashboard/` | FastAPI: ruta raíz `/` + `7` endpoints `/api/v1/*`, `SetpointsRequest` (`5..35 °C`, `30..95 %`); SQLite WAL: `5` tablas nucleares; `Django 6.1.2`, `15` rutas URL, `6` plantillas HTML. |

### 4.2 Matriz de Pruebas Automáticas (`tests/`) y Flujo CI/CD (`.github/workflows/ci.yml`)

La suite de pruebas automáticas evolucionó de `13` archivos y `117` pruebas aprobadas en la línea base (`29,06 %` de cobertura combinada en `server + scripts`) a **`16` archivos en `tests/` (`15` módulos `test_*.py` más `conftest.py`) y `141` pruebas aprobadas** (`141 passed` verificados tras las correcciones finales, alcanzando `59,97 %` de cobertura global: `68,04 %` en `server/` y `57,64 %` en `scripts/`, según `bench_fase3_calidad.json`). Las tablas 3 y 4 resumen la cobertura por categoría de pruebas y las compuertas automatizadas del flujo de integración continua.

**Tabla 3**  
*Matriz de suites automáticas en `tests/`*

| Archivo de Prueba (`tests/`) | Alcance y Contratos Verificados | Origen |
| :--- | :--- | :--- |
| `test_api_endpoints.py`, `test_django_web.py` | Endpoints FastAPI (`/api/v1/*`), rangos Pydantic, vistas Django (`6.1.2`), plantillas y `manage.py check`. | Línea base (`117`) |
| `test_mqtt_and_fusion.py`, `test_telegram_bot.py` | Mensajería MQTT, ecuación de fusión en `SupervisorWorker` y servicio de alertas Telegram. | Línea base (`117`) |
| `test_datasets_reales.py`, `test_yolo26.py`, `test_resume_training.py` | Curaduría `PlantVillage`/`PlantDoc`, dominio `CLASES_PAPA`, validación de `.metadata.json` y reanudación. | Línea base (`117`) |
| `test_colab_gpu.py`, `test_colab_package.py`, `test_flujo_colab.py`, `test_inicio_colab.py`, `test_reparar_dataset_colab.py` | Empaquetado y flujo de cuadernos `00–04` para entrenamiento en Google Colab. | Línea base (`117`) |
| `test_regresion_tesis_y_mejoras.py` (`6` pruebas) | Determinismo `2.160×16` (`SHA-256`), Fase 5 `--modo tesis` (`Brier=0,1878`, `ROC-AUC=0,7123`) vs. `--modo mejorado`, Fase 4 `--source colab` y `tracking_experimentos.py`. | Extensión QA (`+6`) |
| `test_seguridad_y_concurrencia.py` (`13` pruebas) | Bloqueo LFI (`403`), *magic bytes* (`400`), `MAX_UPLOAD_MB` (`413`), `API_AUTH_TOKEN` (`401`/`200`), rechazo PID negativo/`NaN`, `threading.Lock` y dual-publish en `worker.py`, SQLite WAL `busy_timeout=5000` (`20` ops concurrentes) y `simulador_esp32_mqtt.py --dry-run`. | Extensión QA (`+13`) |
| `test_pipeline_datos.py` (`5` pruebas) | Validación Pydantic/PyArrow, *streaming* CSV $\leftrightarrow$ Parquet ZSTD, estadísticas Welford, detección anti-fuga por `SHA-256` y orden temporal, y CLI de `pipeline_datos.py`. | Extensión QA (`+5`) |

**Tabla 4**  
*Compuertas de verificación continua en `.github/workflows/ci.yml` (`push` / `pull_request`)*

| *Job* en `ci.yml` | Entorno | Verificaciones Ejecutadas y Criterio de Aprobación |
| :--- | :--- | :--- |
| **`lint-and-validate`** | `ubuntu-latest`, Python `3.11` | `flake8` crítico (`E9,F63,F7,F82`: `0` errores); `flake8 --select=C901 --max-complexity=15` sobre `11` módulos clave y `tests/` (`0` violaciones); `bandit -r server web scripts -lll -ii` (`0` hallazgos `SEVERITY.HIGH`); `docker compose config --quiet`; `python web/manage.py check`; ejecución condicional de `mejoras/_baseline/verificar_integridad.py`. |
| **`test-suite`** | `ubuntu-latest`, Python `3.11` (`needs: lint-and-validate`) | Instala `requirements-dev.txt`, ejecuta `init_db.py` + `seed_experiments.py`, corre `pytest tests/ -v --cov=server --cov=scripts --cov-report=term-missing` y publica `junit/test-results.xml`. |
| **`firmware-validation`** | `ubuntu-latest`, PlatformIO CLI (`continue-on-error: true`) | Ejecuta `pio check --fail-on-defect=high` sobre `firmware/esp32_control` para comprobar estructura y sintaxis embebida sin alterar `firmware.bin`. |

---

## Referencias

Django Software Foundation. (2026). *Django documentation* [Software y documentación]. https://docs.djangoproject.com/

Docker Inc. (2026). *Docker Compose documentation*. https://docs.docker.com/compose/

Eclipse Foundation. (2026). *Eclipse Mosquitto documentation*. https://mosquitto.org/documentation/

GitHub. (2026). *GitHub Actions documentation*. https://docs.github.com/en/actions

pytest Development Team. (2026). *pytest documentation*. https://docs.pytest.org/en/stable/

ONNX Runtime Developers. (2026). *ONNX Runtime documentation*. https://onnxruntime.ai/docs/

Python Software Foundation. (2026). *Python 3 documentation*. https://docs.python.org/3/

Ramírez, S. (2026). *FastAPI documentation*. https://fastapi.tiangolo.com/

SQLite Consortium. (2026). *Write-Ahead Logging (WAL) — SQLite documentation*. https://www.sqlite.org/wal.html

Ultralytics. (2026). *Ultralytics YOLO26 & YOLO11 documentation: Unified end-to-end vision models and SAHI integration*. https://docs.ultralytics.com/
