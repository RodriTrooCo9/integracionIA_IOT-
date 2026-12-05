# Inventario de evidencias para el Capítulo III

Auditoría: 4 de diciembre de 2026. Alcance: inspección del repositorio y consultas de solo lectura de la base de datos. No se levantaron servicios, no se conectó un broker, no se instalaron dependencias y no se modificó código del prototipo. Las pruebas usaron la base temporal y los reemplazos de servicios externos de `tests/conftest.py`.

## Clasificación y límites

| Categoría | Evidencias localizadas | Alcance acreditado |
| --- | --- | --- |
| Diseño y protocolo | `docs/protocolo_captura_y_etiquetado.md`; `data/data.yaml`; documentos de los capítulos I y II; plan `docs/superpowers/plans/2026-12-04-capitulo-3.md` | Propuestas, clases y procedimientos declarados. No equivalen a ejecución física ni aprobación académica. |
| Implementación | `firmware/esp32_control/src/`; `firmware/esp32_control/include/config_invernadero.h`; `server/app/`; `web/`; manifiestos y composición de servicios | Código disponible y configuración examinada. No acredita montaje, calibración ni funcionamiento continuo del invernadero. |
| Pruebas de software ejecutadas | `tests/test_mqtt_and_fusion.py`; `tests/test_audit_regressions.py`; aislamiento en `tests/conftest.py` | Ejecución de esta auditoría: 32 aprobadas, 1 omitida, 1162 advertencias. No constituye ensayo agronómico ni evaluación del modelo con imágenes reales. |
| Simulación, demostración o datos externos | Notebooks de identificación térmica y riesgo; gráficos en `thesis/figuras/`; `scripts/seed_experiments.py`; `tabla_comparativa_controladores.csv` | Gráficos y datos de demostración/simulación. La tabla comparativa no tiene una campaña física trazable acreditada en esta auditoría. |
| Ensayo físico ejecutado | No se localizaron registros locales de medición, certificados de calibración, bitácoras ni fotografías del montaje verificables | Pendiente de demostración. No se afirma inexistencia fuera del alcance inspeccionado. |

## Documentos y estado académico

El perfil de tesis como documento separado no se identificó mediante búsqueda por nombre en el repositorio y hasta tres niveles de Descargas. No se atribuye aprobación al Capítulo I: el usuario confirmó que ninguna versión tiene aprobación documentada. Se utiliza provisionalmente la revisión más reciente y sus tres ejes de evaluación. Lugar, periodo, plantas, variedad, responsables, autorización institucional y campaña de campo permanecen pendientes. Los archivos de capítulos constituyen borradores académicos, no actas de aprobación.

## Hardware declarado

Fuente: `firmware/esp32_control/include/config_invernadero.h` y `firmware/esp32_control/platformio.ini`.

| Material | Declaración comprobada | Estado |
| --- | --- | --- |
| Controlador | ESP32; placa `esp32dev`; comentario DevKit V1 de 30 pines | Implementación declarada; unidad física y revisión pendientes |
| Ambiente | SHT31: temperatura del aire y humedad relativa | Lectura prevista en firmware; calibración y unidad instalada pendientes |
| Sustrato | DS18B20 y sensor capacitivo de humedad v1.2 | Constantes de ADC 3100/1450; no certifican calibración ni contenido volumétrico |
| Luz y nivel | BH1750 y flotador digital | Instrumentación complementaria declarada |
| Actuadores | Calefactor mediante SSR, extractor PWM, humidificador y bomba mediante relé | Cableado, potencia, tensión efectiva y seguridad no acreditados |
| Imagen | Protocolo propone cámara USB 1080p/2MP y alternativa ESP32-CAM OV2640 | Alternativas propuestas; no hay identificación de cámara instalada |
| Equipo de cómputo | Entorno local para auditoría | Especificación del equipo definitivo de evaluación pendiente |

El periodo PID de 100 ms, telemetría de 1000 ms, consigna de 20 °C y humedad de 75 % son valores de configuración. No se presentan como frecuencia efectiva, consigna agronómicamente validada ni desempeño medido.

## Versiones declaradas y entorno inspeccionado

| Componente | Manifiesto | Versión observada en entorno de auditoría |
| --- | --- | --- |
| Python | Imagen `python:3.11-slim`; comentario 3.11/3.12 | 3.15.2; discrepancia a resolver antes de reproducir |
| Django | ≥5.2,<5.3 | 5.2.20 |
| FastAPI / Pydantic | 0.110.0 / 2.6.4 | 0.165.1 / 2.14.4 |
| NumPy / SciPy / control | 1.26.4 / 1.12.0 / 0.10.1 | 2.5.5 / 1.18.1 / 0.10.2 |
| paho-mqtt / influxdb-client / aiosqlite | 2.1.0 / 1.41.0 / 0.20.0 | Coinciden |
| Uvicorn | 0.28.0 | 0.28.0 |
| OpenCV headless / Pillow | 4.10.0.84 / ≥10.3,<13 | 5.1.0.95 / 13.0.0; Pillow fuera del rango |
| pytest / pytest-asyncio | 8.1.1 / 0.23.6 | pytest 8.1.1; plugin participa en ejecución |
| Ultralytics / SAHI | ≥8.3,<9 / ≥0.11,<0.12, opcionales | No instalados |
| Espressif32 | 6.6.0 | Declaración, no compilación verificada |
| ArduinoJson / PubSubClient | 7.0.4 / 2.8 | Declaración |
| OneWire / DallasTemperature / BH1750 | 2.3.8 / 3.11.0 / 1.3.0 | Declaración |
| SHT31 | revisión Git `e5361f60e3f4ea31a7357055f92dee277f3b689f` | Declaración |
| Mosquitto / InfluxDB / Telegraf / Grafana | 2.0.18 / 2.7.5-alpine / 1.30.0-alpine / 10.4.1 | Etiquetas declaradas; no servicios ejecutados |

Fuentes: `requirements.txt`, `server/requirements.txt`, `server/requirements-vision.txt`, `firmware/esp32_control/platformio.ini`, `docker-compose.yml`, `server/Dockerfile`; comprobación de metadatos con `importlib.metadata` del intérprete `.venv/bin/python`. Las etiquetas no son digest inmutable.

## Visión y datos

`data/data.yaml` declara seis clases: tizón tardío, tizón temprano, hoja sana, mosca minadora, pulgón y polilla de la papa. Su ruta raíz apunta a otra máquina y no acredita disponibilidad del conjunto. `data/raw/`, `data/processed/`, `data/synthetic/` y `data/models/` contienen marcadores vacíos. No se encontraron pesos `.pt` o `.onnx`. La ruta de modelo predeterminada `data/models/yolo11n_papa.pt` no existe. `server/app/services/vision_service.py` permite demostración identificada como simulada y rechaza inferencia real sin pesos. No hay métricas verificadas de un modelo entrenado y evaluado con referencia independiente.

La consulta SQLite de solo lectura mostró 0 filas en `nodos_sensores`, `detecciones_vision`, `eventos_alarmas`, `auditoria_control_pid` y `control_publicado`; 8 filas en `experimentos_ensayos`. Estas últimas proceden de E1–E8 de `scripts/seed_experiments.py`, cuyo mensaje las identifica como demostrativas y que registra marcas `demo:E1`, etc. Las fechas internas de esos ejemplos no prueban una campaña. No se inspeccionaron ni publicaron secretos.

`notebooks/01_identificacion_pid_fopdt.ipynb` genera datos térmicos sintéticos si falta la entrada. `notebooks/04_modelo_riesgo_fusion_decision.ipynb` reconoce datos agroclimáticos sintéticos ante ausencia de campaña física. El supervisor `server/app/worker.py` combina reglas ponderadas; su presencia no prueba despliegue de un clasificador XGBoost entrenado.

## Inventario visual

Se identificaron 12 gráficos en `thesis/figuras/`: `fig_simulacion_fusion_lazo_externo.png`, `fig_shap_importancia_bioclimatica.png`, `fig_sahi_mejora_objetos_pequenos.png`, `fig_optuna_convergencia.png`, `fig_matriz_confusion_vision.png`, `fig_latencia_vs_map_cpu.png`, `fig_fopdt_ajuste_escalon.png`, `fig_curvas_calibracion_probabilidad.png`, `fig_comparativa_sintonias_pid.png`, `fig_comparativa_onoff_vs_pid.png`, `fig_comparativa_map_modelos.png` y `fig_blightmanager_vs_ml_roc.png`. Son gráficos de demostración o simulación; no fotografías locales ni evidencia de campaña. Los gráficos homónimos en la raíz y la tabla comparativa requieren conservación de su origen computacional; no se insertan como resultados locales. Las figuras de `docs/capitulo-2/assets/` son esquemas explicativos, no ensayos. La búsqueda de imágenes JPEG fuera de dependencias y Git no encontró fotografías.

## Prueba ejecutada y límites

Comando del 4 de diciembre de 2026: `.venv/bin/python -m pytest -q tests/test_mqtt_and_fusion.py tests/test_audit_regressions.py`.

Resultado: **32 passed, 1 skipped, 1162 warnings in 0.92s**, código de salida 0. La prueba omitida requiere `g++`, ausente del entorno; no se compiló firmware. Advertencias: deprecaciones de asyncio/cliente de pruebas y conexión SQLite no cerrada. La sesión usa un directorio temporal y reemplaza inicio/publicación MQTT, visión y Telegram. No se comprobó integración con broker real. Python del sistema no dispone de pytest; se utilizó el entorno virtual existente, sin instalar paquetes. Las diferencias con los manifiestos impiden equiparar esta ejecución con el entorno objetivo declarado.

## Brechas para cerrar antes del ensayo

[DATO PENDIENTE DE VERIFICACIÓN: perfil aprobado, sitio y periodo — perfil y autorización].

[DATO PENDIENTE DE VERIFICACIÓN: inventario físico, potencia de actuadores, protecciones y seguridad — inspección y fichas de equipos].

[DATO PENDIENTE DE VERIFICACIÓN: instrumentos patrón y calibración — certificados y bitácora].

[DATO PENDIENTE DE VERIFICACIÓN: cámara, CPU, memoria, red, sistema operativo y versiones definitivas — ficha de banco de pruebas].

[DATO PENDIENTE DE VERIFICACIÓN: imágenes originales, derechos, identificadores, particiones, referencia independiente y pesos — manifiesto del conjunto y evaluación].

[DATO PENDIENTE DE VERIFICACIÓN: comparador térmico, ventanas, orden, estabilización y replicación — protocolo de ensayo].
