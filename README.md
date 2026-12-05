# Prototipo Integrado IoT–PID–IA para Papa bajo Invernadero (La Paz, Bolivia)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11/3.12](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Docker Compose](https://img.shields.io/badge/docker--compose-v2+-blue)](https://docs.docker.com/compose/)
[![PlatformIO](https://img.shields.io/badge/PlatformIO-ESP32-orange)](https://platformio.org/)

Repositorio oficial del proyecto de grado / tesis:  
**"Prototipo de Sistema Integrado IoT–PID–Inteligencia Artificial para la Regulación Microclimática y Detección Temprana de Plagas en el Cultivo de Papa bajo Invernadero"**  
*Contexto agronómico y geográfico:* Departamento de La Paz, Bolivia (altitud ~3600 msnm, clima frío nocturno, alta amplitud térmica y radiación solar diurna).

---

## Correcciones de seguridad y funcionamiento

Consulta [los cambios de la auditoría](docs/correcciones_auditoria_2026-10-28.md) antes de operar el equipo. El panel exige inicio de sesión para enviar órdenes y FastAPI exige `X-API-Key`. Las gráficas Django son una simulación identificada; la inferencia demostrativa nunca acciona el supervisor. Sin pesos propios, la inferencia real queda deshabilitada.

Para instalar desde cero usa Python 3.11/3.12, `pip install -r requirements.txt`, configura `.env`, ejecuta `make init-db` y crea el operador con `python web/manage.py createsuperuser`. Las credenciales MQTT de la plantilla corresponden al broker de demostración incluido; deben rotarse conjuntamente con su archivo de contraseñas para un despliegue propio.

## 1. Arquitectura General del Sistema

El sistema implementa una arquitectura en cascada desacoplada:
1. **Lazo Rápido Local (ESP32):** Ejecuta control PID continuo a 10 Hz para temperatura y humedad con modulación por ancho de pulso proporcional a tiempo (SSR) y PWM (extractores). Si se interrumpe la red o el servidor central, el nodo sigue operando en modo autónomo.
2. **Lazo de Supervisión (Servidor IoT / Docker):** Ingesta datos mediante Mosquitto y Telegraf hacia InfluxDB v2, permitiendo visualización en Grafana. Un servicio FastAPI orquesta la inferencia de visión (YOLO + SAHI) y el modelo de riesgo fitopatológico (BlightManager + ML), ajustando los setpoints del lazo rápido por MQTT.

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

## 3. Puesta en Marcha Rápida (Entorno de Desarrollo)

### Prerrequisitos
- Docker Engine 24+ y Docker Compose v2+
- Python 3.11/3.12
- Acceso a internet para descarga de imágenes de Docker

### Paso 1: Configurar Variables de Entorno
```bash
cp .env.example .env
```

### Paso 2: Levantar la Infraestructura IoT con Docker Compose
```bash
docker compose up -d
```
Verifica que los cuatro contenedores estén saludables:
```bash
docker compose ps
```
- **Broker MQTT Mosquitto:** `localhost:1883` (WebSockets en `9001`)
- **InfluxDB v2:** `http://localhost:8086`
- **Grafana:** `http://localhost:3000` (Usuario: `admin`, Clave: `admin_tesis_grafana`)

### Paso 3: Inicializar la Base de Datos Relacional SQLite
```bash
python3 scripts/init_db.py
```

### Paso 4: Iniciar el Simulador de Pruebas FOPDT
Para verificar el flujo completo de telemetría y control sin necesidad de conectar el ESP32 físico:
```bash
python3 scripts/simulador_esp32_mqtt.py
```

---

## 4. Tópicos MQTT y Esquemas de Datos

Consulta la especificación técnica completa en [`docs/especificacion_iot_protocolos.md`](file:///home/rodrigo/Desktop/IOTtesis/docs/especificacion_iot_protocolos.md).

Principales canales:
- `invernadero/telemetria/microclima`: Temperatura, Humedad, Suelo, Luz, CO2, VPD, Punto de Rocío.
- `invernadero/telemetria/pid`: Setpoint, Variable de Proceso, Señal de Control (%), Salidas PWM.
- `invernadero/control/setpoints`: Comandos de ajuste remoto desde lazo IA o panel web.
- `invernadero/vision/detecciones`: Conteo e inferencia de insectos en trampas amarillas (YOLO+SAHI).
- `invernadero/alarmas/eventos`: Eventos críticos canalizados al bot de Telegram.

---

## 5. Licencia y Cita Académica

Este proyecto se distribuye bajo la licencia **MIT** para fines académicos y de investigación.  
Para citar este trabajo o hacer referencia a los algoritmos y metodología, remitirse a la memoria formal de tesis disponible en el directorio [`thesis/`](file:///home/rodrigo/Desktop/IOTtesis/thesis/).

## Habilidad para el Marco Teórico

Las reglas del Capítulo II están en [AGENTS.md](AGENTS.md). La habilidad
[marco-teorico-sistemas](.agents/skills/marco-teorico-sistemas/SKILL.md) incluye
guías de estructura deductiva, revisión de literatura, diseño de artefactos,
operacionalización y auditoría académica.

En Codex, invoca `$marco-teorico-sistemas` al abrir el repositorio. En Antigravity,
abre el mismo repositorio y solicita usar la habilidad del proyecto. Para copiar
el paquete a otro proyecto existente, ejecuta `bash install.sh --project /ruta/al/proyecto`
o `.\install.ps1 -Project C:\ruta\al\proyecto` en PowerShell. Ambos conservan los
archivos de reglas y habilidades que ya estén en el destino.

```bash
python3 .agents/skills/marco-teorico-sistemas/scripts/validar_marco_teorico.py docs/capitulo-2/
```

El script estima las páginas de un borrador Markdown. Para acreditar el rango
de 26–32 páginas, cuenta las del capítulo en el documento renderizado.


## Habilidad para el Diseño metodológico

[tesis-capitulo-3-metodologia](.agents/skills/tesis-capitulo-3-metodologia/SKILL.md)
incluye cinco guías de consulta, una plantilla del Capítulo III y un checklist
de auditoría. La meta del Capítulo III es de 25–30 páginas, incluidas sus
tablas y figuras. En Codex se invoca con `$tesis-capitulo-3-metodologia`. En
Antigravity, abre el repositorio e invoca `/tesis-capitulo-3-metodologia`.
Ambos usan la copia del proyecto en `.agents/skills/`.

Los instaladores del repositorio copian las habilidades de los capítulos II y
III a otro proyecto y conservan el `AGENTS.md` y las habilidades ya presentes.
Si el destino ya tiene reglas propias, incorpora allí el apartado «Capítulo III.
Diseño metodológico» de [AGENTS.md](AGENTS.md).

Consulta el [flujo de contribución y publicación](docs/gitflow.md) para trabajar con ramas, pull requests y versiones.
