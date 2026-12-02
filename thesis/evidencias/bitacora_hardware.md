# Bitácora de preparación del prototipo IoT–PID–IA

## Identificación y alcance

- Fecha de revisión y preparación: 12 de noviembre de 2026, zona horaria America/La_Paz.
- Commit de partida: `17b35c6ed25ff59a2f1ae8767aa8a46cea5a73ba`. El worktree estaba limpio al inicio. Los cambios de esta bitácora corresponden al trabajo posterior a ese commit.
- Fuente académica: borrador `TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx`, ubicado en `/home/rodrigo/Desktop/IOTtesis/thesis/borrador/`, SHA-256 `6d948e51776d94a5fe6cf8b6a51394e0b78ecac00408d96a5c2b2f063df1fc49`. La portada indica La Paz, Bolivia, y 2026. El borrador delimita un prototipo de laboratorio de papa, sin identificar el lugar concreto del montaje o ensayo, dimensiones, fechas de inicio y fin, ni número de plantas.
- Lugar y periodo confirmados de esta revisión: worktree local `/home/rodrigo/.codex/worktrees/7ac0/IOTtesis`, 12-11-2026. El emplazamiento, dirección y periodo físico de montaje y ensayos están pendientes de confirmación; La Paz es el contexto del estudio y no una localización física verificada del montaje.
- Objetivos específicos: OE1 adquirir y registrar temperatura, humedad relativa y humedad de sustrato mediante IoT; OE2 desarrollar control y actuadores para las variables ambientales; OE3 evaluar visión YOLO sobre imágenes de papa. La hipótesis de mejora continúa pendiente de contrastación con mediciones físicas y comparación apropiada.

## Inventario y diseño

El [inventario detallado](../../docs/hardware_prototipo_iot_pid_ia_papa.md) y el [esquema, tabla de GPIO y protocolos BAN-01 a BAN-08](../../diagramas/diagrama_conexiones_hardware.md) describen cantidades mínimas propuestas para un nodo. La disponibilidad de piezas e instrumentos no se ha constatado.

| Componente previsto | Cantidad | Función | Disponibilidad |
|---|---:|---|---|
| ESP32 DevKit V1 clásico | 1 | Adquisición, PID térmico y MQTT | Por confirmar |
| SHT31 | 1 | Temperatura y HR del aire | Por confirmar |
| Sensor capacitivo de sustrato v1.2 | 1 | ADC y humedad relativa de sustrato | Por confirmar, extremos sin calibración VWC |
| DS18B20 y BH1750 | 1 de cada | Temperatura del sustrato y luz | Por confirmar |
| Flotador y resistencia externa de pull-up | 1 conjunto | Enclavamiento del humidificador | Por confirmar, verificar polaridad |
| Extractor DC y MOSFET lógico | 1 conjunto | Extracción PWM | Modelo, tensión y corriente pendientes |
| Calefactor y etapa AC o DC compatible | 1 conjunto | Aporte térmico | Modelo, potencia, tensión y driver pendientes |
| Humidificador y relé compatible con 3,3 V | 1 conjunto | Aporte de humedad | Por confirmar |
| Bomba y relé | 1 conjunto previsto | Posible riego | Por confirmar; salida programada apagada |
| Cámara USB o equivalente | 1 prevista | Captura de imágenes | Modelo, resolución y disponibilidad pendientes |
| Fuente, convertidor, fusibles, diodos, cableado y cargas LED | Según ramas | Alimentación, protección y banco | Dimensionamiento pendiente de placas y corrientes |
| Termohigrómetro, multímetro y fuente limitada | 1 de cada | Referencia de T/HR y comprobación eléctrica | Modelo, calibración y disponibilidad pendientes |
| Balanza, recipiente y estufa | 1 de cada | Calibración gravimétrica del sustrato | Disponibilidad y resolución pendientes |
| Probeta o caudalímetro | 1 | Volumen de agua complementario | Método, escala y disponibilidad pendientes |
| Equipo servidor y WiFi | 1 de cada | MQTT, almacenamiento, visualización e inferencia | Entorno de pruebas software disponible; instalación final pendiente |

La lógica usa 3,3 V; se verificará la tensión de pull-up I²C y el ADC del módulo real. GPIO35 necesita pull-up externo. GPIO23 activo alto gobierna etapa del calefactor; GPIO19 gobierna PWM del extractor; GPIO18 y GPIO26 son activos bajos. Antes de aplicar alimentación a cargas reales se requieren estados de reposo externos verificados durante reset, selección AC/DC de la etapa, compatibilidad de conmutación a 3,3 V, protección de cargas inductivas y dimensionamiento por corriente nominal y de arranque. La [secuencia de montaje](../../diagramas/diagrama_conexiones_hardware.md#secuencia-de-montaje-y-comprobación-de-banco) comienza con inspección, fuente limitada e indicadores LED.

## Decisiones, implementación y discrepancias

| Tema | Fuente del borrador | Fuente del repositorio y estado | Decisión o verificación pendiente |
|---|---|---|---|
| HR | Propone segundo PID con nebulización | [Control local](../../firmware/esp32_control/src/main.cpp) usa histéresis, ventilación adicional y flotador | Autor y asesor deben definir la estrategia definitiva y ensayarla |
| Suelo | Matriz exige % VWC con calibración gravimétrica | Firmware publica ADC, índice relativo y unidad; `hum_suelo` se conserva para compatibilidad | Tipo de sustrato, masas seca/húmeda, volumen, curva y validación independientes |
| Riego | Introducción menciona automatización | GPIO26 mantiene bomba apagada | Decidir inclusión, estrategia, enclavamientos y medición del agua |
| Calefacción | Alcance enfatiza ventilación y nebulización | Firmware incluye calefacción por SSR | Confirmar carga, tensión AC/DC, potencia, interfaz y protección |
| YOLO y clases | Objetivo menciona YOLO26 y respuesta a tizón tardío y mosca blanca; matriz menciona YOLOv8 | [Clases configuradas](../../data/data.yaml) y backend usan YOLO11n y seis clases: tizón tardío, tizón temprano, hoja sana, mosca minadora, pulgón y polilla | Decidir versión y taxonomía; obtener etiquetas, pesos y conjunto de prueba representativo. Mosca blanca no está configurada |
| Cámara | Detección en el borde propuesta | Backend recibe imágenes subidas; captura automática pendiente | Identificar cámara, adquisición, geometría y frecuencia |
| Consignas | Control integrado propuesto | El nodo emite acuse por `command_id`; el backend registra publicación al broker sin consumir ni correlacionar el acuse | Implementar y verificar trazabilidad y reintentos ante pérdida, reinicio y reconexión |
| Indicaciones físicas | Diseño eléctrico | El firmware informa la consigna usada por el ciclo y órdenes eléctricas calculadas | Verificar eléctricamente y con la carga; no hay retroalimentación física del actuador |
| Documentación MQTT | Especificación original usa `timestamp_ms` y tópico singular | Firmware y backend usan `timestamp` en segundos y `control/setpoints` con caducidad | Actualizar y validar un contrato único; ensayar compatibilidad de integradores |
| Circuitos JSON | Diagramas históricos disponibles en `diagramas/` | [Tabla actual](../../diagramas/diagrama_conexiones_hardware.md) sigue el firmware; el diagrama Wokwi carece del SHT31 | Conciliar con montaje real y actualizar representaciones gráficas cuando se identifiquen componentes |

El simulador usa `simulacion/invernadero/...` y Wokwi se compila con un entorno que usa el mismo espacio. Telegraf registra `telemetria_simulada`; el worker rechaza origen explícitamente simulado. Se conserva la aceptación de mensajes físicos anteriores sin campo de origen para compatibilidad, por lo que la identificación explícita de todos los productores y el ensayo en broker compartido siguen siendo importantes. Véanse [simulador](../../scripts/simulador_esp32_mqtt.py), [worker](../../server/app/worker.py) y [Telegraf](../../config/telegraf/telegraf.conf).

## Registro de pruebas y diseño

Las fechas pendientes se completarán al ejecutar cada ensayo. Los criterios cuantitativos que no figuran en el borrador se fijarán antes de medir. Las rutas enlazan registros existentes o indican el archivo que deberá crearse después del ensayo.

| ID / objetivo | Fecha y configuración | Origen e instrumento | Variable y unidad | Criterio esperado | Resultado observado y evidencia |
|---|---|---|---|---|---|
| DIS-01 / OE1–OE3 | 12-11-2026; pinout y esquema revisados | Diseño; inspección de código y documentación | Correspondencia GPIO y componente | Tabla identifica conexiones, alimentación y protecciones pendientes | Diseño revisado; sin montaje. [Esquema](../../diagramas/diagrama_conexiones_hardware.md) e [inventario](../../docs/hardware_prototipo_iot_pid_ia_papa.md) |
| COMP-01 / OE1–OE2 | 12-11-2026; PlatformIO 6.1.18, entornos esp32dev y esp32dev_wokwi | Código fuente; compilador Xtensa | Resultado de compilación, bytes de RAM y flash | Compilación y enlace de ambos entornos | Ambas compilaciones terminaron correctamente. La primera compilación emitió advertencias de librerías. [Registro de comprobación incremental](compilacion_esp32_2026-11-12.txt) |
| SW-01 / OE1–OE3 | 12-11-2026; Python de entorno local; pytest | Datos y servicios de prueba simulados; pytest | Número de pruebas aprobadas | Suite completa sin fallos | 55 aprobadas, una advertencia de deprecación. [Registro crudo](pytest_2026-11-12.txt) |
| SIM-01 / OE1 | 12-11-2026; Mosquitto 2.0.18 y Telegraf 1.30.0 en red Docker aislada | Cuatro mensajes sintéticos; parser real | Medición y campos MQTT | Tres mensajes al canal físico de prueba en `telemetria` y uno simulado en `telemetria_simulada` | Se observaron ambas mediciones y los campos ADC, consigna del ciclo y órdenes. El canal físico recibió datos sintéticos de prueba. [Registro crudo](mqtt_telegraf_2026-11-12.txt) |
| SIM-02 / OE1 | 12-11-2026; Mosquitto, Telegraf e InfluxDB 2.7.5 aislados | Muestra sintética identificada `audit_sintetico`; consulta Flux | Temperatura del aire, °C | La consulta recupera 18,4 °C en `telemetria` | 18,4 °C recuperados. El gráfico Grafana y el sensor físico no se comprobaron. [Resultado crudo](mqtt_influx_2026-11-12.txt) |
| BAN-01 / OE1–OE2 | Pendiente; sin alimentación | Multímetro y montaje identificado | Continuidad y resistencia, Ω | Coincidencia con esquema y ausencia de cortocircuito | Pendiente. [Procedimiento](../../diagramas/diagrama_conexiones_hardware.md#registro-previsto-de-comprobaciones); evidencia de montaje por generar |
| BAN-02 / OE1 | Pendiente; sensores y fuente limitada | Multímetro y fuente identificados | Tensión V y corriente A | Niveles dentro de especificaciones medidas de cada módulo | Pendiente; faltan modelos, alimentación y límites. [Procedimiento](../../diagramas/diagrama_conexiones_hardware.md#registro-previsto-de-comprobaciones) |
| BAN-03 / OE1 | Pendiente; puntos estables de temperatura y HR | SHT31 y termohigrómetro de referencia calibrado | T °C y HR % | Error dentro de tolerancia acordada antes de ensayo | Pendiente; faltan referencia, incertidumbre y tolerancia. [Procedimiento](../../diagramas/diagrama_conexiones_hardware.md#registro-previsto-de-comprobaciones) |
| BAN-04 / OE2 | Pendiente; indicadores LED y reinicios | Multímetro u osciloscopio | Nivel V y duración ms | Salidas y etapas permanecen en reposo al arranque y ante fallo del SHT31 | Pendiente; faltan interfaz y registros de trazas. [Procedimiento](../../diagramas/diagrama_conexiones_hardware.md#registro-previsto-de-comprobaciones) |
| BAN-05 / OE2 | Pendiente; carga DC de banco, cambios de consigna y flotador | Osciloscopio y amperímetro | PWM %, corriente A y salida de relé | Órdenes coherentes; flotador abre y humidificador se apaga; bomba apagada | Pendiente; faltan cargas, condiciones de perturbación y trazas. [Procedimiento](../../diagramas/diagrama_conexiones_hardware.md#registro-previsto-de-comprobaciones) |
| BAN-06 / OE1 | Pendiente; muestras de sustrato | Balanza, recipiente volumétrico y estufa | ADC, masa g, volumen cm³ y VWC % | Curva gravimétrica y error de validación dentro de criterio prefijado | Pendiente; faltan muestras, instrumentos, curva y tolerancia. [Procedimiento](../../diagramas/diagrama_conexiones_hardware.md#registro-previsto-de-comprobaciones) |
| BAN-07 / OE1–OE2 | Pendiente; red interrumpida, restaurada y reinicio | Monitor MQTT y medición de salidas | Tiempo s, consigna °C/% HR y señal eléctrica | Comportamiento local documentado y acuse correlacionado antes de afirmar aplicación | Pendiente; backend aún no correlaciona acuse. [Procedimiento](../../diagramas/diagrama_conexiones_hardware.md#registro-previsto-de-comprobaciones) |
| BAN-08 / OE3 | Pendiente; imágenes y clases consensuadas | Cámara, modelo propio y anotación experta | mAP@0,5, F1 y latencia min | Criterios propuestos mAP ≥ 0,80, F1 ≥ 0,85 y alerta ≤ 30 min, con severidad ≤ 5 % validada | Pendiente; faltan pesos compatibles, imágenes de prueba, experto y registro de alerta. [Protocolo](../../docs/protocolo_captura_y_etiquetado.md) |
| EXP-01 / OE1–OE3 | Pendiente; periodos manual y automático apareados | Datos físicos y dispositivos de referencia | Disponibilidad %, latencia s, IAE °C·s y detección | Criterios de la matriz del borrador con periodos y tolerancias fijados previamente | Pendiente; faltan sitio, fechas, unidades, repeticiones y datos crudos |
| EXP-02 / OE2 | Pendiente; comparación On/Off y PID térmico | Datos físicos, SHT31 y referencia | IAE °C·s, sobretemperatura °C, tiempo s | Criterios y perturbaciones fijados antes del ensayo | Pendiente; ensayo técnico separado de comparación integral |
| AGUA-01 / complementario | Pendiente; condición y área conocidas | Probeta o caudalímetro | Volumen L y L/m²/semana | Medición trazable y cobertura temporal completa | Pendiente; faltan instrumento, área y procedimiento |

## Fuentes y evidencia conservada

- Los registros crudos de pytest, de la prueba MQTT–Telegraf inicial y final y de la comprobación incremental de compilación están en esta carpeta. [MQTT inicial](mqtt_telegraf_inicial_2026-11-12.txt). La consulta Flux sintética se conserva en [mqtt_influx_2026-11-12.txt](mqtt_influx_2026-11-12.txt); la muestra de ensayo utilizó el campo `origen_datos=fisico` para ejercitar el parser del canal físico en red aislada, aunque sus valores eran sintéticos.
- El [script MQTT reproducible](../../scripts/verificar_integracion_mqtt.py) comprueba el parser de Telegraf. La prueba completa de Influx empleó contenedores efímeros, red interna y consulta Flux; no ejercitó una pantalla Grafana ni un sensor.
- Las figuras, CSV y notebooks existentes describen simulaciones o análisis de origen que debe verificarse antes de emplearlos como evidencia de un ensayo físico. El directorio versionado `data/models/` contiene solo `.gitkeep`; no se verificaron pesos propios disponibles para inferencia real.
- La [copia de tesis con Capítulo III](../capitulos/tesis_con_capitulo_III.docx) presenta los ensayos pendientes como plan y conserva el borrador fuente. El documento fuente y esta bitácora registran explícitamente los desacuerdos metodológicos a resolver.

## Matriz de trazabilidad hacia el Capítulo III

| Objetivo específico | Componente | Variable | Instrumento | Procedimiento | Indicador | Evidencia | Apartado |
|---|---|---|---|---|---|---|---|
| OE1 | ESP32, SHT31, sensor de sustrato y MQTT | T, HR, ADC y humedad relativa de sustrato | SHT31, termohigrómetro, balanza y estufa | BAN-02, BAN-03, BAN-06, SIM-01 y SIM-02 | Concordancia, disponibilidad y latencia; % VWC tras calibración | Esquema, pruebas software y futuras series crudas | 3.1–3.3, 3.4.5, 3.5–3.7 |
| OE2 | PID térmico, relés, extractor, humidificador y flotador | Consigna, T, HR, PWM y señales de mando | SHT31, osciloscopio y amperímetro | BAN-04, BAN-05, BAN-07, EXP-01 y EXP-02 | IAE, error estacionario, sobretemperatura y tiempo fuera de banda | Firmware y futuros registros por ensayo | 3.2–3.7 |
| OE3 | Cámara, dataset, YOLO y backend | Clase, caja y tiempo de captura a alerta | Cámara, anotaciones expertas y reloj | BAN-08; partición por planta o trampa | mAP@0,5, F1, sensibilidad y latencia | Dataset y pesos pendientes, protocolo visual | 3.2–3.7 |
| Complementario | Bomba, humidificador y medición volumétrica | Volumen y área | Caudalímetro o probeta | AGUA-01 por periodo | L/m²/semana | Ficha e instrumento pendientes | 3.2, 3.4.5–3.7 |
