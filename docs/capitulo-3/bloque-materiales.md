## 3.2. Materiales

Los materiales se organizaron según su función en la adquisición de señales, la regulación microclimática, el procesamiento visual y la conservación de evidencias. La revisión identificó componentes y dependencias declarados en la implementación. Esta identificación permite describir la arquitectura disponible, mientras que la existencia física, la calibración y las condiciones de operación deberán comprobarse mediante un registro del montaje. Por ello, se distingue entre recurso declarado, componente ejecutado en pruebas de software e instrumento habilitado para una campaña. Esta distinción condiciona la interpretación de los indicadores de los tres objetivos.

### 3.2.1. Equipos e instrumentación del módulo

El controlador declarado corresponde a una plataforma ESP32, que concentra la adquisición ambiental y las órdenes de actuación. La instrumentación incluye temperatura del aire, humedad relativa y humedad del sustrato, correspondientes al primer objetivo; además, incorpora temperatura del sustrato, iluminación y nivel de agua como señales complementarias. Estas últimas podrán contribuir a documentar condiciones de operación, sin convertirlas automáticamente en variables de respuesta. La Tabla 9 identifica los materiales declarados y las comprobaciones necesarias para utilizarlos como instrumentos de investigación.

**Tabla 9**
*Equipos e instrumentos declarados para el módulo de invernadero*

| Recurso o modelo declarado | Función prevista | Verificación necesaria |
| --- | --- | --- |
| ESP32; placa compatible esp32dev | Adquisición y ejecución del control local | Identificar unidad, revisión y montaje efectivo |
| SHT31 | Temperatura del aire y humedad relativa | Ubicación, referencia instrumental y cotejo simultáneo |
| DS18B20 | Temperatura del sustrato | Identificación y comprobación de lectura |
| Sensor capacitivo de humedad v1.2 | Señal relativa de humedad del sustrato | Caracterización con el sustrato utilizado |
| BH1750 y flotador digital | Iluminación y nivel de agua | Posición, funcionamiento y función en el protocolo |
| SSR, extractor, humidificador y bomba | Actuación térmica y ambiental | Potencias, protecciones, conexiones y prueba segura |
| Cámara USB 1080p/2 MP o ESP32-CAM OV2640 | Captura visual propuesta | Seleccionar e identificar el dispositivo instalado |
| Equipo de cómputo y red | Procesamiento, almacenamiento y supervisión | Registrar CPU, memoria, sistema operativo y enlace |

*Fuente:* elaboración propia a partir de la configuración y del protocolo de captura examinados; la declaración de materiales no acredita su instalación física.

La configuración establece un periodo de control de 100 ms y una emisión de telemetría cada 1000 ms. Ambos valores describen la programación prevista; la frecuencia efectiva deberá determinarse con marcas temporales y registros recibidos. Asimismo, las constantes del sensor capacitivo no constituyen una calibración metrológica. Mientras no exista una relación comprobada con una referencia del sustrato, su salida se tratará como magnitud relativa y no como contenido volumétrico de agua. Para evaluar concordancia se necesitarán mediciones simultáneas, identificación del instrumento de referencia y condiciones de comparación documentadas.

Los actuadores se describen por su función, puesto que no se acreditaron sus características nominales ni una inspección eléctrica. Antes del ensayo se deberá completar la ficha de alimentación, potencia, aislamiento y protección, así como la respuesta ante pérdida de comunicación. La capacidad de calefacción y ventilación condicionará las perturbaciones que el prototipo podrá compensar. [DATO PENDIENTE DE VERIFICACIÓN: inventario físico, dimensiones del recinto, ubicación de sensores y seguridad eléctrica — ficha de montaje e inspección].

### 3.2.2. Software y entorno de ejecución

El software disponible comprende firmware, servicios de adquisición y supervisión, persistencia de datos e interfaz de consulta. Se distinguieron versiones fijadas, intervalos admitidos y etiquetas de imágenes. Esta distinción evita atribuir a una dependencia un grado de reproducibilidad que su declaración no proporciona. La Tabla 10 resume los componentes relevantes. La verificación del entorno de auditoría se limitó a paquetes instalados y pruebas aisladas; no se iniciaron los servicios de operación.

**Tabla 10**
*Software declarado, función y estado de verificación*

| Componente | Versión declarada | Función y verificación |
| --- | --- | --- |
| Python | Imagen 3.11-slim | Servicios; auditoría con 3.15.2, entorno diferente |
| Espressif32 y Arduino | 6.6.0; framework sin versión separada | Firmware; declaración, sin compilación acreditada |
| ArduinoJson; PubSubClient | 7.0.4; 2.8 | Serialización y MQTT; declaración |
| OneWire; DallasTemperature; BH1750 | 2.3.8; 3.11.0; 1.3.0 | Lectura instrumental; declaración |
| Biblioteca SHT31 | Revisión Git identificada en inventario | Lectura ambiental; declaración |
| FastAPI; Pydantic | 0.110.0; 2.6.4 | Servicios y validación; instalados 0.165.1 y 2.14.4 |
| Django | ≥5.2,<5.3 | Interfaz; instalado 5.2.20 |
| NumPy; SciPy; control | 1.26.4; 1.12.0; 0.10.1 | Análisis; instalados 2.5.5, 1.18.1 y 0.10.2 |
| paho-mqtt; influxdb-client; aiosqlite | 2.1.0; 1.41.0; 0.20.0 | Comunicación y persistencia; versiones coincidentes |
| Uvicorn | 0.28.0 | Ejecución del servicio; paquete coincidente |
| OpenCV headless; Pillow | 4.10.0.84; ≥10.3,<13 | Imágenes; instalados 5.1.0.95 y 13.0.0 |
| Ultralytics; SAHI | ≥8.3,<9; ≥0.11,<0.12 | Inferencia opcional; no instalados |
| Mosquitto; InfluxDB | 2.0.18; 2.7.5-alpine | Mensajería y series; etiquetas, sin ejecución verificada |
| Telegraf; Grafana | 1.30.0-alpine; 10.4.1 | Ingesta y consulta; etiquetas, sin ejecución verificada |
| pytest; pytest-asyncio | 8.1.1; 0.23.6 | Pruebas aisladas; ejecución registrada en inventario |

*Fuente:* elaboración propia mediante cotejo de manifiestos y metadatos del entorno de auditoría. Una versión declarada no equivale a una instalación comprobada.

Las diferencias observadas entre los manifiestos y el entorno utilizado deberán resolverse antes de ejecutar la evaluación definitiva. Se conservará un registro del entorno seleccionado, sin trasladar automáticamente los resultados de una instalación a otra. La cámara, el procesador y las versiones de inferencia son particularmente relevantes para interpretar latencias; por tanto, los tiempos deberán acompañarse de las condiciones efectivas de ejecución. [DATO PENDIENTE DE VERIFICACIÓN: entorno definitivo reproducible — manifiesto de instalación y ficha del equipo de evaluación].

### 3.2.3. Datos e instrumentos de registro

El material visual declarado comprende seis clases: tizón tardío, tizón temprano, hoja sana, mosca minadora, pulgón y polilla de la papa. La primera y la segunda corresponden a enfermedades, mientras que las tres últimas identifican plagas; esta diferencia se conservará en las etiquetas y en la interpretación. La declaración de clases no acredita imágenes disponibles, diagnósticos confirmados ni suficiencia por categoría. No se localizaron pesos entrenados ni un conjunto accesible con particiones verificables. Antes de evaluar el tercer objetivo se requerirán imágenes originales identificadas, permisos de uso, referencia independiente y separación entre entrenamiento y prueba.

Como instrumentos de registro se prevén series temporales, bitácoras de observación y fichas de casos visuales. Cada registro deberá vincular fecha, unidad observada y condición de adquisición; las fichas de casos permitirán distinguir oportunidad de detección y latencia de procesamiento. Los registros demostrativos y gráficos sintéticos existentes se reservarán para comprobar procedimientos computacionales. No sustituirán mediciones locales ni observaciones independientes. [DATO PENDIENTE DE VERIFICACIÓN: conjunto de imágenes, instrumentos patrón y bitácoras locales — manifiesto de datos, certificados y campaña documentada].
