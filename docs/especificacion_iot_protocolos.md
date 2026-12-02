# Contrato MQTT y almacenamiento del prototipo

El contrato describe el firmware PlatformIO y la pila del servidor. Los ejemplos JSON son ilustrativos. El [estado de la investigación](estado_investigacion_y_evidencia.md) documenta qué falta verificar en campo.

## Transporte y tópicos

Mosquitto ofrece MQTT sobre TCP en `1883` y WebSocket en `9001`, con autenticación. Los canales usan el prefijo `invernadero/`.

| Tópico | Emisor implementado | QoS de publicación | Retain | Uso |
| --- | --- | --- | --- | --- |
| `invernadero/telemetria/microclima` | ESP32 / simulador MQTT | 0 / 1 | No | Lecturas ambientales y diagnóstico del sensor de aire. El ESP32 publica nominalmente a 1 Hz. |
| `invernadero/telemetria/pid` | ESP32 / simulador MQTT | 0 / 1 | No | Referencia, variable medida, términos del PID y salidas térmicas estimadas. |
| `invernadero/control/setpoints` | Operación compartida de FastAPI, Django y worker | 1 | No | Temperatura y humedad, ambas obligatorias. El worker se mantiene detenido para el ensayo observacional. |
| `invernadero/control/ganancias` | Django | 1 | No | Ganancias `kp`, `ki`, `kd`. |
| `invernadero/control/modo` | Receptor ESP32 y simulador | Según el publicador | No en el contrato de órdenes | Modo `AUTO` o `SAFE`. El firmware no ofrece `MANUAL` ni `AUTOTUNE` por este canal. |
| `invernadero/control/estado` | ESP32 | 0 | No | Acuse del firmware con `command_id`, `estado`, consignas actuales y `timestamp`. |
| `invernadero/vision/detecciones` | FastAPI / Django, por servicio compartido | 1 | No | Resultados de visión real, condicionados a disponibilidad de pesos propios compatibles. |
| `invernadero/riesgo/indice` | Worker supervisor, si está iniciado | 1 | No | Puntaje heurístico y estado de vigencia. El mismo worker puede emitir consignas. |

El firmware se suscribe a las órdenes con QoS 0 mediante PubSubClient, por lo que su entrega al nodo puede ser de QoS 0 aun cuando el publicador use QoS 1. Telegraf se suscribe a sus tópicos con QoS 1. Recibir un acuse del broker acredita publicación. La API marca `aplicado_confirmado: false` y el acuse del firmware declara `estado: "RECIBIDO"`.

`invernadero/telemetria/actuadores` se declara en Telegraf y carece de un publicador en el firmware auditado. `invernadero/alarmas/eventos` se declara en la configuración del servidor y `invernadero/alerta` en el firmware. Las alarmas de visión y supervisión inspeccionadas se registran en SQLite y se notifican por Telegram mediante el servicio correspondiente.

## Telemetría

### Microclima

```json
{
  "nodo_id": "esp32_invernadero_nodo01",
  "zona": "zona_a_central",
  "timestamp": 1792160400,
  "uptime_ms": 163000,
  "temp_aire": 18.42,
  "hum_aire": 72.85,
  "temp_suelo": 15.10,
  "hum_suelo": 64.30,
  "luz_lux": 28450,
  "vpd_kpa": 0.575,
  "punto_rocio": 13.45,
  "sensores_ok": true
}
```

`timestamp` está en segundos Unix UTC. `uptime_ms` expresa el tiempo desde el arranque en milisegundos. El simulador incluye también `timestamp_ms` como campo auxiliar. El SHT31 entrega temperatura del aire en °C y humedad relativa en porcentaje. La lógica verifica que estén entre −20 y 60 °C y entre 0 y 100 % HR. Filtra temperatura con Hampel y EMA, y humedad con EMA. `sensores_ok` representa el estado de esa lectura de aire. El DS18B20 mide temperatura del sustrato en °C. `hum_suelo` es un índice capacitivo relativo entre 0 y 100, escalado entre dos extremos ADC. Expresarlo como agua volumétrica exigiría una calibración específica. El BH1750 mide iluminancia en lux. El PAR y el PPFD requieren instrumentación o calibración apropiada. `co2_ppm` es opcional para el colector y está ausente del firmware auditado. El VPD en kPa y el punto de rocío en °C se derivan de la temperatura y de la humedad del aire.

### PID térmico

```json
{
  "nodo_id": "esp32_invernadero_nodo01",
  "timestamp": 1792160400,
  "variable": "TEMPERATURA",
  "sp_temp": 20.0,
  "sp_hum": 70.0,
  "pv_temp": 18.42,
  "error": 1.58,
  "cv_salida": 42.5,
  "termino_p": 25.2,
  "termino_i": 17.3,
  "termino_d": 0.0,
  "modo": "AUTO",
  "pwm_calefactor": 42.5,
  "pwm_extractor": 0.0,
  "antiwindup_activo": false
}
```

La salida térmica firmada `cv_salida` va de −100 a +100 %. La rama positiva corresponde a calefacción por ventana temporal y la negativa a extracción por PWM. Los campos PWM publicados se derivan de esa señal. El PWM efectivo de extracción puede variar por histéresis de humedad e interbloqueos físicos. `sp_hum` corresponde a la rama de humedad por histéresis. La bomba de riego permanece apagada.

## Órdenes

Ejemplo de `invernadero/control/setpoints` emitido por la operación compartida.

```json
{
  "sp_temperatura": 19.5,
  "sp_humedad": 70.0,
  "usuario_origen": "OPERADOR_API",
  "command_id": "a687af91337b4b5a967c73fa99e57cf2",
  "timestamp": 1792160400.0,
  "expires_at": 1792160520
}
```

El servidor añade un identificador único y una vigencia nominal de 120 s. `timestamp` y `expires_at` usan segundos Unix UTC. El firmware requiere reloj sincronizado, rechaza expiraciones ausentes, vencidas o a más de 300 s y valida ambos números de consigna (5–35 °C y 30–95 % HR). Para ganancias se envían los mismos metadatos junto con `kp`, `ki` y `kd` (0–100, 0–10 y 0–1000 respectivamente). El modo se transmite en `modo` con valor `AUTO` o `SAFE`. Los rangos del firmware son límites operativos. La referencia agronómica del ensayo debe justificarse y fijarse en el protocolo.

## Visión, riesgo y alarmas

Las detecciones incluyen `timestamp`, `id`, `nodo_camara`, `tipo_origen` (`HOJA_FOLLAJE` o `TRAMPA_AMARILLA`), `clase_detectada`, `confianza`, `conteo_insectos`, `tiempo_inferencia_ms`, `procesado_con_sahi`, `simulado`, `motor` y un `bbox_json` serializado. Las coordenadas `bbox` van en píxeles, en orden `[x1, y1, x2, y2]`. `severidad_porcentaje` es el nombre legado del área de la unión de cajas de lesión dividida por el área de la imagen en inferencia real de hojas. El campo `metrica_severidad` identifica ese cálculo como `cobertura_cajas_lesion_imagen`. Las imágenes de trampa devuelven cero en ese campo. La heurística de demostración se guarda con `simulado: true` y queda fuera del canal de visión y las órdenes.

El worker publica `timestamp`, `score_riesgo`, `nivel`, `datos_validos`, `vision_vigente`, `horas_hoja_humeda` y `accion`. `horas_hoja_humeda` es una aproximación a partir de la duración continua con HR ≥ 90 % y telemetría vigente. Su nombre no acredita la medición de mojado foliar. La lógica actual es de reglas y puede emitir consignas. Para el ensayo observacional se detiene el worker, se deja Telegram sin configurar y se registra la inferencia con FastAPI o Django. Se reservan las salidas visuales y los avisos para la revisión posterior para que no influyan en la actuación del operador. Los puntajes que se deseen analizar pueden calcularse por separado sobre registros archivados, sin salida de comandos. El simulador MQTT y los datos demostrativos deben mantenerse fuera del flujo de adquisición experimental.

## Almacenamiento

- **InfluxDB v2**. Telegraf utiliza la medición `telemetria`, etiquetas `subtipo`, `nodo_id` y `zona`, y campos opcionales según tópico. Normaliza `sp_temp` a `sp_temperatura` y `sp_hum` a `sp_humedad`. Conserva la marca de ingesta para esa medición, pues su configuración no asigna el campo de origen `timestamp` como timestamp del punto. `INFLUXDB_ORG` e `INFLUXDB_BUCKET` configuran el destino. Durante el ensayo deben preservarse el tiempo de origen y el identificador real de cada módulo.
- **SQLite**. La ruta por defecto es `data/invernadero_relacional.db`. El esquema incluye `nodos_sensores`, `detecciones_vision`, `eventos_alarmas`, `auditoria_control_pid`, `control_publicado`, `experimentos_ensayos` y `seed_fixtures`. Los ensayos de la carga inicial son demostrativos. La publicación previa almacenada describe el último valor publicado, y puede diferir del estado físico del dispositivo.

Fuentes del contrato. [Configuración del ESP32](../firmware/esp32_control/include/config_invernadero.h), [firmware](../firmware/esp32_control/src/main.cpp), [operaciones compartidas](../server/app/services/operations.py), [worker](../server/app/worker.py), [colector](../config/telegraf/telegraf.conf) y [esquema SQLite](../server/app/models/schemas.sql).
