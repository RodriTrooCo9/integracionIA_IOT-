# Hardware del prototipo IoT–PID–IA

Documento de diseño y preparación de banco. La arquitectura se basa en el firmware del repositorio y la propuesta del borrador de tesis. La disponibilidad material, modelo exacto, número de unidades adquiridas y montaje físico están pendientes de inventario. Las cantidades siguientes son cantidades mínimas previstas para un módulo de prueba, no representan una compra o una instalación confirmada. El [esquema de señales y procedimiento de banco](../diagramas/diagrama_conexiones_hardware.md) fija la asignación de pines de la versión de firmware revisada.

## Inventario previsto

| Componente y modelo previsto | Cantidad mínima | Función | Disponibilidad y estado |
|---|---:|---|---|
| ESP32 DevKit V1 con ESP32 clásico | 1 | Adquisición, PID térmico y conectividad WiFi 2,4 GHz | Presencia física sin confirmar; pines definidos en firmware. |
| SHT31 | 1 | Temperatura de aire y humedad relativa por I²C | Presencia sin confirmar; medición y habilitación del control implementadas en firmware. |
| Sensor capacitivo de sustrato v1.2 | 1 | Lectura analógica relativa del estado del sustrato | Presencia sin confirmar; rangos ADC provisionales, calibración gravimétrica pendiente. |
| DS18B20 | 1 | Temperatura de sustrato por OneWire | Presencia sin confirmar; lectura prevista en firmware. |
| BH1750 | 1 | Iluminancia en lux | Presencia sin confirmar; lectura prevista en firmware. |
| Flotador de contacto normalmente cerrado al haber agua | 1 | Detectar disponibilidad de agua para humidificación | Modelo y presencia sin confirmar; GPIO35 requiere pull-up externo y ensayo de polaridad. |
| Extractor DC, tensión y modelo por seleccionar | 1 | Extracción térmica y reducción de humedad | Pendiente tensión, corriente de arranque, compatibilidad PWM, modelo y disponibilidad. |
| Calefactor y etapa de potencia adecuados a su tensión AC/DC | 1 | Aporte térmico a escala | Pendiente tipo de carga, modelo, potencia, tensión, protección y disponibilidad. |
| Humidificador/nebulizador DC y etapa de accionamiento | 1 | Aporte de humedad ambiental | Pendiente modelo, alimentación, corriente y disponibilidad. Control por histéresis en firmware de partida. |
| Bomba DC y etapa de accionamiento | 1 prevista | Posible riego del sustrato | Pendiente selección y disponibilidad; el firmware mantiene la salida apagada y no implementa control de riego. |
| Cámara USB con óptica y resolución por seleccionar | 1 | Captura de imágenes hacia el servidor | Modelo y presencia sin confirmar; captura automática desde cámara pendiente de integración. |
| Fuente DC regulada, convertidor a 5 V, protección de cada rama | Según cargas | Alimentar lógica y actuadores | Pendiente tensión, corriente, topología y disponibilidad de acuerdo con las cargas reales. |
| MOSFET de nivel lógico, interfaz de relé y protección de cargas inductivas | Según ramas | Conmutación de extractor y cargas de baja tensión | Pendiente modelo, umbral a 3,3 V, corriente, disipación y comprobación de estado en reset. |
| Termohigrómetro de referencia, multímetro y fuente de laboratorio limitada | 1 de cada | Comparación de T y HR; tensión, corriente y continuidad | Pendientes modelo, rango, certificado, disponibilidad y fecha de calibración. |
| Balanza, recipiente de volumen conocido y estufa de secado | 1 de cada | Calibración gravimétrica del sustrato y cálculo de VWC | Pendientes disponibilidad, resolución, capacidad y procedimiento concreto. |
| Probeta graduada o caudalímetro | 1 | Medición de volumen de agua por ensayo | Pendientes método, rango, resolución y disponibilidad; indicador complementario. |
| Servidor, router WiFi 2,4 GHz y almacenamiento | 1 de cada | Recepción MQTT, almacenamiento, visualización e inferencia | Software versionado; equipo real, red y disponibilidad pendientes de confirmar. |
| Cargas simuladas LED y resistencias, cables, borneras y fusibles | Según canales | Verificación inicial sin cargas finales | Por seleccionar y dimensionar; disponibilidad pendiente. |

Los modelos SHT31, DS18B20, BH1750 y la denominación del sensor capacitivo proceden del código y del [documento de conexiones](../diagramas/diagrama_conexiones_hardware.md). Las cantidades mínimas establecen una propuesta para un nodo; la cantidad instalada será la que conste en la ficha de montaje. El acondicionamiento de aire, la señal analógica, el agua y la electricidad deben ubicarse y protegerse según los componentes y la instalación realmente seleccionados.

## Compatibilidad y consumo

El bus I²C y las señales del ESP32 se plantean a 3,3 V. Cada módulo comercial debe revisarse, pues puede incluir resistencias de pull-up o reguladores distintos. La entrada GPIO34 debe recibir una señal dentro del rango de entrada validado de la placa y su configuración ADC. El flotador conectado a GPIO35 necesita pull-up externo. La selección definitiva de sensores, módulos de relé y drivers exige comprobar sus especificaciones y medir sus niveles durante el arranque.

Para cada carga se anotará tensión nominal, corriente de régimen y arranque, ciclo de uso, corriente de fuente disponible, sección de cable, protección y disipación. La corriente simultánea de referencia se obtendrá sumando las corrientes de las cargas que puedan operar a la vez y la del convertidor de la lógica, considerando los picos de arranque. La selección de fuente y fusibles queda pendiente de estos datos. No hay constancia de que una fuente de 12 V 5 A o 10 A satisfaga las cargas aún no identificadas.

El relé o SSR debe corresponder a la naturaleza y tensión de su carga. Un SSR de salida AC y una carga DC requieren un tratamiento distinto. La etapa PWM del extractor necesita MOSFET de nivel lógico caracterizado a 3,3 V y ventilador compatible con la estrategia de conmutación. Las salidas activas bajas precisan un estado externo de reposo definido, ya que el firmware empieza a controlarlas después del arranque. Las cargas de ensayo se conectarán inicialmente a baja tensión, como establece el [procedimiento de banco](../diagramas/diagrama_conexiones_hardware.md#secuencia-de-montaje-y-comprobación-de-banco).

## Versiones y decisiones pendientes

| Tema | Borrador de tesis | Repositorio de partida | Verificación y decisión pendiente |
|---|---|---|---|
| Humedad ambiental | Segundo lazo PID con nebulización | Histéresis del humidificador, extracción por humedad y enclavamiento con flotador | Confirmar con autor y asesor la estrategia a evaluar; ensayar la implementación que se adopte. |
| Humedad del sustrato | Contenido volumétrico % VWC respaldado por gravimetría | ADC mapeado con extremos fijos 3100 y 1450 | Lectura relativa hasta obtener muestras, masa seca y húmeda, volumen, curva y validación independiente. |
| Calefacción | La delimitación enfatiza extracción y nebulización | El pinout y PID incluyen un calefactor y extracción | Confirmar carga y fuente, tensión AC o DC, interfaz y condiciones del ensayo. |
| Bomba | La introducción considera riego automatizado | GPIO26 permanece en apagado; sin controlador de riego | Decidir si se implementa dentro del alcance y especificar enclavamientos y medición de agua. |
| Sensores adicionales | La matriz prioriza aire y sustrato | Firmware incluye DS18B20 y BH1750 | Confirmar presencia y uso en los ensayos. |
| Cámara | Captura para plagas y anomalías visibles | Inferencia mediante carga de imagen al servidor | Definir cámara, óptica, distancia, iluminación, frecuencia y conexión de captura automática. |
| Sitio y escala | Contexto La Paz, prototipo a escala de laboratorio | Propuestas de miniinvernadero en documentación histórica | Confirmar dirección del montaje, dimensiones, número de plantas y fechas; ninguna cifra es aún una medición verificada. |

El esquema de conexiones original está representado también en [circuito_esp32_invernadero.json](../diagramas/circuito_esp32_invernadero.json) y [wokwi_diagram.json](../diagramas/wokwi_diagram.json). Son representaciones históricas de diseño y requieren cotejo con la tabla vigente y los componentes reales. El modelo de simulación de [firmware/wokwi/diagram.json](../firmware/wokwi/diagram.json) carece de SHT31; su presencia es necesaria para probar el control del firmware actual.

## Ensayos físicos pendientes

La secuencia de inspección, continuidad, alimentación limitada, indicadores LED, pruebas independientes de actuadores, pérdida de sensor/red y calibración se desarrolla en el [esquema y protocolo de banco](../diagramas/diagrama_conexiones_hardware.md). Para cada ejecución debe conservarse el registro crudo, incluyendo configuración, fecha, instrumento y calibración, variable, unidad, criterio, resultado y ubicación de la evidencia. No hay una ejecución física documentada en este inventario.
