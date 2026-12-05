# Prototipo Integrado IoT–PID–IA para Papa bajo Invernadero (La Paz, Bolivia)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11/3.12](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue.svg)](https://www.python.org/downloads/)
[![Docker Compose](https://img.shields.io/badge/docker--compose-v2+-blue)](https://docs.docker.com/compose/)
[![PlatformIO](https://img.shields.io/badge/PlatformIO-ESP32-orange)](https://platformio.org/)

Repositorio oficial del proyecto de grado / tesis:  
**"Prototipo de Sistema Integrado IoT–PID–Inteligencia Artificial para la Regulación Microclimática y Detección Temprana de Plagas en el Cultivo de Papa bajo Invernadero"**  
*Contexto agronómico y geográfico:* Departamento de La Paz, Bolivia (altitud ~3600 msnm, clima frío nocturno, alta amplitud térmica y radiación solar diurna).

**Autor:** [RodriTrooCo9](https://github.com/RodriTrooCo9) · **Repositorio:** [integracionIA_IOT-](https://github.com/RodriTrooCo9/integracionIA_IOT-)

---

## Índice

- [Contenido de la demostración](#contenido-de-la-demostración)
- [Ejecutar la demostración](#ejecutar-la-demostración)
- [Evaluación futura y limitaciones](#evaluación-futura-y-limitaciones)
- [Arranque rápido y comandos](#3-corridas-del-proyecto)
- [Servicios](#servicios)
- [Ver infraestructura](#ver-infraestructura)
- [Notebooks y métricas por dataset](notebooks/README.md#métricas-por-dataset)
- [Arquitectura](#1-arquitectura-general-del-sistema)
- [Tópicos MQTT](#4-tópicos-mqtt-y-esquemas-de-datos)

## Contenido de la demostración

**Problema.** En los invernaderos de papa del altiplano de La Paz, las heladas y la humedad elevada dificultan mantener un microclima estable. Cuando las lecturas, la regulación y la inspección de plagas se realizan por separado, al operador le cuesta relacionar una perturbación con la respuesta del sistema.

**Objetivo general.** Desarrollar un prototipo integrado de Internet de las cosas (IoT), control proporcional–integral–derivativo (PID) e inteligencia artificial (IA) para regular el microclima y apoyar la detección temprana de plagas en el cultivo de papa bajo invernadero.

**Beneficiarios previstos.** Productores de papa bajo invernadero y técnicos responsables del monitoreo, el control ambiental y la inspección fitosanitaria.

**Idea de solución.** El operador consulta el microclima en un panel, observa la respuesta del controlador y revisa las detecciones de visión para orientar una inspección. El gemelo digital permite ensayar este recorrido con perturbaciones simuladas antes de conectarlo al equipo físico.

### Pantallas y componentes

| Componente | Entrada e interacción | Salida prevista |
| --- | --- | --- |
| Inicio y gemelo digital (`/`, `/gemelo-digital/`) | El operador selecciona una perturbación y consulta las lecturas. | Temperatura, humedad y respuesta simulada de los actuadores. |
| Control PID (`/control-pid/`) | El operador consulta consignas y ganancias del controlador. | Variables de control e historial de ajustes. |
| Visión (`/vision/`) | El operador carga una imagen de follaje o de una trampa. | Con un modelo habilitado, el sistema muestra las detecciones y las incorpora al historial. |
| Nodo ESP32, API y servicios | El ESP32 adquiere lecturas. MQTT conecta el nodo y el servidor. FastAPI atiende visión y control. | Telemetría para seguimiento, decisiones del supervisor y consignas dirigidas al nodo. |

**Tecnologías.** Python, Django y SQLite para la demostración local. El prototipo integrado también utiliza ESP32 con C++ y PlatformIO, FastAPI, MQTT con Mosquitto, InfluxDB y Grafana, y modelos de visión YOLO con SAHI.

### Ejecutar la demostración

Usa Python 3.11 o 3.12 y ejecuta en una terminal Bash. Para el recorrido de helada basta el panel local con SQLite.

```bash
git clone https://github.com/RodriTrooCo9/integracionIA_IOT-.git
cd integracionIA_IOT-
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/init_db.py
python web/manage.py migrate --run-syncdb --noinput
python web/manage.py createsuperuser
MQTT_BROKER_HOST=127.0.0.1 MQTT_BROKER_PORT=1 python web/manage.py runserver 127.0.0.1:8080 --noreload
```

### Escenario de uso: helada nocturna

1. Abre [Gemelo digital](http://127.0.0.1:8080/gemelo-digital/) e inicia sesión con el usuario recién creado. Observa el estado **Normal**.
2. Selecciona **Helada nocturna**. Esa es la entrada del escenario. Espera al siguiente refresco de la pantalla.
3. Comprueba que el modo activo cambie a **Helada nocturna** y la temperatura exterior simulada marque **−2,5 °C**. Observa la evolución de la temperatura interior y el porcentaje del calefactor. El control simulado solicita calefacción cuando la evolución térmica lo requiere.
4. Selecciona **Normal** para cerrar el recorrido.

### Evaluación futura y limitaciones

| Aspecto | Criterio de evaluación futura |
| --- | --- |
| Regulación microclimática | Comparar PID y control por encendido/apagado con perturbaciones equivalentes. Registrar error térmico acumulado, sobreimpulso y tiempo de estabilización. |
| Detección | Contrastar las predicciones con imágenes locales anotadas. Medir precisión, sensibilidad y latencia por clase. |
| Telemetría y actuación | Medir entrega y latencia de los mensajes y verificar la aplicación de consignas con registros del ESP32 y observación del actuador. |
| Operación del panel | Observar si los usuarios completan el escenario, interpretan la respuesta y reconocen qué lecturas proceden de simulación. |

La helada y la respuesta térmica del recorrido son simuladas. La visión con inferencia requiere pesos compatibles. La estabilidad del control, la calidad de detección en campo y la actuación del hardware requieren ensayos locales. Las métricas guardadas de entrenamiento están disponibles en el [README de notebooks](notebooks/README.md#métricas-por-dataset).

## Correcciones de seguridad y funcionamiento

Consulta [los cambios de la auditoría](docs/correcciones_auditoria_2026-10-28.md) antes de operar el equipo. El panel exige inicio de sesión para enviar órdenes y FastAPI exige `X-API-Key`. Las gráficas Django son una simulación identificada; la inferencia demostrativa nunca acciona el supervisor. Sin pesos propios, la inferencia real queda deshabilitada.


## 1. Arquitectura General del Sistema

El sistema implementa una arquitectura en cascada desacoplada:
1. **Lazo Rápido Local (ESP32):** Ejecuta control PID continuo a 10 Hz para temperatura y humedad con modulación por ancho de pulso proporcional a tiempo (SSR) y PWM (extractores). Si se interrumpe la red o el servidor central, el nodo sigue operando en modo autónomo.
2. **Lazo de Supervisión (Servidor IoT / Docker):** Ingesta datos mediante Mosquitto y Telegraf hacia InfluxDB v2, permitiendo visualización en Grafana. FastAPI atiende las solicitudes de visión y control. El supervisor calcula el riesgo por reglas y publica consignas por MQTT cuando corresponde. Los modelos predictivos de los cuadernos pertenecen al flujo experimental.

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
        SQL["SQLite (:local)<br/>(Visión & Ensayos)"]
        GF["Grafana (:3000)<br/>(Telemetría en Vivo)"]
        API["FastAPI Backend (:8000)<br/>- YOLO + SAHI<br/>- FOPDT Twin<br/>- Fusión de Riesgo"]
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
    COL -. Pesos ONNX .-> API
```

---

## 2. Estructura de Directorios del Repositorio

```
IOTtesis/
├── config/                         # Configuraciones declarativas de servicios
│   ├── mosquitto/                  # Configuración de Eclipse Mosquitto
│   ├── telegraf/                   # Mapeo MQTT a InfluxDB v2
│   └── grafana/                    # Aprovisionamiento automático de datasources/dashboards
├── data/                           # Almacenamiento local de datos
│   ├── raw/                        # Imágenes sin procesar (ignoradas en git)
│   ├── processed/                  # Datasets preparados (ignorados en git)
│   ├── synthetic/                  # Datos de simulación para pruebas
│   ├── models/                     # Pesos exportados (.onnx, .pt)
│   └── invernadero_relacional.db   # Base de datos relacional SQLite
├── docs/                           # Documentación técnica y metodológica
│   ├── especificacion_iot_protocolos.md
│   ├── prompt_maestro_tesis_iot_pid_ia_papa.md
│   ├── algoritmos_prototipo_iot_pid_ia_papa.md
│   └── hardware_prototipo_iot_pid_ia_papa.md
├── experiments/                    # Protocolos y registros de experimentos E1 a E8
│   ├── e1_deteccion/               # Comparativa de arquitecturas YOLO
│   ├── e2_trampas/                 # Evaluación de SAHI sobre trampas amarillas
│   ├── e3_clasificacion/           # Clasificación de patologías foliares
│   ├── e4_control_temperatura/     # Ensayos On/Off vs PID
│   ├── e5_control_humedad/         # Ensayos de balance psicrométrico
│   ├── e6_prediccion_riesgo/       # Validación de BlightManager vs ML
│   ├── e7_sistema_completo/        # Ensayos testigo con vs sin sistema
│   └── e8_robustez/                # Pruebas de corte eléctrico e incomunicación
├── firmware/                       # Código fuente embebido
│   ├── esp32_control/              # Proyecto PlatformIO para ESP32
│   └── wokwi/                      # Configuración de simulación en Wokwi
├── notebooks/                      # Cuadernos Jupyter para Google Colab
├── scripts/                        # Utilidades y simuladores
│   ├── init_db.py                  # Creación de tablas SQLite
│   └── simulador_esp32_mqtt.py     # Simulador FOPDT de microclima y PID
├── server/                         # Backend FastAPI y workers
├── thesis/                         # Memoria de grado y capítulos
├── web/                            # Frontend interactivo para defensa
├── .env.example                    # Plantilla de variables de entorno
├── .gitignore                      # Reglas de exclusión para Git
├── docker-compose.yml              # Pila de contenedores base
└── requirements.txt                # Dependencias de Python con versiones fijadas
```

---

## 3. Corridas del proyecto

### Infraestructura y panel local

Requisitos: Python 3.11 o 3.12, Docker Engine con Compose v2 y Make. Ejecuta desde la raíz del repositorio.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
```

Configura en `.env` una `API_KEY` para las operaciones de FastAPI y ajusta las credenciales MQTT en conjunto con el archivo del broker. Para Telegram, indica `TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID` si usarás notificaciones.

```bash
python scripts/init_db.py
python web/manage.py migrate --run-syncdb --noinput
python web/manage.py createsuperuser
HOST_UID="$(id -u)" HOST_GID="$(id -g)" docker compose up -d --build
docker compose ps
curl -fsS http://localhost:8000/api/v1/health
make server
```

### Servicios

| Servicio | Función | Acceso local |
| --- | --- | --- |
| Mosquitto | Recibe telemetría MQTT y distribuye consignas | `localhost:1883`, WebSockets en `9001` |
| Telegraf | Lee MQTT y escribe series de tiempo en InfluxDB | Servicio interno de Compose |
| InfluxDB | Almacena telemetría y métricas del supervisor | `http://localhost:8086` |
| Grafana | Visualiza las series de InfluxDB | `http://localhost:3001` por defecto. Configurable con `GRAFANA_PORT` |
| FastAPI | API de salud, visión, control y alertas | `http://localhost:8000/docs` |
| Worker de inferencia | Evalúa el riesgo y publica consignas por MQTT | Servicio interno de Compose |
| SQLite | Guarda detecciones, alertas, auditoría y ensayos | `data/invernadero_relacional.db` |
| Django | Panel de operación, experimentos y gemelo digital | `http://localhost:8080` mediante `make server` |
| Telegram | Envía alertas si se configuran el token y el chat | API externa |

![Salida de docker ps con el worker, FastAPI, Grafana, Telegraf, Mosquitto, InfluxDB, Redis y PostgreSQL](docs/imagenes/servicios-docker.png)

La captura corresponde al entorno de la corrida, donde Grafana usaba el puerto `3000`. Redis y PostgreSQL pertenecen al entorno auxiliar de la captura. El Compose de este proyecto define los seis contenedores IoT de la tabla y utiliza SQLite para los registros relacionales.

El panel Django muestra telemetría del gemelo digital. InfluxDB y Grafana reciben datos cuando un nodo publica por MQTT. Para confirmar la actuación física, verifica la respuesta del ESP32 y del equipo conectado.

### Ver infraestructura

[Repositorio ESP32-SIMULACION](https://github.com/RodriTrooCo9/ESP32-SIMULACION) con el firmware del simulador, sus diagramas Wokwi y los comandos para compilar y ejecutar el nodo virtual.

![Circuito simulado en Wokwi con ESP32, LCD, sensores y relés para el invernadero](docs/imagenes/circuito-esp32-wokwi.png)

### Visión con pesos propios y firmware ESP32

Para habilitar YOLO y SAHI, coloca un modelo compatible en `data/models/yolo11n_papa.pt`, instala las dependencias opcionales y conserva `VISION_DEMO_MODE=false`. El archivo de pesos se gestiona fuera de Git.

```bash
python -m pip install -r server/requirements-vision.txt
docker compose build --build-arg INSTALL_VISION=true fastapi_server
HOST_UID="$(id -u)" HOST_GID="$(id -g)" docker compose up -d --no-build fastapi_server
```

Para compilar el firmware de forma local:

```bash
python -m pip install platformio==6.1.18
pio run -d firmware/esp32_control
```

La carga al ESP32 requiere la placa conectada y la configuración de red y sensores del montaje. Consulta la [documentación de hardware](docs/hardware_prototipo_iot_pid_ia_papa.md).

### Pruebas de software

```bash
make ci
```

El objetivo verifica Django, ejecuta las pruebas de `tests/`, valida Compose y revisa la sintaxis Python. Los pull requests a `main` también construyen la imagen y compilan el firmware. El flujo de publicación valida el tag `vX.Y.Z` contra `VERSION` y genera el paquete de GitHub.

### Corrida experimental de cuadernos

```bash
make ml-build
make ml-notebooks
```

El segundo comando prepara datos y ejecuta, en orden, los cuadernos de identificación FOPDT, curaduría de visión, entrenamiento YOLO y fusión de riesgo. Puede descargar datos y pesos y guarda las salidas en los cuadernos y en `data/`. La corrida incorpora muestras sintéticas. Sus métricas corresponden al entorno experimental. Consulta el [README de notebooks](notebooks/README.md) para el flujo de Colab, las curvas de entrenamiento y las métricas por dataset.

Para la simulación MQTT, usa un broker aislado del equipo físico. `make simulator` publica telemetría simulada y `make init-db` carga los ensayos de demostración E1–E8.

---

## 4. Tópicos MQTT y Esquemas de Datos

Consulta la especificación técnica completa en [`docs/especificacion_iot_protocolos.md`](docs/especificacion_iot_protocolos.md).

Principales canales:
- `invernadero/telemetria/microclima`: Temperatura, Humedad, Suelo, Luz, CO2, VPD, Punto de Rocío.
- `invernadero/telemetria/pid`: Setpoint, Variable de Proceso, Señal de Control (%), Salidas PWM.
- `invernadero/control/setpoints`: Comandos de ajuste remoto desde lazo IA o panel web.
- `invernadero/vision/detecciones`: Conteo e inferencia de insectos en trampas amarillas (YOLO+SAHI).
- `invernadero/alarmas/eventos`: Eventos críticos canalizados al bot de Telegram.

---

## 5. Licencia y Cita Académica

Este proyecto se distribuye bajo la licencia **MIT** para fines académicos y de investigación.  
Para citar este trabajo o hacer referencia a los algoritmos y metodología, remitirse a la memoria formal de tesis disponible en el directorio [`thesis/`](thesis/).
