> **AVISO: PROPUESTA DE REDACCIÓN — NO INSERTADO EN LA TESIS**

# Propuesta de Extensión: Trabajo Futuro y Recomendaciones de Ingeniería

*Propuesta de redacción en español académico (tercera persona impersonal, normas APA 7.ª edición) destinada a complementar la sección de Trabajo Futuro y Recomendaciones de la memoria de grado, sin alterar las métricas, particiones, pesos ni resultados congelados de la línea base (`tesis-v1`).*

---

## 1. Delimitación entre la Línea Base de la Tesis (`tesis-v1`) y las Extensiones de Ingeniería Optativas

Con el propósito de preservar la integridad científica y la trazabilidad experimental de la investigación, se establece una separación estricta entre la **línea base congelada de la tesis** (`tesis-v1`, registrada en el commit `b898902` y auditada mediante `77` resúmenes criptográficos `SHA-256` en `mejoras/_baseline/baseline_sha256.json`) y las **extensiones de ingeniería desarrolladas de forma optativa** (*opt-in*) en el directorio `mejoras/` y la rama `mejoras/escalabilidad`.

La línea base reportada en el documento principal opera con el conjunto tecnológico de referencia basado en Python (`3.14.4` en el entorno local verificado), PyTorch (`best.pt` entrenado en Google Colab), XGBoost calibrado en memoria (`Brier Score = 0,1878`, `ROC-AUC = 0,7123`), almacenamiento tabular en CSV (`2.160` registros horarios en `90` días simulados), persistencia relacional en SQLite (`5` tablas operativas nucleares), una función heurística de fusión multimodal en `SupervisorWorker` y el binario embebido `firmware.bin` (`818.992 bytes`). Todas las mejoras propuestas para una fase posterior de escalamiento y despliegue productivo se diseñaron bajo compatibilidad estricta hacia atrás, de manera que el comportamiento por defecto reproduce exactamente los resultados de la tesis y cualquier optimización requiere activación explícita mediante variables de entorno (`.env`) o banderas de línea de comandos.

---

## 2. Optimización de Inferencia en Borde (*Edge* CPU) mediante ONNX Runtime

Una línea prioritaria de evolución tecnológica consiste en desacoplar la inferencia visual de la carga completa de PyTorch y Ultralytics en nodos de cómputo con memoria restringida, dado que la arquitectura del servidor local evaluado dispone de `6,92 GiB` de RAM física (con `1,3–1,6 GiB` disponibles bajo carga operativa) y carece de GPU dedicada (`12th Gen Intel Core i5-12450H`, `12` hilos). En la línea base (`01_diagnostico.md`), la importación ansiosa del servicio de visión alcanzó un consumo de memoria residente (RSS) de `881,18 MB`, y la ejecución de inferencia sobre CPU presentó latencias medias de `44,92 ms` (`249,78 ms` con particionado SAHI de `320 × 320 px`) para el detector `yolo26n_plantdoc_detect`.

Como extensión optativa (`VISION_LAZY_LOAD=true`, `VISION_MAX_CACHED_MODELS=2` y `VISION_BACKEND=onnx`), se exportaron los pesos congelados de Colab a formato ONNX sin modificar los archivos `.pt` originales y se evaluó la ejecución directa sobre el motor `onnxruntime.InferenceSession` (`CPUExecutionProvider`) frente a PyTorch y a la envoltura `AutoBackend` de Ultralytics en el 100 % del conjunto de prueba (`bench_fase2_trainer.json` y `bench_fase2_escalabilidad.json`):

1. **Clasificación foliar (`yolo26n_plantvillage_classify`, `n = 323` imágenes, `imgsz = 224`):** La inferencia con PyTorch (`.pt`, `3,042 MB`) registró una latencia media de `8,513 ms` (`p50 = 8,282 ms`, `p95 = 9,301 ms`, `117,47 FPS`), un consumo RSS aislado de `392,88 MB` y `Top-1 = 1,0000`. Al emplear la envoltura ONNX de Ultralytics, la sobrecarga del predictor Python incrementó la latencia media a `37,758 ms` (`26,48 FPS`, `Top-1 = 1,0000`). En contraste, la invocación directa de **ONNX Runtime** redujo la latencia media a `2,724 ms` (`p50 = 2,465 ms`, `p95 = 4,676 ms`, `367,06 FPS`, aceleración de `3,12×`), disminuyó la huella RSS a `102,78 MB` (`-73,84 %`) y conservó una concordancia `Top-1 = 1,0000` (`100,0 %`).
2. **Detección en campo (`yolo26n_plantdoc_detect`, `n = 33` imágenes, `85` instancias de prueba y `121` cajas evaluadas, `imgsz = 640`):** PyTorch (`.pt`, `5,179 MB`) obtuvo `42,671 ms` de latencia media (`p50 = 38,560 ms`, `p95 = 70,902 ms`, `23,44 FPS`), `425,36 MB` de RSS y `mAP@0.50 = 0,4926` (`mAP@0.50:0.95 = 0,3216`). La envoltura ONNX de Ultralytics alcanzó `74,931 ms` (`13,35 FPS`, `mAP@0.50 = 0,4821`, `mAP@0.50:0.95 = 0,3074`, con `IoU` medio emparejado de `0,9017` y acuerdo de clase dominante de `96,97 %`). Por su parte, **ONNX Runtime directo** mantuvo paridad de latencia (`44,047 ms` media, `p50 = 34,494 ms`, `p95 = 73,729 ms`, `22,70 FPS`) reduciendo la memoria RSS en `65,04 %` (`148,70 MB`).
3. **Impacto a nivel de servicio FastAPI (`bench_fase2_escalabilidad.json`):** En subprocesos aislados del servidor, habilitar carga diferida (`VISION_LAZY_LOAD=true`) redujo el RSS de arranque de `304,80 MB` (`VISION_LAZY_LOAD=false`) a `95,12 MB` (`-89,2 %` respecto a `881,18 MB`), y la política de desalojo LRU acotada a dos modelos mantuvo `467,30 MB` frente a `480,29 MB` sin límite. Al activar `VISION_BACKEND=onnx`, la huella RSS del proceso descendió a `178,00 MB` (`-79,8 %` respecto a la línea base) sin cargar PyTorch en memoria, mientras la latencia promedio del flujo de inferencia en `yolo26n_plantdoc_detect` disminuyó de `648,27 ms` (`p95 = 865,66 ms`) a `60,24 ms` (`p95 = 93,55 ms`, aceleración de `10,76×` y `-90,7 %` de latencia), preservando la clase predicha (`tizon_tardio`). Adicionalmente, el traslado de las operaciones bloqueantes de disco e inferencia fuera del bucle asíncrono ASGI mediante `asyncio.to_thread` elevó el rendimiento concurrente de `POST /api/v1/vision/inferir` de `5,43 req/s` (`1` cliente) a `12,97 req/s` (`10` clientes simultáneos, `0` errores).

Como recomendación futura, se sugiere evaluar la cuantización estática `INT8` sobre grafos ONNX y validar el despliegue en aceleradores embebidos de bajo consumo (p. ej., arquitecturas NVIDIA Jetson o unidades NPU dedicadas) para ejecutar mosaicos SAHI de alta frecuencia directamente en el invernadero.

---

## 3. Validación Temporal `TimeSeriesSplit`, Calibración Isotónica y Optimización Bayesiana con Optuna

En el modelado predictivo del riesgo fitopatológico (Fase 5, `2.160` horas simuladas con `SEED = 42` y `24` variables causales), la línea base (`--modo tesis`) empleó una partición cronológica única (`train = 1.296 h`, `val = 432 h`, `test = 432 h`) y entrenó la red `BioclimaticLSTM` durante `25` épocas fijas sin utilizar el subconjunto de validación `X_val_seq`. Con el fin de fortalecer la capacidad de generalización y la confiabilidad probabilística antes del despliegue con datos climáticos reales, se recomienda adoptar el flujo implementado en `--modo mejorado` (`comparativa_entrenamiento_ia.md` y `bench_fase2_trainer.json`):

1. **Validación cruzada temporal sin fuga de futuro (`TimeSeriesSplit`):** Al aplicar `5` particiones cronológicas (`4` *folds* válidos sobre `train+val`, `n = 1.728`), con ajuste estricto del escalador y de la calibración isotónica dentro de cada *fold*, el modelo `XGBoost` base registró en validación cruzada un `ROC-AUC = 0,7217 ± 0,1392`, `PR-AUC = 0,6102 ± 0,3002` y `Brier Score = 0,5049 ± 0,1823`. La búsqueda bayesiana mediante **Optuna** (`20` ensayos, Akiba et al., 2019) seleccionó árboles menos profundos (`max_depth = 2`, `n_estimators = 60`), reduciendo el `Brier Score` medio en validación cruzada a `0,4401 ± 0,2192` (`-0,0648`, `-12,8 %`), con `ROC-AUC = 0,6897 ± 0,1677` y `PR-AUC = 0,6764 ± 0,2053`.
2. **Desempeño probabilístico en el conjunto de prueba (*hold-out*):** Tal como se sintetiza en la Tabla 1, la optimización con Optuna sobre `XGBoost Calibrado` redujo el `Brier Score` en prueba (`n = 432`) de `0,1878` a `0,1768` (`Δ = -0,0110`, `-5,86 %`, IC 95 % *bootstrap* `[-0,0172, -0,0053]`, prueba de Wilcoxon pareada `p = 0,0032`) y elevó el `ROC-AUC` de `0,7123` a `0,7221`. De manera aún más pronunciada, la incorporación de parada temprana (*early stopping*) sobre `X_val_seq` en `BioclimaticLSTM` (`best_epoch = 4 / 12`, `val_loss = 0,48657`) corrigió el sobreajuste de las `25` épocas fijas, disminuyendo el `Brier Score` (`n = 408` secuencias) de `0,2649` a `0,1724` en salida cruda (`-34,92 %`) y a **`0,1661`** tras la **calibración isotónica** en validación (`Δ = -0,0988`, `-37,30 %`, IC 95 % `[-0,1300, -0,0691]`, Wilcoxon `p = 0,0174`), incrementando paralelamente el `ROC-AUC` de `0,6656` a **`0,7442`** (`+0,0787`, IC 95 % `[+0,0396, +0,1213]`) y el `F1-Score` de `0,6629` a `0,6871`.

**Tabla 1**  
*Comparativa de métricas de riesgo fitopatológico en el conjunto de prueba: línea base (`--modo tesis`) frente a extensiones (`--modo mejorado`)*

| Modelo / Variante | ROC-AUC | PR-AUC | Brier Score | F1-Score | $\Delta$ Brier vs. Tesis | Evidencia Estadística |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `XGBoost Calibrado` — Modo Tesis | `0,7123` | `0,7641` | `0,1878` | `0,6497` | Línea base | — |
| `XGBoost Calibrado` — Modo Mejorado (`Optuna + TimeSeriesSplit`) | `0,7221` | `0,7424` | `0,1768` | `0,6458` | `-0,0110` (`-5,86 %`) | IC 95 % `[-0,0172, -0,0053]`, Wilcoxon `p = 0,0032` |
| `Bioclimatic LSTM` — Modo Tesis (`25` épocas fijas) | `0,6656` | `0,7931` | `0,2649` | `0,6629` | Línea base | — |
| `Bioclimatic LSTM` — *Early Stopping* crudo (`época 4/12`) | `0,6631` | `0,7931` | `0,1724` | `0,6871` | `-0,0925` (`-34,92 %`) | IC 95 % `[-0,1163, -0,0694]`, `p < 0,001` |
| `Bioclimatic LSTM` — *Early Stopping* + Calibración Isotónica | `0,7442` | `0,7897` | `0,1661` | `0,6871` | `-0,0988` (`-37,30 %`) | IC 95 % `[-0,1300, -0,0691]`, Wilcoxon `p = 0,0174` |

*Nota.* Fuente: `mejoras/comparativas/comparativa_entrenamiento_ia.md` y `mejoras/benchmarks/bench_fase2_trainer.json`.

Complementariamente, la exportación reproducible del paquete `xgb_riesgo_mejorado.pkl` y su activación optativa en `SupervisorWorker` (`WORKER_USE_XGBOOST=true`) permiten reemplazar gradualmente la heurística estática por inferencia calibrada y valores SHAP reales (Lundberg & Lee, 2017). En el ámbito visual, la auditoría perceptual `dHash` (`64` bits) verificó `0` duplicados exactos entre particiones, pero detectó `2` pares cuasi-duplicados entre `train` y `val` en `PlantDoc` (distancia Hamming `0` y `2`) y `1` par en `PlantVillage` (distancia `4`), además de razones de desbalanceo de `6,604 : 1` y `1,413 : 1`, por lo que se recomienda incorporar filtrado perceptual `dHash` y ponderación inversa de clases (`scripts/mejora_entrenamiento_vision.py`) en todo nuevo levantamiento de imágenes.

---

## 4. Almacenamiento Columnar Parquet ZSTD y Concurrencia SQLite WAL

Para escalar el sistema desde un invernadero prototipo (`1x`, `2.160` filas) hacia redes multi-invernadero o registros históricos de múltiples campañas agrícolas, las pruebas de almacenamiento y concurrencia documentadas en `comparativa_datos_sqlite.md` (`bench_fase2_datos.json`) sustentan dos recomendaciones estructurales:

1. **Adopción de Apache Parquet con compresión ZSTD y lectura *out-of-core* (`scripts/pipeline_datos.py`):** En escala `1x` (`2.160 × 16`), la generación en CSV mantiene coincidencia bit a bit con el archivo congelado (`SHA-256 = 2688aaef075771a8b4a0fa1ce2e07a222a92c6573f07b5706b64883e542b2b45`). Al escalar hasta `500x` (`500` nodos, `1.080.000` registros), Parquet ZSTD reduce el tamaño en disco en `6,77×` respecto a CSV (`17,32 MiB` frente a `117,31 MiB`, y `19,28 MiB` en Snappy) y acelera la escritura en `3,56×` (`1,7158 s` frente a `6,1097 s`). En lectura y agregación, la proyección de columnas (`parquet_pruned`) opera `4,30×` más rápido que `csv_full` (`0,2811 s` vs. `1,2087 s`), mientras que el procesamiento por lotes (`parquet_chunked`, `chunk_size = 25.000`) mantiene un pico de memoria *heap* (`tracemalloc`) constante de `1,71–1,73 MB` desde `10x` hasta `500x` (`1,727 MB` vs. `187,788 MB` en `csv_full`, reducción de `108,7×`), haciendo viable el análisis histórico masivo en hardware limitado. Adicionalmente, la verificación automática antifuga (`verificar_fuga_temporal`) audita `1.080.000` filas en `1,2287 s`.
2. **Endurecimiento de SQLite WAL bajo concurrencia multi-proceso:** En una prueba de estrés de `12` procesos simultáneos (`8` escritores × `30` inserciones en `auditoria_control_pid` + `4` lectores × `40` consultas = `400` operaciones), la base SQLite sin tiempo de espera configurado produjo un `67,00 %` de fallos `database is locked` en modo `DELETE` (`92,50 %` en escrituras, `49,57 ops/s`) y un `21,00 %` aun activando `WAL` sin `busy_timeout` (`33,75 %` en escrituras, `96,47 ops/s`). Al configurar explícitamente en `DatabaseService` (`server/app/services/database.py`) `PRAGMA journal_mode = WAL`, `PRAGMA busy_timeout = 5000`, `PRAGMA synchronous = NORMAL`, `PRAGMA foreign_keys = ON` y `timeout = 20,0 s`, la tasa de errores descendió a **`0,00 %` (`400/400` operaciones exitosas)** y el *throughput* se elevó a `105,68 ops/s` (`p50 = 4,59 ms`, `p95 = 15,18 ms`, `p99 = 26,08 ms`). Para despliegues comerciales distribuidos con decenas de nodos simultáneos, se recomienda evaluar como paso ulterior la migración de la capa relacional hacia PostgreSQL.

---

## 5. Endurecimiento DevSecOps, Operación Unificada y Validación Física en Invernadero (La Paz)

### 5.1 Mejoras de Seguridad, Contenedores, CLI y Aseguramiento de Calidad

La auditoría técnica (`01_diagnostico.md`) identificó riesgos operativos críticos en el código base, entre ellos la presencia de credenciales en el repositorio (`config/mosquitto/passwd`), vulnerabilidad potencial de inclusión de archivos locales (LFI) en `/api/v1/telegram/notificar`, ausencia de límites de carga de imágenes y de validación de ganancias PID, condición de carrera en `SupervisorWorker`, desalineación de tópicos MQTT respecto al firmware congelado, y fallos de construcción en `server/Dockerfile`. Las extensiones implementadas resuelven estos hallazgos sin alterar los contratos de la tesis:

- **Endurecimiento DevSecOps, Docker y Mosquitto:** Se corrigieron `server/Dockerfile` (usuario no-root `appuser`, exclusión de bases de datos embebidas, `HEALTHCHECK`), `.dockerignore`, y `docker-compose.yml` (límites de CPU/RAM y comprobaciones de salud). Las credenciales del *broker* Mosquitto `2.0.18` se excluyeron del control de versiones mediante `.gitignore` y plantilla `passwd.example`, generándose localmente con hash PBKDF2-SHA512 (`$7$101$`, permisos `0600`) desde `.env`. En FastAPI y Django se añadieron protección anti-LFI (`403 Forbidden`), validación de *magic bytes* (`400`) y tamaño `MAX_UPLOAD_MB` (`413`), rechazo de ganancias PID negativas o no finitas (`400`), autenticación optativa `API_AUTH_TOKEN` (`401`/`200`), sincronización mediante `threading.Lock` en `SupervisorWorker` (`0` errores bajo `5.000` mensajes en carga `10x`, `49.274,4 eval/s`), corrección de *callback* `paho-mqtt` v2 en `simulador_esp32_mqtt.py` y puente MQTT optativo (`MQTT_COMPAT_ESP32_LEGACY`) hacia los tópicos del firmware congelado.
- **CLI operativa y suite de aseguramiento de calidad (`tests/`):** Se consolidó la operación en `scripts/cli.py` (`8` subcomandos: `status`, `verify-tesis`, `tesis-fase5`, `mejorado-fase5`, `bench-onnx`, `pipeline`, `gen-passwd` y `dashboard-mejoras`) junto con el panel HTML5 autocontenido `scripts/dashboard_mejoras.py` (`2.521.570 bytes`). La suite automatizada en `tests/` se amplió de `117` a **`141` pruebas aprobadas** (`16` archivos, `+24` pruebas nuevas), elevando la cobertura de código en `server/` y `scripts/` de `29,06 %` a **`59,97 %`** (`68,04 %` en `server/` y `57,64 %` en `scripts/`), con `0` errores críticos `flake8`, `0` funciones con complejidad ciclomática `C901 > 15` en módulos nuevos o refactorizados y `0` hallazgos de severidad alta en `bandit` sobre `9.874` líneas analizadas (`comparativa_calidad_ci.md`).

### 5.2 Próximos Pasos de Validación en Invernadero Físico en La Paz

Para completar la transición del prototipo validado en simulación y laboratorio hacia la operación agrícola continua en el emplazamiento experimental de la Universidad Salesiana de Bolivia, Zona Achachicala, La Paz (**`16°31'20.1"S, 68°07'25.6"W`**, `3.600–3.650 m s. n. m.`, presión barométrica media `~67,5 kPa`), se establecen cuatro pasos prioritarios:

1. **Calibración metrológica y curva gravimétrica de sustrato:** Contrastar los sensores `SHT31` y `DS18B20` frente a un termohigrómetro patrón certificado (cuantificando `RMSE` y sesgo real) y ejecutar el protocolo de secado gravimétrico en estufa a $105\,^\circ\text{C}$ (Anexo B de `anexos_instrumentos.md`) para construir la curva empírica entre cuentas `ADC` y humedad volumétrica (`% VWC`) del sustrato local, sustituyendo las constantes preliminares del firmware (`ADC_SUELO_AIRE_SECO = 3100`, `ADC_SUELO_AGUA_SAT = 1450`).
2. **Reidentificación térmica FOPDT y ejecución presencial del protocolo `E1–E8` (`572,0 h`):** Realizar el ensayo físico de respuesta al escalón (`E2`) dentro de la cubierta instalada en La Paz bajo las prescripciones de seguridad eléctrica NB 777 (IBNORCA, 2015/2024), reidentificando los parámetros reales $(K, \tau, \theta)$ respecto a la referencia de simulación ($K = 0{,}1639\,^\circ\text{C}/\%$, $\tau = 242{,}96\text{ s}$, $\theta = 33{,}33\text{ s}$) para reajustar las ganancias PID Optuna sobre variedades locales de papa (p. ej., *Huaycha* y *Desirée*) durante el ciclo experimental de `572,0` horas acumuladas (`E1` a `E8`).
3. **Levantamiento de conjunto de datos local y reentrenamiento con plagas reales:** Capturar imágenes estandarizadas in situ de follaje con lesiones incipientes ($\le 5\,\%$ de área foliar afectada, anotadas por especialista agrónomo para habilitar el cálculo real de severidad) y de trampas cromáticas amarillas ($15 \times 20\text{ cm}$) con especímenes reales de las clases entomológicas pendientes en el dominio cerrado `CLASES_PAPA` (`mosca_minadora` [*Liriomyza huidobrensis*], `pulgon` [*Myzus persicae*] y `polilla_papa` [*Phthorimaea operculella*], además de *Bemisia tabaci*). Los nuevos conjuntos deberán someterse al protocolo de control perceptual anti-fuga (`SHA-256` + `dHash`) y exportarse al formato ONNX validado.
4. **Actualizaciones inalámbricas (*OTA*) e inferencia *edge* dedicada:** Una vez concluida la etapa de evaluación de la tesis, incorporar actualizaciones *Over-The-Air* (OTA) en el firmware del ESP32 para el ajuste remoto de parámetros de calibración, consolidar la aplicación web progresiva (PWA) para operación en campo con conectividad intermitente y evaluar aceleración de visión en hardware embebido dedicado.

---

## Referencias

Akiba, T., Sano, S., Yanase, T., Ohta, T., & Koyama, M. (2019). Optuna: A next-generation hyperparameter optimization framework. En *Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining* (pp. 2623–2631). ACM. https://doi.org/10.1145/3292500.3330701

Akyon, F. C., Altinuc, S. O., & Temizel, A. (2022). Slicing aided hyper inference and fine-tuning for small object detection. En *2022 IEEE International Conference on Image Processing (ICIP)* (pp. 966–970). IEEE. https://doi.org/10.1109/ICIP46576.2022.9897990

Andrade-Piedra, J. L., Hijmans, R. J., Forbes, G. A., Fry, W. E., & Nelson, R. J. (2005). Simulation of potato late blight in the Andes. I: Modification and parameterization of the LATEBLIGHT model. *Phytopathology*, *95*(10), 1191–1199. https://doi.org/10.1094/PHYTO-95-1191

Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. En *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 785–794). ACM. https://doi.org/10.1145/2939672.2939785

Docker Inc. (2026). *Docker Compose documentation*. https://docs.docker.com/compose/

Eclipse Foundation. (2026). *Eclipse Mosquitto documentation*. https://mosquitto.org/documentation/

Instituto Boliviano de Normalización y Calidad [IBNORCA]. (2015/2024). *Norma Boliviana NB 777: Diseño y construcción de instalaciones eléctricas interiores en baja tensión*. IBNORCA. https://www.ibnorca.org/

Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. En *Advances in Neural Information Processing Systems* (Vol. 30, pp. 4765–4774). https://doi.org/10.48550/arXiv.1705.07874

Mohanty, S. P., Hughes, D. P., & Salathé, M. (2016). Using deep learning for image-based plant disease detection. *Frontiers in Plant Science*, *7*, 1419. https://doi.org/10.3389/fpls.2016.01419

OASIS. (2014). *MQTT Version 3.1.1* [OASIS Standard]. https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html

ONNX Runtime Developers. (2026). *ONNX Runtime documentation*. https://onnxruntime.ai/docs/

Padilla, R., Netto, S. L., & da Silva, E. A. B. (2020). A survey on performance metrics for object-detection algorithms. En *2020 International Conference on Systems, Signals and Image Processing (IWSSIP)* (pp. 237–242). IEEE. https://doi.org/10.1109/IWSSIP48289.2020.9145130

scikit-learn Developers. (2026). *Probability calibration — scikit-learn user guide*. https://scikit-learn.org/stable/modules/calibration.html

Singh, D., Jain, N., Jain, P., Kayal, P., Kumawat, S., & Batra, N. (2020). PlantDoc: A dataset for visual plant disease detection. En *Proceedings of the 7th ACM IKDD CoDS and 25th COMAD* (pp. 249–253). ACM. https://doi.org/10.1145/3371158.3371196

Skogestad, S. (2003). Simple analytic rules for model reduction and PID controller tuning. *Journal of Process Control*, *13*(4), 291–309. https://doi.org/10.1016/S0959-1524(02)00062-8

SQLite Consortium. (2026). *Write-Ahead Logging (WAL) — SQLite documentation*. https://www.sqlite.org/wal.html

Ultralytics. (2026). *Ultralytics YOLO26 & YOLO11 documentation: Unified end-to-end vision models and SAHI integration*. https://docs.ultralytics.com/

van Straten, G., van Willigenburg, G., van Henten, E., & van Ooteghem, R. (2011). *Optimal control of greenhouse cultivation*. CRC Press. https://doi.org/10.1201/b10321

Verein Deutscher Ingenieure [VDI/VDE]. (2021). *VDI/VDE 2206: Development of mechatronic and cyber-physical systems*. VDI-Gesellschaft Produkt- und Prozessgestaltung. https://www.vdi.de/
