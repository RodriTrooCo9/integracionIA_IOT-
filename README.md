# Prototipo integrado IoT–PID–IA para papa bajo invernadero

Tesis de investigación sobre regulación microclimática y vigilancia visual de papa Waycha en la Universidad Salesiana de Bolivia, campus Achachicala, La Paz.

La investigación contempla seis meses de trabajo y dos módulos equivalentes con seis plantas cada uno. El ensayo térmico previsto compara manejo manual y PID frente a una referencia común. La rama de IA registra detecciones, puntajes o alertas en modo observacional, sin modificar consignas o actuaciones ni orientar al operador durante los bloques. El supervisor que adapta consignas queda como extensión fuera del ensayo. El repositorio contiene código, simulaciones y demostraciones. La evaluación de campo está pendiente de acreditación. [Estado de la investigación y procedencia de los artefactos](docs/estado_investigacion_y_evidencia.md).

## Arquitectura del repositorio

- **ESP32**. Lee temperatura y humedad relativa del aire (SHT31), temperatura de suelo (DS18B20), índice capacitivo relativo del sustrato e iluminancia en lux (BH1750). Calcula VPD y punto de rocío. El CO₂ es opcional y el firmware auditado no lo publica.
- **Control local**. Aplica PID de temperatura con rango dividido para calefacción y extracción, a una frecuencia nominal de 10 Hz. La humidificación se gobierna por histéresis, con flotador e interbloqueos. La salida de riego queda apagada en el firmware.
- **Adquisición IoT**. Mosquitto recibe telemetría MQTT y Telegraf la transfiere a InfluxDB. Grafana consulta las series registradas. SQLite conserva eventos de visión, alarmas, órdenes publicadas y registros de ensayos.
- **Visión**. FastAPI y Django comparten un servicio de detección YOLO con SAHI opcional. Requiere pesos propios compatibles con las seis clases legadas. La cobertura de cajas de lesiones se calcula sobre la imagen y se informa como aproximación geométrica. Las dos clases foliares propuestas para el estudio se documentan en el [protocolo de captura y etiquetado](docs/protocolo_captura_y_etiquetado.md).
- **Supervisión**. El servicio `inference_worker` combina reglas climáticas, visión vigente y una tendencia de humedad. Puede publicar órdenes de control. La demostración de visión se identifica como simulada y se excluye de sus entradas. [Contrato MQTT y separación operativa](docs/especificacion_iot_protocolos.md).

## Puesta en marcha para desarrollo

Usa Python 3.11/3.12 y Docker Compose. En un entorno virtual instala las dependencias, prepara `.env` a partir de la plantilla y configura las credenciales para tu entorno.

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
make init-db
.venv/bin/python web/manage.py createsuperuser
```

La inicialización de desarrollo añade filas de demostración E1–E8. Mantén una base separada para los registros de campo. Levanta la infraestructura básica con el siguiente comando. Mosquitto usa `1883` (WebSocket en `9001`), InfluxDB usa `8086` y Grafana usa `3000`.

```bash
docker compose up -d mosquitto influxdb telegraf grafana
docker compose ps
```

Para el panel de desarrollo ejecuta `make server` y usa una cuenta de operador para enviar órdenes. Las escrituras de FastAPI requieren una clave configurada y la cabecera `X-API-Key`. Para probar el flujo MQTT en un entorno de desarrollo aislado usa `make simulator`, que publica telemetría sintética. El gemelo mostrado por Django es una simulación por proceso. [Auditoría técnica histórica](docs/correcciones_auditoria_2026-10-28.md).

### Configuración del ensayo observacional

La orden `docker compose up -d` sin lista de servicios también inicia el supervisor que puede enviar consignas. Para usar la infraestructura de ensayo, detén `inference_worker` si existe y levanta explícitamente los servicios requeridos. La ruta de inferencia de FastAPI permite registrar detecciones con el supervisor de control detenido. Verifica que ninguna otra instancia del worker publique órdenes en el broker del ensayo. La unidad de arranque `config/systemd/iot-invernadero.service` inicia toda la pila y queda fuera de esta configuración. Deja sin configurar Telegram en los servicios de ensayo y reserva el acceso a resultados de IA para la revisión posterior. La referencia térmica y sus cambios autorizados se documentan en el protocolo del ensayo.

```bash
docker compose stop inference_worker
docker compose up -d mosquitto influxdb telegraf grafana fastapi_server
docker compose ps
```

Para habilitar inferencia real instala las dependencias de `server/requirements-vision.txt` en el entorno que ejecutará el servicio o ejecuta `docker compose build --build-arg INSTALL_VISION=true fastapi_server` para el contenedor. Proporciona pesos compatibles en la ruta configurada. Sin pesos válidos, la inferencia real no está disponible. `VISION_DEMO_MODE=true` permite visualizar la heurística de demostración.

## Directorios y datos

| Directorio | Contenido |
| --- | --- |
| `config/` | Configuración para Mosquitto, Telegraf, Grafana y el servicio de arranque. |
| `firmware/` | Firmware PlatformIO, definición ESPHome y configuración de simulación. |
| `server/` y `web/` | FastAPI, worker, servicios compartidos y panel Django. |
| `scripts/` y `notebooks/` | Inicialización, simulación, curaduría y ejemplos de análisis. |
| `data/` | Rutas locales para datos, modelos y SQLite. El checkout no incluye imágenes de campo, pesos entrenados ni datos sintéticos de las fases. |
| `experiments/` | Protocolos E1–E3 y alcance de la evaluación visual pendiente. |
| `thesis/` | Material de redacción y figuras de simulación o demostración identificadas. |

El repositorio se distribuye bajo licencia MIT. Para la memoria y sus fuentes consulta [el directorio de tesis](thesis/).
