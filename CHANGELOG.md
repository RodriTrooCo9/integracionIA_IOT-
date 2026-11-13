# Registro de Versiones y Cambios (Changelog)

Todas las versiones notables de este proyecto se documentan en este archivo siguiendo el estándar [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y adoptando [Versionado Semántico](https://semver.org/lang/es/) (`MAJOR.MINOR.PATCH`).

---

## [Unreleased] / [0.8.0-mejoras] - 2026-11-13 (Rama `mejoras/escalabilidad` — Fases 0–3)

Mejoras de arquitectura, escalabilidad, reproducibilidad, seguridad y usabilidad manteniendo **100 % intacta** la línea base de la tesis ([`tesis-v1`](mejoras/00_contrato_tesis.md), `77/77` SHA-256 verificados) y el **Modo Tesis por defecto**.

### Añadido
- **Fase 0 — Protección e Invariantes de Tesis:**
  - Tag Git inmutable `tesis-v1` (`b898902`), respaldo `mejoras/_baseline/tesis_snapshot/`, manifiesto `baseline_sha256.json` (`77` archivos) y verificador reproducible `mejoras/_baseline/verificar_integridad.py`.
  - Contrato formal `mejoras/00_contrato_tesis.md`.
- **Fase 1 — Auditoría Técnica y Medición Base:**
  - Diagnóstico completo (`mejoras/01_diagnostico.md`) y profiling reproducible (`mejoras/benchmarks/diagnostico_baseline.json`).
- **Fase 2 — Datos, Entrenamiento IA, Seguridad y Escalabilidad:**
  - Pipeline modular de datos `scripts/pipeline_datos.py` con validación Pydantic + PyArrow, conversión streaming CSV/Parquet ZSTD (`6.77×` menos disco en `1.08 M` filas, memoria `O(1)` de `~1.7 MB` heap) y verificador anti-fuga temporal/imágenes (`mejoras/diccionario_datos.md`).
  - Endurecimiento SQLite WAL + `busy_timeout=5000` (`0.00%` errores `database is locked` bajo 12 procesos concurrentes).
  - Tracking de experimentos `scripts/tracking_experimentos.py` (SQLite WAL + JSON), validación cruzada temporal `TimeSeriesSplit`, Optuna TPE en Fase 5 (`Brier 0.1878 -> 0.1768`), Early Stopping + calibración isotónica en `BioclimaticLSTM` (`Brier 0.2649 -> 0.1661`, `-37.3%`) y exportación reproducible (`xgb_riesgo_mejorado.pkl`).
  - Evaluación dinámica `--source colab` (`scripts/ejecutar_fase4_evaluacion_vision.py`) y pipeline de visión `scripts/mejora_entrenamiento_vision.py` con auditoría SHA-256/dHash y benchmark CPU ONNX Runtime (`3.12×` speedup en clasificación, `-65%` a `-73.8%` RAM).
  - Seguridad y escalabilidad opt-in en FastAPI, Django, `SupervisorWorker` (`thread-safe`) y `simulador_esp32_mqtt.py` (`--scale-nodos 10 --compat-esp32`): `VISION_LAZY_LOAD` (`-89.2%` RAM de arranque), caché LRU acotada (`VISION_MAX_CACHED_MODELS`), `VISION_BACKEND=onnx` (`10.76×` speedup en `plantdoc`), `API_AUTH_TOKEN`, guardia anti-LFI, límites `MAX_UPLOAD_MB`, validación PID, `docker-compose.yml` con healthchecks/resource limits y desacoplamiento de credenciales Mosquitto (`passwd.example`).
- **Fase 3 — Tooling, Usabilidad y Documentación (< 30 min):**
  - CLI operativa unificada `scripts/cli.py` (`rich` + `argparse`): `status`, `verify-tesis`, `tesis-fase5`, `mejorado-fase5`, `bench-onnx`, `pipeline`, `gen-passwd`, `dashboard-mejoras`.
  - Panel de monitoreo HTML autocontenido `scripts/dashboard_mejoras.py` con soporte `--serve` HTTP local y consolidación de JSONs y gráficas en `mejoras/`.
  - `Makefile` ampliado (`setup`, `gen-passwd`, `test-cov`, `lint`, `security`, `verify-tesis`, `cli`, `dashboard-mejoras`, `docker-build`, `up`, `down`, `simulador`), `.env.example` documentado con Modo Tesis por defecto, y `README.md` reproducible en `< 30` minutos con guía de reversión a `tesis-v1`.

### Planificado (Roadmap hacia v1.0.0)
- Despliegue físico en invernadero altiplánico piloto con variedades Huaycha y Desirée (Fase 8).
- Soporte para actualizaciones Over-The-Air (OTA) en firmware de nodos ESP32.
- Aplicación móvil Progressive Web App (PWA) con notificaciones push fuera de línea.
- Inferencia Edge embebida en aceleradores de hardware de bajo consumo (NVIDIA Jetson / NPU).

---

## [0.7.0] - 2026-10-21 (Fase 7: Aplicación Web Hiperinteractiva)
### Añadido
- **Aplicación Web Completa en Django 6 (`web/`):**
  - Panel en vivo (`/`): KPIs microclimáticos ($T_{in}, T_{out}, HR_{in}, VPD, T_{dew}$), gráficos dinámicos con Chart.js y refresco asíncrono vía Fetch API cada 3 segundos.
  - Semáforo fitosanitario con explicabilidad en lenguaje natural basada en valores SHAP.
  - Módulo de Control PID y Setpoints (`/control-pid/`): Sliders con límites de seguridad agronómica para papa ($18^\circ\text{C}$ / $75\%\text{ HR}$), sintonización manual de $K_p, K_i, K_d$ y protección Anti-Windup.
  - Sintonización Automática (Autotune) en 1 clic basada en el modelo FOPDT (Optuna TPE vs Cohen-Coon).
  - Trazabilidad y auditoría formal en base de datos relacional SQLite (`AuditoriaControlPID`).
  - Visor fitosanitario YOLO11n + SAHI (`/vision/`): Formulario de carga interactiva, interruptor de slicing $320\times320$, conteo de insectos, severidad foliar y renderizado de bounding boxes.
  - Gemelo Digital interactivo (`/gemelo-digital/`): Esquema gráfico transversal 2D con inyección de 5 perturbaciones altiplánicas (Normal, Helada nocturna, Temporal de niebla, Ola de calor, Brote de pulgón).
  - Tablero de ensayos científicos E1 a E8 (`/experimentos/`) con exportación de resultados en formato CSV estándar.
- **Automatización mediante Makefile:**
  - Comandos unificados: `make run` (ejecución ordenada completa), `make init-db`, `make test`, `make server`, `make tunnel` y `make docker-up`.
  - Integración nativa con `cloudflared tunnel` para exposición segura a través de túneles HTTPS de Cloudflare.
- **Batería de Pruebas Automatizadas:**
  - 11 pruebas específicas para Django en `tests/test_django_web.py` (total acumulado: 23/23 pruebas unitarias e integrales aprobadas).

---

## [0.6.0] - 2026-10-21 (Fase 6: Infraestructura IoT, Servidor e Integración)
### Añadido
- Orquestación completa en contenedores con Docker Compose:
  - Broker MQTT Eclipse Mosquitto con autenticación obligatoria PBKDF2-SHA512.
  - InfluxDB v2 para almacenamiento de series de tiempo de alta frecuencia.
  - Telegraf como agente colector MQTT a InfluxDB.
  - Grafana 10.4.1 con aprovisionamiento declarativo de tableros.
- Backend FastAPI asíncrono y lazo supervisor continuo de re-cálculo de setpoints.
- Servicio de notificaciones bidireccionales y envío de fotos mediante Bot de Telegram.
- Script automatizado de copias de seguridad atómicas SQLite y configuración (`scripts/backup_sistema_iot.sh`).
- Definición de servicio `systemd` para arranque desatendido (`iot-invernadero.service`).

---

## [0.5.0] - 2026-10-21 (Fase 5: Inteligencia Bio-Climática y Fusión de Decisión)
### Añadido
- Generador de dataset bio-climático sintético para invernadero en La Paz (`dataset_agroclimatico_invernadero.csv`).
- Implementación de línea base agronómica clásica BlightManager (Wallin / Hyre).
- Modelo de clasificación de riesgo con XGBoost Calibrado isotónicamente (reducción de Brier score a 0.1878 frente a 0.3142 tradicional).
- Módulo de explicabilidad global y local con SHAP TreeExplainer.
- Algoritmo de fusión de decisión en cascada (fusión de predicción bio-climática con visión computacional).

---

## [0.4.0] - 2026-10-21 (Fase 4: Modelos YOLO, SAHI y TensorBoard)
### Añadido
- Entrenamiento y fine-tuning de YOLO11n ($mAP_{50} = 0.884$, latencia promedio $78.4\text{ ms}$).
- Integración de Slicing Aided Hyper Inference (SAHI) logrando $+39.7\%$ de recall en micro-plagas (pulgón alado y mosca minadora).
- Seguimiento visual de curvas de aprendizaje y pérdidas con TensorBoard.

---

## [0.3.0] - 2026-10-21 (Fase 3: Dataset Fitosanitario y Albumentations)
### Añadido
- Dataset balanceado con 864 instancias anotadas en formato YOLOv8/11 y 6 clases fitopatológicas.
- Pipeline de aumentos fotométricos y geométricos con Albumentations preservando bounding boxes.
- Archivo de configuración central de visión `data/data.yaml`.

---

## [0.2.0] - 2026-10-21 (Fase 2: Identificación FOPDT y Sintonía PID)
### Añadido
- Ensayo de respuesta al escalón a lazo abierto y ajuste no lineal de parámetros FOPDT:
  - Ganancia estática: $K = 0.1639\text{ }^\circ\text{C/\%}$
  - Constante de tiempo: $\tau = 242.96\text{ s}$
  - Tiempo muerto: $\theta = 33.33\text{ s}$
- Optimización Bayesiana de ganancias PID con Optuna minimizando el índice ITAE ($K_p = 15.934, K_i = 0.1359, K_d = 1.571$).

---

## [0.1.0] - 2026-10-21 (Fase 0 y 1: Arquitectura y Firmware Embebido)
### Añadido
- Arquitectura de control jerárquica en cascada (Lazo interno 10 Hz en ESP32 + Lazo externo supervisor en servidor).
- Firmware en C++ para ESP32 sobre PlatformIO con control PID continuo, modulación SSR Zero-Crossing y persistencia en memoria NVS.
- Esquema de base de datos relacional SQLite (`server/app/models/schemas.sql`).
- Diagramas de arquitectura ISO e Isoflow en `diagramas/`.
