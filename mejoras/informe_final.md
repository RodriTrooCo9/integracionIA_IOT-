# Informe Final de Ingeniería, Escalabilidad y Verificación (`informe_final.md`)

**Proyecto:** Sistema prototipo integrado de IoT, control PID e inteligencia artificial para la regulación microclimática y detección temprana de plagas en el cultivo de papa bajo invernadero (La Paz, Bolivia)  
**Orquestador:** Equipo multiagente de ingeniería (Fases 0 a 5) | **Fecha:** 2026-11-13  
**Rama de mejoras:** `mejoras/escalabilidad` | **Tag inmutable de la tesis:** `tesis-v1` (`b898902fb90c9a02a7aec37fd5aa0b33cd8c392e`)  
**Estado de integridad de la tesis:** **`77/77` archivos `SHA-256` intactos** | **`0` modificaciones en `/tesis/*`, `/thesis/*`, `.docx` ni pesos/datasets congelados**

---

## 1. Resumen Ejecutivo

Se ejecutó un ciclo completo de auditoría, refactorización modular, aceleración en CPU, endurecimiento de seguridad, automatización de pruebas/CI y verificación matemática sin alterar ningún texto, tabla, figura ni resultado publicado de la tesis (`tesis-v1`).

Todas las mejoras operan preservando el **Modo Tesis por defecto** (compatibilidad 100 % hacia atrás), mientras que las optimizaciones que modifican tiempos, huellas de memoria, formatos columnares o calibración/búsqueda de hiperparámetros viven en `/mejoras/` o tras flags/variables **opt-in** documentados.

### Verificación global tras la última edición (`mejoras/escalabilidad`)
- **Integridad de tesis (`mejoras/_baseline/verificar_integridad.py` y `scripts/cli.py verify-tesis`):** `[OK] 77/77 archivos SHA-256 intactos, tag tesis-v1=b898902, snapshot=/tesis/ idénticos`.
- **Suite de pruebas (`pytest tests/ -q`):** **`141 passed`** (`117` originales + `24` nuevas pruebas de regresión de tesis, seguridad, concurrencia y pipeline de datos; 0 fallos, 0 skips). Cobertura medida con `--cov=server --cov=scripts`: `59.97%` (`2858/4766` sentencias antes de añadir `cli.py`/`dashboard_mejoras.py`) y `54%` sobre el total actual ampliado (`5285` sentencias), con `server/app/core/config.py` (`100%`), `pipeline_datos.py` (`93%`), `tracking_experimentos.py` (`94%`), `ejecutar_fase4` (`98%`), `ejecutar_fase5` (`95%`), `database.py` (`81%`), `endpoints.py` (`78%`) y `worker.py` (`70%`).
- **Análisis estático y configuración:** `flake8` (`0` errores críticos `E9,F63,F7,F82`, `0` violaciones `C901 > 15` en módulos nuevos/refactorizados), `bandit -r server web scripts -ll -ii` (`0` hallazgos `HIGH`; tras resolver `QA-01` y B108 `/tmp`, solo persisten `4` avisos `MEDIUM` preexistentes en scripts de descarga/seed y `main.py:73`), `docker compose config --quiet` (exit `0`).

---

## 2. Tabla Comparativa: Mejora → Medición Antes / Después → Impacto en la Tesis

| Área / Mejora | Implementación | Medición Antes (`tesis-v1` / Auditoría) | Medición Después (`mejoras/escalabilidad`) | Impacto en la Tesis |
| :--- | :--- | :--- | :--- | :--- |
| **1. Seguridad y LFI/Uploads/Auth** | [`config.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/core/config.py), [`endpoints.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/api/endpoints.py), [`telegram_bot.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/services/telegram_bot.py), [`views.py`](file:///home/rodrigo/Desktop/IOTtesis/web/dashboard/views.py) | `ruta_foto` sin restricción (LFI), sin límite/magic-bytes en uploads, `CORS *`+creds, PID `NaN`/`<0` aceptado, `esta_configurado` fallaba si token contenía `"token"` | Bloqueo LFI **`403`**, archivo falso **`400`**, `>MAX_UPLOAD_MB` **`413`**, PID negativo/`NaN` **`400`**, `API_AUTH_TOKEN` opt-in **`401`/`200`**, `esta_configurado` exacto (`0` fallos en 13 pruebas de seguridad) | **Ninguno** (`API_AUTH_TOKEN` vacío por defecto = retrocompatible) |
| **2. Secretos Mosquitto y Docker** | [`server/Dockerfile`](file:///home/rodrigo/Desktop/IOTtesis/server/Dockerfile), [`.dockerignore`](file:///home/rodrigo/Desktop/IOTtesis/.dockerignore), [`docker-compose.yml`](file:///home/rodrigo/Desktop/IOTtesis/docker-compose.yml), [`passwd.example`](file:///home/rodrigo/Desktop/IOTtesis/config/mosquitto/passwd.example) | `passwd` trackeado en Git; `Dockerfile` con paquete inexistente `python-control==0.10.1`, root y `COPY .db`; Compose sin healthchecks/límites | `passwd` des-trackeado y generado por CLI (`0600`, `$7$101$`); `Dockerfile` no-root `appuser` + `HEALTHCHECK`; `docker compose config --quiet` exit `0` | **Ninguno** (mismas rutas, red y puertos de servicios) |
| **3. Concurrencia SQLite WAL** | [`database.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/services/database.py) | Estrés 12 procesos (400 ops): **`67.00%`** errores `locked` en `DELETE` (`49.57 ops/s`) y **`21.00%`** en `WAL` sin timeout (`96.47 ops/s`) | Con `WAL + busy_timeout=5000 + synchronous=NORMAL + timeout=20.0`: **`0.00%` errores (`400/400` OK)** y **`105.68 ops/s`** (`2.13×`) | **Ninguno** (mismas `5` tablas y consultas SQL) |
| **4. Datos Out-of-Core y Parquet ZSTD (`1x`–`500x`)** | [`generar_dataset_agroclimatico.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/generar_dataset_agroclimatico.py), [`pipeline_datos.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/pipeline_datos.py), [`dvc.yaml`](file:///home/rodrigo/Desktop/IOTtesis/dvc.yaml) | Lectura CSV `500x` (`1.08M` filas): **`117.31 MiB`** disco, escritura `6.11 s`, lectura `1.2087 s`, pico heap `187.788 MB` | Parquet ZSTD `500x`: **`17.32 MiB`** (**`6.77×`** menor), escritura `1.72 s` (`3.56×`), `parquet_pruned` **`0.2811 s`** (**`4.30×`** más rápido), `parquet_chunked` heap **`1.727 MB`** (**`108.7×`** menor); `check-leakage` en `1.23 s` | **Ninguno** (`1x` por defecto genera SHA-256 bit-a-bit `2688aaef...2b45`; Parquet es opt-in) |
| **5. Arranque Lazy, LRU, Asyncio y Simulador v2** | [`vision_service.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/services/vision_service.py), [`worker.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/worker.py), [`simulador_esp32_mqtt.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/simulador_esp32_mqtt.py) | Startup RSS auditoría **`881.18 MB`** (`304.80 MB` eager single-model); visión síncrona; carrera sin `Lock` en worker; `TypeError` `paho-mqtt 2.x` | `VISION_LAZY_LOAD=true`: **`95.12 MB`** (**`-89.2%`**); LRU `MAX=2` `467.30` vs `480.29 MB`; `asyncio.to_thread` visión `5.43 -> 12.97 req/s` (`10` clientes, `0` err); worker `threading.Lock` **`49,274.4 eval/s`** a `10x` nodos (`0` err); simulador `10x` + `--compat-esp32` OK | **Ninguno** (`VISION_LAZY_LOAD=false` y `MQTT_COMPAT_ESP32_LEGACY=false` por defecto) |
| **6. Inferencia ONNX Runtime CPU (Opt-In)** | [`vision_service.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/services/vision_service.py), [`mejora_entrenamiento_vision.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/mejora_entrenamiento_vision.py), [`modelos_onnx/`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/modelos_onnx/) | PyTorch CPU: PV `8.513 ms` (`392.88 MB` RSS, `117.47 FPS`); PD `42.671 ms` (`425.36 MB`, `mAP50=0.4926`); endpoint worker PD `648.27 ms` (`304.80–881.18 MB`) | ORT Directo: PV **`2.724 ms`** (`3.12×`, **`102.78 MB`** `-73.84%`, `Top-1 agree=1.0000`); PD **`44.047 ms`** (`148.70 MB` `-65.04%`; Ultralytics ONNX `mAP50=0.4821`, `IoU=0.9017`); Servicio `VISION_BACKEND=onnx`: **`60.24 ms`** (**`10.76×`**, **`178.00 MB` RSS** `-79.8%`) | **Solo opt-in** (cambia latencia/RAM y ligeramente `mAP50` `0.4926 -> 0.4821` vía wrapper; no activa por defecto; requiere decisión si se reporta como trabajo futuro) |
| **7. Riesgo Fase 5: `TimeSeriesSplit`, Optuna, Early Stopping LSTM y Tracking** | [`ejecutar_fase5_riesgo_fusion.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/ejecutar_fase5_riesgo_fusion.py), [`tracking_experimentos.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/tracking_experimentos.py) | `--modo tesis`: `XGBoost Brier=0.1878`, `ROC-AUC=0.7123`; `LSTM 25 ép.` sin val `Brier=0.2649`, `ROC-AUC=0.6656` | `--modo mejorado`: `XGBoost Optuna` **`Brier=0.1768`** (`-5.86%`, Wilcoxon `p=0.0032`), `ROC-AUC=0.7221`; `LSTM ES+Iso` **`Brier=0.1661`** (`-37.30%`, `p=0.0174`), **`ROC-AUC=0.7442`**, `F1=0.6871` | **Solo opt-in / No aplicado por defecto** (cambia métricas: `--modo tesis` conserva `0.1878`/`0.7123` exactos) |
| **8. Evaluación Visión Colab Dinámica y Auditoría `dHash`** | [`ejecutar_fase4_evaluacion_vision.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/ejecutar_fase4_evaluacion_vision.py), [`mejora_entrenamiento_vision.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/mejora_entrenamiento_vision.py) | Scripts dispersos / tablas estáticas E1-E3; sin detección de casi-duplicados perceptuales | `--source tesis` exacto (`diff=0`); `--source colab` dinámico; `dHash` auditó `2152` PV + `219` PD hallando `3` pares cercanos `train/val`; CLI GPU lista | **Ninguno** (`--source tesis` por defecto intacto) |
| **9. CLI Unificada, Panel HTML, Docs y `.env`** | [`cli.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/cli.py), [`dashboard_mejoras.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/dashboard_mejoras.py), [`Makefile`](file:///home/rodrigo/Desktop/IOTtesis/Makefile), [`README.md`](file:///home/rodrigo/Desktop/IOTtesis/README.md) | Comandos dispersos, `.env.example` incompleto, rutas hardcoded `/home/rodrigo`, sin tablero unificado | CLI `8` subcomandos, panel [`panel_mejoras.html`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/panel_mejoras.html) (`2.52 MB`, `6/6` JSON, `4` figuras), `Makefile` reproducible `< 30 min`, cero `/tmp` hardcoded (`e044859`) | **Ninguno** |
| **10. Suite QA, Regresión y CI/CD** | [`tests/test_regresion_tesis_y_mejoras.py`](file:///home/rodrigo/Desktop/IOTtesis/tests/test_regresion_tesis_y_mejoras.py), [`test_seguridad_y_concurrencia.py`](file:///home/rodrigo/Desktop/IOTtesis/tests/test_seguridad_y_concurrencia.py), [`test_pipeline_datos.py`](file:///home/rodrigo/Desktop/IOTtesis/tests/test_pipeline_datos.py), [`ci.yml`](file:///home/rodrigo/Desktop/IOTtesis/.github/workflows/ci.yml) | `117 passed` (`3.54 s`), `29.06%` cobertura, `requirements.txt` mezclado con dev/ML, sin gate Bandit/complejidad | **`141 passed`** (`+24` pruebas), `59.97%` (`4766` stmts) / `54%` global tras sumar CLI/panel; `requirements.txt` (`22`) + `requirements-dev.txt` (`+15`); `QA-01` corregido (`93c4be4`) | **Ninguno** (blinda automáticamente la no-regresión de la tesis) |
| **11. Propuestas Académicas APA 7 (No Insertadas)** | [`propuesta_trabajo_futuro.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/propuesta_trabajo_futuro.md), [`propuesta_anexo_reproducibilidad.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/propuesta_anexo_reproducibilidad.md) | Sin documento consolidado de trabajo futuro basado en benchmarks ni anexo técnico de reproducibilidad | Redacción académica APA 7 verificada con fuentes reales y etiqueta explícita `PROPUESTA DE REDACCIÓN — NO INSERTADO EN LA TESIS` | **Requiere decisión del autor** (nunca insertado en `/tesis/`) |

---

## 3. Cambios que Alteran Métricas o Comportamiento: Por Qué NO se Aplicaron por Defecto

Conforme a la **Regla 3 (Compatibilidad hacia atrás)** y **Regla 4 (No modificar números publicados)**, ninguna optimización que altere métricas predictivas, hiperparámetros, latencias nominales del prototipo o formato de almacenamiento está activa por defecto:

1. **Activación `--modo mejorado` en Fase 5** (`Optuna 20 trials`, `TimeSeriesSplit`, `BioclimaticLSTM` con *early stopping* + calibración isotónica): mejora el `Brier Score` de XGBoost (`0.1878 -> 0.1768`) y de LSTM (`0.2649 -> 0.1661`), pero la tesis reporta los números del flujo original (`--modo tesis` sigue siendo el valor por defecto).
2. **Inferencia `VISION_BACKEND=onnx` y `WORKER_USE_XGBOOST=true`**: aceleran la inferencia CPU (`3.12×`–`10.76×`) y reducen RAM (`-65 %` a `-79.8 %`), pero por defecto `.env.example` y `config.py` mantienen `VISION_BACKEND=pytorch`, `VISION_LAZY_LOAD=false`, `WORKER_USE_XGBOOST=false` y `MQTT_COMPAT_ESP32_LEGACY=false` hasta que el tesista decida activarlos en producción.
3. **Generación escalada (`--scale-nodos`, `--format parquet`) y re-entrenamiento GPU (`mejora_entrenamiento_vision.py`)**: el comando por defecto de `generar_dataset_agroclimatico.py` genera exactamente el CSV `2160×16` congelado (`SHA-256 = 2688aaef...2b45`), y los pesos de `data/models/entrenados_colab/` permanecen intocados.

---

## 4. Riesgos Residuales y Elementos Pendientes

- **Hallazgos resueltos durante el cierre:**
  - `QA-01`: desalineación de clave `"xgb_model"` entre `ejecutar_fase5_riesgo_fusion.py` y `worker.py` corregida en el commit `93c4be4` (`worker.py` acepta ahora `"xgb_base"`, `"xgb_model"`, `"model"` o `"classifier"`).
  - B108 `/tmp` hardcoded y ruta absoluta local en `cli.py` / `dashboard_mejoras.py` corregidos en `e044859` (`tempfile.gettempdir()` y `IOT_PROJECT_ROOT`).
- **Riesgos residuales acotados:**
  - En Django, las vistas JSON (`/api/pid/`, `/api/setpoints/`, `/api/subir_imagen/`) mantienen `@csrf_exempt` para compatibilidad con integraciones HTTP locales; si se expone fuera de red local, debe habilitarse `API_AUTH_TOKEN` + `DJANGO_ENV=production` y migrarse a sesiones CSRF (ver [`pendientes.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/pendientes.md)).
  - El flujo completo en GPU Colab (`PlantDoc 100 épocas`, balanceo `PlantVillage`), las imágenes reales de lesiones $\le 5\,\%$ y trampas amarillas, y la calibración física FOPDT/gravimétrica en La Paz (`16°31'20.1"S, 68°07'25.6"W`) quedan listos para ejecutarse apenas exista hardware físico y sesión GPU.

---

## 5. Instrucciones de Reversión Exactas a `tesis-v1`

El estado original completo de la tesis está preservado en el tag Git inmutable `tesis-v1` (`b898902fb90c9a02a7aec37fd5aa0b33cd8c392e`) y en la copia de solo lectura [`mejoras/_baseline/tesis_snapshot/`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/_baseline/tesis_snapshot/). Para revertir el código en cualquier momento al estado previo a las mejoras y comprobar su integridad:

```bash
# Opción A: cambiar temporalmente de rama al estado congelado
git checkout tesis-v1

# Opción B: restaurar una rama limpia a partir de tesis-v1
git checkout -b verificacion-tesis tesis-v1

# Comprobar integridad criptográfica (77/77 archivos SHA-256 intactos)
.venv/bin/python mejoras/_baseline/verificar_integridad.py
```

---

## 6. Índice Completo de Entregables en `/mejoras/`

- **Contrato e Integridad:** [`00_contrato_tesis.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/00_contrato_tesis.md), [`verificar_integridad.py`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/_baseline/verificar_integridad.py), [`baseline_sha256.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/_baseline/baseline_sha256.json)
- **Diagnóstico y Verificación:** [`01_diagnostico.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/01_diagnostico.md), [`verificacion.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/verificacion.md)
- **Comparativas y Gráficas:** [`comparativa_datos_sqlite.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/comparativa_datos_sqlite.md), [`comparativa_entrenamiento_ia.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/comparativa_entrenamiento_ia.md), [`comparativa_escalabilidad.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/comparativa_escalabilidad.md), [`comparativa_tooling_usabilidad.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/comparativa_tooling_usabilidad.md), [`comparativa_calidad_ci.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/comparativa_calidad_ci.md), [`diccionario_datos.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/diccionario_datos.md)
- **Panel Interactivo y Benchmarks:** [`panel_mejoras.html`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/panel_mejoras.html), [`xgb_riesgo_mejorado.pkl`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/xgb_riesgo_mejorado.pkl), [`modelos_onnx/`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/modelos_onnx/), [`experimentos_tracking.db`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/experimentos_tracking.db)
- **Propuestas Académicas APA 7 (No Insertadas) y Pendientes:** [`propuesta_trabajo_futuro.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/propuesta_trabajo_futuro.md), [`propuesta_anexo_reproducibilidad.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/propuesta_anexo_reproducibilidad.md), [`pendientes.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/pendientes.md), [`pendientes_trainer.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/pendientes_trainer.md)
