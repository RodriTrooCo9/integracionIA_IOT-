# CAPÍTULO III. DISEÑO METODOLÓGICO

El capítulo establece cómo se evaluará el prototipo integrado de Internet de las cosas (IoT), control proporcional, integral y derivativo (PID) e inteligencia artificial en el cultivo de papa bajo invernadero. La evaluación se organiza en el orden de los tres objetivos específicos del Capítulo I: calidad del registro ambiental, regulación térmica e identificación visual y oportunidad de las alertas. Las definiciones e indicadores del Capítulo II constituyen su fundamento; los procedimientos de esta sección precisan las condiciones bajo las cuales podrán interpretarse las mediciones.

La revisión documental identificó componentes de adquisición, supervisión y control, pruebas automatizadas y recursos de simulación. Esa evidencia permite describir la arquitectura y formular procedimientos reproducibles. La ejecución física del sistema, su contraste térmico y la validación visual local requieren registros adicionales. Se distingue, por tanto, entre acciones verificadas durante la revisión y actividades que se ejecutarán una vez confirmadas las condiciones del estudio. Los resultados de las pruebas y de la futura campaña corresponden al Capítulo IV.

## 3.1 Delimitación temporal y espacial

El dominio del estudio comprende un módulo de cultivo de papa bajo invernadero y los componentes informáticos que adquieren sus señales, regulan la temperatura y procesan las imágenes. La Universidad Salesiana de Bolivia corresponde al contexto académico de la investigación; esa adscripción no acredita que el módulo esté instalado en sus dependencias. La ubicación física, la institución responsable del recinto y la autorización de acceso deberán documentarse antes del levantamiento local. [DATO PENDIENTE DE VERIFICACIÓN: país, departamento, municipio, institución y ubicación del módulo — autorización del responsable y ficha del recinto].

La delimitación espacial se completará con dimensiones, orientación, material de cubierta, ventilación, distribución de plantas y posición de sensores y actuadores. Estos datos permitirán interpretar la representatividad de una lectura y las condiciones que comparten las unidades observadas. Una temperatura medida en un punto describirá ese punto y su zona de influencia acreditada; no se asumirá uniformidad térmica de todo el invernadero. [DATO PENDIENTE DE VERIFICACIÓN: croquis acotado, emplazamiento de instrumentos y fotografías fechadas del montaje — levantamiento físico y registro del responsable].

Se incorporará una fotografía del módulo cuando su procedencia esté comprobada. La imagen deberá mostrar la estructura, la disposición del cultivo y los componentes cuya presencia se quiera acreditar, con fecha, autor y permiso de uso registrados. La fotografía no sustituirá el inventario instrumental ni una comprobación de funcionamiento. No se emplearán imágenes de simulaciones como representación del montaje físico. [DATO PENDIENTE DE VERIFICACIÓN: fotografía general y detalle de instalación — archivo original con identificación de autor, fecha y autorización].

El periodo de observación deberá fijarse mediante fechas de inicio y cierre, duración de los periodos térmicos y calendario de inspecciones visuales. La fecha de revisión de los documentos no equivale al inicio de una campaña. Tampoco se inferirá un periodo experimental a partir de la fecha de modificación de un archivo. [DATO PENDIENTE DE VERIFICACIÓN: inicio y fin de la campaña y calendario de observaciones — cronograma aprobado y bitácora de campo]. La variedad, etapa fenológica y condiciones de manejo se registrarán junto con el periodo para delimitar a qué cultivo corresponden las observaciones.

Se propone una secuencia con cuatro momentos: verificación del recinto y recursos; comprobación instrumental y preparación de los registros; adquisición bajo las condiciones de comparación acordadas; y cierre, resguardo y análisis. El paso a la adquisición exigirá identificar la consigna, el manejo de referencia y las reglas de validez. El inicio de una fase no acreditará la terminación de la anterior: cada transición tendrá un registro de aceptación con fecha, responsable y evidencia. Los retrasos o interrupciones se conservarán en la bitácora y se incorporarán al análisis de cobertura.

La comparación térmica se circunscribirá al módulo y a las ventanas efectivamente observadas. El conjunto visual externo, cuando pueda recuperarse y verificarse, tendrá una delimitación documental propia y se analizará separado del seguimiento de las plantas locales. La humedad del sustrato se expresará según la escala respaldada por su calibración; la supervisión ambiental no se interpretará como demostración de control de todas las variables medidas. El título de la tesis se conserva, mientras el alcance empírico de cada función quedará limitado por la evidencia obtenida.


## 3.2 Materiales

Los materiales se organizaron según su función en la adquisición de señales, la regulación microclimática, el procesamiento visual y la conservación de evidencias. La revisión identificó componentes y dependencias declarados en la implementación. Esta identificación permite describir la arquitectura disponible, mientras que la existencia física, la calibración y las condiciones de operación deberán comprobarse mediante un registro del montaje. Por ello, se distingue entre recurso declarado, componente ejecutado en pruebas de software e instrumento habilitado para una campaña. Esta distinción condiciona la interpretación de los indicadores de los tres objetivos.

### 3.2.1 Equipos e instrumentación del módulo

El controlador declarado corresponde a una plataforma ESP32, que concentra la adquisición ambiental y las órdenes de actuación. La instrumentación incluye temperatura del aire, humedad relativa y humedad del sustrato, correspondientes al primer objetivo; además, incorpora temperatura del sustrato, iluminación y nivel de agua como señales complementarias. Estas últimas podrán contribuir a documentar condiciones de operación, sin convertirlas automáticamente en variables de respuesta. La cámara propuesta se conectará mediante bus serie universal (USB), y su resolución se expresará en megapíxeles (MP). La Tabla 9 identifica los materiales declarados y las comprobaciones necesarias para utilizarlos como instrumentos de investigación.

**Tabla 9**
*Equipos e instrumentos declarados para el módulo de invernadero*

| Recurso o modelo declarado | Función prevista | Verificación necesaria |
| --- | --- | --- |
| ESP32; placa compatible esp32dev | Adquisición y ejecución del control local | Identificar unidad, revisión y montaje efectivo |
| SHT31 | Temperatura del aire y humedad relativa | Ubicación, referencia instrumental y cotejo simultáneo |
| DS18B20 | Temperatura del sustrato | Identificación y comprobación de lectura |
| Sensor capacitivo de humedad v1.2 | Señal relativa de humedad del sustrato | Caracterización con el sustrato utilizado |
| BH1750 y flotador digital | Iluminación y nivel de agua | Posición, funcionamiento y función en el protocolo |
| Relé de estado sólido (SSR), extractor, humidificador y bomba | Actuación térmica y ambiental | Potencias, protecciones, conexiones y prueba segura |
| Cámara USB 1080p/2 MP o ESP32-CAM OV2640 | Captura visual propuesta | Seleccionar e identificar el dispositivo instalado |
| Equipo de cómputo y red | Procesamiento, almacenamiento y supervisión | Registrar procesador, memoria, sistema operativo y enlace |


La configuración establece un periodo de control de 100 ms y una emisión de telemetría cada 1000 ms. Ambos valores describen la programación prevista; la frecuencia efectiva deberá determinarse con marcas temporales y registros recibidos. Asimismo, las constantes del sensor capacitivo no constituyen una calibración metrológica. Mientras no exista una relación comprobada con una referencia del sustrato, su salida se tratará como magnitud relativa y no como contenido volumétrico de agua. Para evaluar concordancia se necesitarán mediciones simultáneas, identificación del instrumento de referencia y condiciones de comparación documentadas.

Los actuadores se describen por su función, puesto que no se acreditaron sus características nominales ni una inspección eléctrica. Antes del ensayo se deberá completar la ficha de alimentación, potencia, aislamiento y protección, así como la respuesta ante pérdida de comunicación. La capacidad de calefacción y ventilación condicionará las perturbaciones que el prototipo podrá compensar. [DATO PENDIENTE DE VERIFICACIÓN: inventario físico, dimensiones del recinto, ubicación de sensores y seguridad eléctrica — ficha de montaje e inspección].

### 3.2.2 Software y entorno de ejecución

El software disponible comprende firmware, servicios de adquisición y supervisión, persistencia de datos e interfaz de consulta. Se distinguieron versiones fijadas, intervalos admitidos y etiquetas de imágenes. Esta distinción evita atribuir a una dependencia un grado de reproducibilidad que su declaración no proporciona. La herramienta opcional Slicing Aided Hyper Inference (SAHI) contempla inferencia por recortes. La Tabla 10 resume los componentes relevantes. La verificación del entorno de auditoría se limitó a paquetes instalados y pruebas aisladas; no se iniciaron los servicios de operación.

**Tabla 10**
*Software declarado, función y estado de verificación*

| Componente | Versión declarada | Función y verificación |
| --- | --- | --- |
| Python | Imagen 3.11-slim | Servicios; auditoría con 3.15.2, entorno diferente |
| Espressif32 y Arduino | 6.6.0; framework sin versión separada | Firmware; declaración, sin compilación acreditada |
| ArduinoJson; PubSubClient | 7.0.4; 2.8 | Serialización y protocolo Message Queuing Telemetry Transport (MQTT); declaración |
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


Las diferencias observadas entre los manifiestos y el entorno utilizado deberán resolverse antes de ejecutar la evaluación definitiva. Se conservará un registro del entorno seleccionado, sin trasladar automáticamente los resultados de una instalación a otra. La cámara, el procesador y las versiones de inferencia son particularmente relevantes para interpretar latencias; por tanto, los tiempos deberán acompañarse de las condiciones efectivas de ejecución. [DATO PENDIENTE DE VERIFICACIÓN: entorno definitivo reproducible — manifiesto de instalación y ficha del equipo de evaluación].

### 3.2.3 Datos e instrumentos de registro

El material visual declarado comprende seis clases: tizón tardío, tizón temprano, hoja sana, mosca minadora, pulgón y polilla de la papa. La primera y la segunda corresponden a enfermedades, mientras que las tres últimas identifican plagas; esta diferencia se conservará en las etiquetas y en la interpretación. La declaración de clases no acredita imágenes disponibles, diagnósticos confirmados ni suficiencia por categoría. No se localizaron pesos entrenados ni un conjunto accesible con particiones verificables. Antes de evaluar el tercer objetivo se requerirán imágenes originales identificadas, permisos de uso, referencia independiente y separación entre entrenamiento y prueba.

Como instrumentos de registro se prevén series temporales, bitácoras de observación y fichas de casos visuales. Cada registro deberá vincular fecha, unidad observada y condición de adquisición; las fichas de casos permitirán distinguir oportunidad de detección y latencia de procesamiento. Los registros demostrativos y gráficos sintéticos existentes se reservarán para comprobar procedimientos computacionales. No sustituirán mediciones locales ni observaciones independientes. [DATO PENDIENTE DE VERIFICACIÓN: conjunto de imágenes, instrumentos patrón y bitácoras locales — manifiesto de datos, certificados y campaña documentada].


## 3.3 Metodología

La investigación se organizará mediante un protocolo de evaluación del prototipo que articule tres preguntas: qué calidad tiene la información ambiental disponible, cómo se comporta la regulación térmica frente a una condición de referencia y qué desempeño presenta la identificación visual con sus alertas. Estas preguntas corresponden a los tres objetivos específicos provisionales del Capítulo I. Su desarrollo conservará las definiciones del Capítulo II y separará el funcionamiento de cada componente de la evaluación conjunta. La existencia de una interfaz o de una respuesta automática permitirá comprobar una función; para valorar su desempeño se requerirán observaciones identificables, condiciones documentadas y criterios definidos antes del análisis.

Como orientación para organizar el diseño del artefacto se propone la investigación en ciencia del diseño, denominada Design Science Research (DSR). Hevner (2007) distingue los ciclos de relevancia, rigor y diseño: el contexto aporta necesidades, los fundamentos aportan conocimiento y la construcción se relaciona con la evaluación del artefacto. Esta perspectiva permitirá vincular el problema delimitado con las decisiones técnicas y su comprobación. Se plantea como organización del trabajo pendiente; la inspección del prototipo no acredita por sí sola que su desarrollo previo haya seguido esos ciclos.

El método de investigación se concretará en la formulación de criterios observables y en el contraste entre requisitos, registros y comportamiento del sistema. La secuencia de ingeniería comprenderá preparación instrumental, integración, pruebas de componentes y verificación de la cadena completa. Ambas actividades tendrán productos diferentes: la ingeniería producirá una configuración susceptible de ensayo; la investigación producirá evidencia interpretable sobre esa configuración y sus límites. No se atribuirá al proceso previo una metodología de desarrollo específica sin actas, planificación y registros que permitan reconstruirla.

La auditoría técnica permitió reconocer funciones programadas de adquisición, control, transmisión y supervisión, además de pruebas que emplean sustitutos de componentes externos y mensajes sintéticos. Esa evidencia delimita qué funciones pueden inspeccionarse y qué casos de software pueden reproducirse. No demuestra instalación de sensores, actuación física, continuidad del cultivo ni detección de casos locales. Por ello, el procedimiento distinguirá implementación inspeccionada, prueba de software documentada, evaluación con información externa y ensayo físico acreditado. Cada resultado futuro conservará su estado de procedencia.

La Tabla 11 presenta las fases propuestas y las condiciones para avanzar. Sus criterios son decisiones operativas de este protocolo. El investigador asumirá el registro técnico; el responsable del recinto autorizará las operaciones; y un evaluador competente en el dominio agronómico participará en la definición de signos y etiquetas cuando se disponga de su colaboración. El tutor revisará la coherencia académica del protocolo. [DATO PENDIENTE DE VERIFICACIÓN: personas designadas y responsabilidades aceptadas — acta de coordinación y autorización del ensayo].

**Tabla 11**
*Fases propuestas para producir evidencia de evaluación del prototipo*

| Fase | Entrada y actividad principal | Producto verificable | Condición para avanzar |
| --- | --- | --- | --- |
| Delimitación | Objetivos provisionales, acceso al recinto y recursos; fijar alcance, permisos y responsables. | Protocolo fechado y registro de pendientes. | Caso, periodo y operaciones autorizados; decisiones esenciales resueltas. |
| Preparación instrumental | Equipos identificados; verificar montaje, medición, reloj y resguardo de datos. | Fichas instrumentales y registro de comprobaciones. | Seguridad y correspondencia entre magnitudes y señales verificadas. |
| Integración y pruebas previas | Configuración identificada; comprobar adquisición, control, almacenamiento y alertas. | Registro de pruebas y lista de incidencias. | Fallos críticos corregidos o alcance restringido explícitamente. |
| Registro ambiental y contraste térmico | Ventanas y condiciones acordadas; observar series y ejecutar la secuencia autorizada. | Registros originales, bitácora y cambios de condición. | Cobertura e incidencias documentadas; ventanas clasificables. |
| Evaluación visual | Imágenes autorizadas, clases y anotación independiente; separar conjuntos y seguir casos. | Manifiesto de imágenes, etiquetas y eventos enlazados. | Procedencia, agrupamiento y referencia de cada caso comprobables. |
| Cierre y análisis | Evidencia preservada; revisar integridad y aplicar criterios predefinidos. | Base analítica trazable y relación de limitaciones. | Cada indicador puede reconstruirse o se declara no estimable. |

La delimitación se cerrará antes de iniciar la recolección confirmatoria. Se consignarán los objetivos utilizados, las unidades, el periodo, los criterios de inclusión y las modificaciones respecto de versiones previas. Esta versión del capítulo constituye un protocolo condicionado por información todavía pendiente. La falta de un perfil aprobado impide presentar como definitivas las decisiones sobre lugar, duración y población. Los aspectos que dependan de esos datos permanecerán identificados, mientras las actividades independientes podrán prepararse y verificarse sin atribuir ejecución al ensayo.

Durante la preparación instrumental se asignará una identidad a cada sensor y se describirán posición, medio observado, alimentación y magnitud registrada. El vocabulario metrológico distingue calibración y ajuste; disponer de una salida digital o modificar una constante no equivale a establecer una relación con una referencia y sus incertidumbres (Joint Committee for Guides in Metrology [JCGM], 2012). En consecuencia, una comparación simultánea disponible se documentará con su procedimiento y alcance. Si no se cuenta con una referencia apropiada, se describirá la señal y su estabilidad, manteniendo pendiente la evaluación de concordancia.

La integración previa se realizará inicialmente sin atribuir significado agronómico a los valores de prueba. Se comprobará que una lectura identificada conserve su magnitud, unidad y tiempo al atravesar adquisición, transmisión y almacenamiento. También se verificará qué sucede ante sensor inválido, comunicación interrumpida y observación visual caducada. Las pruebas programadas ofrecen escenarios para esa comprobación; sus resultados solo podrán citarse como ejecuciones cuando se conserven fecha, configuración y reporte. El comportamiento ante fallos físicos requerirá un ensayo propio y seguro.

Para el registro ambiental se fijará una frecuencia esperada y se contrastará con los intervalos efectivamente observados. La configuración inspeccionada contiene periodos de control y de telemetría diferentes; esa diferencia obliga a distinguir frecuencia de cálculo, lectura, publicación y persistencia. No se interpretará una publicación por segundo como prueba de recepción continua. Cada inicio, reinicio y cierre quedará en bitácora, de modo que los intervalos sin información puedan reconstruirse sin completar artificialmente el registro.

El contraste térmico se preparará después de identificar la condición de manejo de referencia y las posibilidades del recinto. Cada ventana tendrá condición, consigna común, comienzo, final y circunstancias observables. Se documentarán ventilación manual, riego, apertura del recinto y perturbaciones relevantes. Una modificación de configuración durante la ventana se registrará como desviación y delimitará su interpretación. [DATO PENDIENTE DE VERIFICACIÓN: manejo de referencia, secuencia, duración y estabilización de las ventanas — protocolo térmico revisado y bitácora del piloto]. El capítulo no presupone que esas ventanas ya existan.

En la evaluación visual se comprobará primero la correspondencia entre las clases propuestas, las clases del modelo disponible y la referencia que pueda obtenerse. La documentación técnica considera objetivos foliares e insectos; esa amplitud requiere instrumentos de anotación diferentes y no acredita un modelo válido para todas las clases. Antes de evaluar se fijarán tarea, versión del modelo, reglas de coincidencia y conjunto reservado. La configuración quedará congelada para ese conjunto; cualquier modificación posterior se reconocerá como una nueva evaluación.

La cadena integrada se comprobará mediante la asociación de mediciones, decisiones y avisos pertenecientes al mismo periodo. La predicción visual conservará su condición de observación derivada, con identidad de imagen y modelo; no reemplazará la etiqueta independiente. Las alertas ambientales y visuales se distinguirán para evitar atribuir a la imagen una decisión originada únicamente por una regla climática. Si se combinan ambas fuentes, quedará documentada la versión de la regla y su entrada efectiva.

La Figura 6 representa la secuencia propuesta de preparación, observación y análisis. La documentación de cada fase permitirá decidir si existen condiciones para avanzar o si se requiere una nueva comprobación. Las revisiones del prototipo antes de congelar la configuración constituirán preparación; los ajustes realizados después se registrarán como cambios del ensayo. Los productos de cierre conservarán esa diferencia y permitirán relacionar cada conclusión del Capítulo IV con la configuración evaluada.

**Figura 6**
*Flujo propuesto de preparación y evaluación del prototipo*

![Figura 6: esquema metodológico propuesto](assets/figura-6.png)



## 3.4 Planteamiento del estudio

El estudio se delimitará al comportamiento del prototipo y a la evidencia que pueda obtenerse bajo condiciones documentadas. La adopción tecnológica, la rentabilidad productiva y la eficacia agronómica requerirían preguntas e instrumentos adicionales y quedan fuera de esta evaluación. El planteamiento siguiente especifica las condiciones de selección, las unidades y las técnicas necesarias para responder los tres objetivos provisionales. Su aplicación dependerá de la confirmación del caso y del protocolo antes de la recolección.

### 3.4.1 Tipo de estudio (Investigación o diseño)

La investigación tendrá finalidad aplicada, porque utilizará fundamentos de instrumentación, control y visión computacional para evaluar un artefacto dirigido a una necesidad delimitada. Su enfoque será cuantitativo: las observaciones principales serán magnitudes ambientales, tiempos, estados, clases y coincidencias entre predicción y referencia. La bitácora contextualizará esas observaciones. Su uso no convierte el estudio en una investigación mixta, pues no se propone un análisis cualitativo autónomo con participantes, categorías y procedimientos propios.

El alcance será descriptivo y exploratorio. Se describirán continuidad del registro, comportamiento térmico y desempeño visual dentro de las condiciones observadas. Se explorará su relación operativa en el prototipo integrado, conservando las restricciones del caso. No se presupone una mejora demostrada ni se atribuirán cambios de rendimiento del cultivo a la intervención. Esa pretensión exigiría medición productiva, control de factores agronómicos y un diseño específico que los insumos disponibles no acreditan.

Se propone un caso técnico acotado con observaciones longitudinales. Runeson y Höst (2009) presentan el estudio de caso como una estrategia pertinente para investigar fenómenos contemporáneos en contexto y advierten que sus conclusiones causales difieren de las de un experimento controlado. Esta distinción fundamenta la decisión de describir el módulo y conservar evidencia de sus condiciones. El seguimiento permitirá reconstruir secuencias, interrupciones y evolución de casos visuales, sin convertir observaciones sucesivas en unidades independientes.

El componente térmico incorporará una intervención técnica planificada mediante condiciones de manejo. Por tanto, el conjunto no se definirá como observación sin manipulación. Tampoco se calificará como experimento aleatorizado o cuasiexperimento ya establecido: faltan comparador, secuencia y replicación verificables. La clasificación definitiva del contraste dependerá de esas decisiones. Mientras no se resuelvan, se propone una comparación descriptiva entre periodos del caso, con registro de posibles diferencias de contexto y dependencia temporal.

La temporalidad será prospectiva para la recolección local pendiente. La revisión documental y del software antecede a ese seguimiento, pero no aporta por sí misma una serie longitudinal del cultivo. Las imágenes externas permitirán un piloto separado si cuentan con procedencia y condiciones de uso; sus resultados describirán ese conjunto. La posibilidad de generalización se limitará al razonamiento sobre mecanismos y condiciones semejantes, sin estimar la situación de todos los invernaderos, variedades o zonas productoras.

### 3.4.2 Criterios de inclusión

El caso físico deberá permitir identificar un módulo destinado al cultivo de papa bajo invernadero, su responsable y las condiciones de acceso. Se requerirá autorización para instalar u observar equipos, registrar el manejo y preservar evidencia. La disponibilidad de energía y comunicación se describirá tal como exista; una limitación técnica podrá formar parte del caso si queda registrada y no impide la seguridad. La incorporación no dependerá de que el prototipo alcance un desempeño favorable.

Los periodos ambientales se incorporarán cuando tengan comienzo, final, frecuencia esperada y configuración reconocibles. Las lecturas deberán enlazarse con una fuente, una magnitud y una marca temporal interpretable. Una ventana podrá conservarse para estudiar pérdidas aun cuando no reúna cobertura suficiente para calcular desempeño térmico. Esta distinción permitirá emplear el mismo periodo en la evaluación de continuidad y restringirlo en otro análisis sin contradicción.

Para el contraste térmico se requerirá identidad de la condición aplicada, consigna, registro de actuación y criterios comparables de observación. La disponibilidad de información sobre perturbaciones determinará qué comparaciones son defendibles. El registro de temperatura exterior, si puede incorporarse con instrumentación identificada, aportará contexto; su ausencia no se suplirá con condiciones meteorológicas supuestas. [DATO PENDIENTE DE VERIFICACIÓN: variables contextuales medibles y recursos para registrarlas — inspección del recinto y ficha instrumental].

Las imágenes se incluirán cuando exista procedencia, permiso o licencia aplicable, identidad de caso y posibilidad de anotación conforme a la tarea acordada. Se conservarán casos sin signos para estudiar falsas alertas. Para valorar oportunidad local, el caso deberá disponer además de observaciones sucesivas y referencia independiente sobre aparición del signo. La selección quedará documentada antes de consultar las predicciones del conjunto reservado.

### 3.4.3 Criterios de exclusión

Se excluirán del análisis local las series generadas por simulación, demostración o reconstrucción retrospectiva sin observación física, aunque podrán integrar análisis técnicos separados. También se excluirán del contraste térmico ventanas con intervenciones incompatibles entre condiciones, cambio de consigna no contemplado o imposibilidad de identificar el manejo aplicado. Esa exclusión afectará la pregunta térmica; el periodo podrá seguir siendo pertinente para describir disponibilidad, fallos o recuperación del sistema.

En visión se excluirán de la evaluación reservada imágenes utilizadas para ajustar el modelo o seleccionar sus parámetros, así como copias y capturas estrechamente relacionadas con casos presentes en entrenamiento. Las imágenes sin autorización de uso no se incorporarán. Los ejemplos cuyo contenido no admita una etiqueta defendible podrán clasificarse como no evaluables para identificación, conservando su número y motivo. No se transformarán automáticamente en casos negativos ni se sustituirá la referencia por la predicción.

Durante el procesamiento, la eliminación analítica de una lectura requerirá una causa verificable: estructura ilegible, identidad irresoluble, duplicación confirmada o error de adquisición documentado. El registro original permanecerá preservado. Un valor extremo no se eliminará por apartarse de la tendencia; podría representar una perturbación real o una falla que interesa al estudio. La clasificación se apoyará en el estado instrumental y la bitácora, y cualquier corrección conservará el valor de origen y su justificación.

Las interrupciones no desaparecerán del denominador de completitud mediante depuración. Se informarán registros esperados, recibidos, duplicados, inválidos y utilizables según el criterio previamente fijado. Las retiradas de plantas, cambios de equipo y suspensiones de seguridad quedarán registradas con fecha y consecuencia sobre cada indicador. Si una pérdida impide calcular una comparación, esta se declarará no estimable. La decisión evita convertir una muestra depurada en una representación artificialmente continua del ensayo.

### 3.4.4 Población y muestra

El dominio de interés comprenderá la operación del prototipo en el módulo y periodo que se confirmen, junto con los casos visuales elegibles asociados al cultivo delimitado. No se definirá como población a todos los registros que produzca el sistema sin especificar dónde y cuándo. La población accesible dependerá del recinto autorizado, las plantas efectivamente identificadas, las oportunidades de observación y la duración disponible. [DATO PENDIENTE DE VERIFICACIÓN: módulo, cantidad de plantas, variedades, procedencia y periodo de seguimiento — inventario del cultivo y acta de delimitación].

La selección del caso será intencional por su pertinencia y factibilidad documentada. Se aplicarán cinco criterios operativos propuestos para este trabajo: correspondencia estructural con un cultivo de papa bajo invernadero; complejidad acotada que permita identificar componentes y manejo; documentación verificable de configuración y observaciones; relación directa con los tres objetivos; y acceso autorizado compatible con el seguimiento. Estos criterios deberán registrarse en una ficha de selección. La ficha permitirá justificar por qué el recinto resulta pertinente y qué limitaciones condicionan su observación.

La Tabla 12 diferencia las unidades para evitar una única definición de muestra que confunda filas, plantas y periodos. Una lectura será una observación, mientras una ventana del módulo resumirá un estado térmico compartido. La condición de control se asignará al nivel físico en que pueda intervenirse; si todo el recinto comparte actuación, la asignación corresponderá al recinto-periodo. Las plantas dentro de ese ambiente no constituyen réplicas térmicas independientes.

**Tabla 12**
*Unidades propuestas de observación, análisis y asignación por objetivo*

| Objetivo | Unidad de observación | Unidad analítica | Nivel de asignación o agrupamiento |
| --- | --- | --- | --- |
| OE1: calidad ambiental | Lectura identificada por sensor y tiempo. | Serie del sensor dentro de una ventana definida. | Sensor y módulo; observaciones repetidas en el tiempo. |
| OE2: regulación térmica | Temperatura, consigna y actuación con su tiempo. | Módulo-periodo bajo una condición identificada. | Módulo o recinto-periodo donde actúe el manejo; pendiente de confirmar. |
| OE3: identificación visual | Imagen o región anotada, según la tarea. | Imagen evaluable y resumen por caso o clase. | Agrupamiento por planta, hoja, trampa o secuencia de captura identificable. |
| OE3: oportunidad local | Inspección y alerta enlazadas con el mismo caso. | Caso seguido desde observación sin signo hasta referencia y aviso. | Caso biológico observado; capturas sucesivas dependientes. |

Se buscará conservar el censo de registros programados durante los periodos elegibles. Ello permitirá conocer la cobertura real, pero no convierte cada lectura en una réplica experimental. El número de ventanas se definirá considerando acceso, respuesta térmica, estabilización y posibilidad de alternar condiciones sin afectar la seguridad. Una frecuencia alta puede mejorar la descripción temporal dentro de una ventana; no sustituye la repetición independiente del contraste.

Para las imágenes se aplicará selección por casos con procedencia conocida. La partición se realizará por grupos biológicos o de captura identificables, de modo que imágenes de una misma hoja, planta o secuencia no se distribuyan indiscriminadamente entre entrenamiento y prueba. Los porcentajes de reparto propuestos en documentación técnica se consideran alternativas pendientes de justificación. El conjunto reservado se cerrará antes de ajustar umbrales con resultados de prueba. Las imágenes públicas y locales conservarán manifiestos separados, aun cuando se compartan clases.

No se aplicará una fórmula de tamaño muestral para estimar proporciones poblacionales a un caso seleccionado intencionalmente con observaciones dependientes. Tampoco se fijará un número de casos positivos que el cultivo deba producir. Se informarán tamaños efectivos por objetivo, clase y condición una vez confirmados. Si se planteara inferencia posteriormente, requeriría justificar independencia, variabilidad y tamaño al nivel de asignación pertinente antes del ensayo. En el estado actual, la amplitud del seguimiento condicionará la precisión descriptiva y los límites del caso.

### 3.4.5 Técnicas de recolección de datos

La recolección combinará observación instrumental, pruebas técnicas estructuradas y revisión documental. Cada técnica se concretará en instrumentos con entradas y salidas identificables, según la Tabla 13. La observación de la interfaz servirá para comprobar presentación y navegación; los valores analíticos se obtendrán del registro original contrastado con la fuente correspondiente. Una captura de pantalla aislada no acreditará continuidad ni demostrará la causa de una actuación.

**Tabla 13**
*Técnicas, instrumentos y evidencia prevista para la recolección*

| Técnica | Instrumento propuesto | Aplicación y evidencia esperada | Control de calidad |
| --- | --- | --- | --- |
| Observación instrumental | Sensores identificados y registro temporal. | Adquisición ambiental y conservación de lecturas originales. | Identidad, unidad, estado, intervalos y cotejo con referencia disponible. |
| Observación estructurada | Bitácora de manejo y ficha de ventana. | Aperturas, riego, cambios de condición e incidencias. | Fecha, responsable y descripción de la intervención. |
| Prueba técnica | Banco de casos y reporte de ejecución. | Respuesta ante entradas válidas, fallos y recuperación. | Configuración, procedencia sintética o física y repetición documentadas. |
| Captura y anotación visual | Cámara identificada, ficha de caso y herramienta de etiquetado. | Imágenes, referencia independiente y seguimiento de signos. | Procedencia, tarea, reglas de anotación y desacuerdos conservados. |
| Auditoría de eventos | Registro de captura, predicción y emisión del aviso. | Enlace temporal de la alerta con su observación. | Relojes, identificadores, duplicados y límites de cada intervalo. |
| Análisis documental | Ficha de extracción y manifiesto de datos. | Configuración, permisos, versiones y decisiones del protocolo. | Autoría o procedencia verificable y control de modificaciones. |

La ficha instrumental contendrá modelo, identidad, ubicación, fecha, magnitud, unidad y procedimiento de comprobación. La señal del sensor de sustrato se conservará en su escala disponible hasta disponer de una relación de calibración defendible. No se denominará porcentaje de humedad volumétrica a una transformación arbitraria entre extremos electrónicos. Para las magnitudes con referencia se documentarán simultaneidad y condiciones de comparación. [DATO PENDIENTE DE VERIFICACIÓN: instrumentos de referencia, certificados o procedimiento de cotejo — fichas y constancias metrológicas disponibles].

La anotación visual se realizará sin mostrar al evaluador la predicción reservada. Se fijará si la tarea requiere etiqueta de imagen o localización de regiones; Padilla et al. (2021) muestran que los formatos de anotación y las métricas empleadas condicionan la comparación de detectores. Si se cuenta con un segundo evaluador, los desacuerdos se conservarán antes de su resolución. Su ausencia limitará la independencia verificable de la referencia y deberá declararse, sin reemplazarla por una supuesta validación experta.

Para estudiar oportunidad se relacionarán la última inspección sin signo, la primera inspección con signo elegible y la primera alerta correcta del mismo caso. Si la aparición solo puede situarse entre inspecciones, se mantendrá ese intervalo. La demora de procesamiento se medirá mediante extremos temporales técnicos y se informará separadamente. Sin casos elegibles o sin referencia temporal suficiente, la oportunidad local será no estimable; las pruebas con imágenes externas solo describirán reconocimiento y latencia en ese entorno.

El control de calidad se basará en trazabilidad de mediciones, repetibilidad de procedimientos, conservación de incidencias e independencia de la anotación cuando sea viable. No corresponde aplicar consistencia interna de cuestionarios a sensores ni presentar una revisión informal como juicio de expertos validado. Antes de iniciar el seguimiento se confirmarán autorización del recinto y derechos de uso de imágenes. Se evitará registrar personas o identificadores ajenos al estudio; cualquier captura incidental se tratará antes de difusión, conservando únicamente la evidencia necesaria para reproducir el análisis.


## 3.5 Parámetros de evaluación (según objetivos)

La evaluación seguirá los tres objetivos específicos del Capítulo I tomado como referencia provisional. El primer objetivo corresponde a la calidad del registro; el segundo, al contraste de regulación térmica; y el tercero, a la identificación visual y oportunidad de alertas. Esta secuencia conserva las definiciones del Capítulo II y establece qué datos permitirán responder cada pregunta. Si un denominador esperado o una duración evaluable es cero, el indicador correspondiente se declarará no estimable y se explicará la ausencia de soporte; no se asignará cero como resultado. Los indicadores se presentan como procedimientos previstos: su inclusión en una matriz no acredita mediciones locales ni anticipa resultados favorables.

Para evitar que una misma cifra represente fenómenos diferentes, se distinguirán el valor físico observado, la integridad de su registro, la respuesta del controlador y la interpretación visual. Una recepción completa de mensajes puede coexistir con mediciones sesgadas; una temperatura próxima a la consigna puede corresponder a un periodo exterior favorable; y una alerta rápida puede carecer de identificación correcta. Por ello, las dimensiones se evaluarán de forma complementaria y conservarán sus denominadores, condiciones y fuentes de referencia.

### 3.5.1 Continuidad y calidad del registro

El primer objetivo específico (OE1) comprende temperatura del aire, humedad relativa y humedad del sustrato. La Tabla 14 organiza su medición sin atribuir al dispositivo una exactitud instalada que todavía no se ha acreditado. La comparación simultánea con una referencia permitirá describir diferencias bajo las condiciones observadas. El término calibración se reservará para un procedimiento documentado con referencias e incertidumbres identificadas, siguiendo la distinción metrológica entre calibración y ajuste (Joint Committee for Guides in Metrology [JCGM], 2012). Un ajuste de escala efectuado en el prototipo no constituirá por sí mismo trazabilidad metrológica.

**Tabla 14**
*Operacionalización de la continuidad y calidad del registro: OE1*

| Parámetro | Definición conceptual y tipo | Definición operacional, indicador y escala | Procedimiento, criterio y estado |
|---|---|---|---|
| Integridad del registro | Calidad informacional del seguimiento, según la definición operacional del Capítulo II. Variable de respuesta descriptiva; sin tratamiento causal propio. | Completitud: C = 100 × Nᵥ/Nₑ. Nᵥ: registros únicos válidos; Nₑ: registros esperados en la ventana prevista. Porcentaje, escala de razón. | Contabilizar por sensor y punto de recepción. Conservar duplicados identificados en el original. Frecuencia efectiva y calendario pendientes de verificación. |
| Continuidad | Disponibilidad temporal del seguimiento, definida en el Capítulo II. Dimensión temporal. | Cobertura: K = 100 × Dᵥ/Dₚ. Dᵥ: duración respaldada por intervalos válidos; Dₚ: duración prevista. Porcentaje, escala de razón. | Unir intervalos evaluables sin superposición; no cubrir interrupciones largas. Tolerancia máxima entre observaciones y meta de cobertura pendientes de justificación. |
| Correspondencia temporal | Relación entre el instante del fenómeno registrado y el de su recepción. Dimensión de sincronización. | Diferencia entre tiempo de recepción y captura, cuando los relojes sean comparables. Segundos, escala de intervalo. | Registrar origen del reloj, sincronización y reinicios. Sin sincronización acreditada, describir recepción y declarar no estimable el retraso absoluto entre equipos. |
| Concordancia instrumental | Relación entre indicaciones y valores de referencia bajo condiciones definidas; fundamento metrológico: JCGM (2012). | Diferencia dᵢ = xᵢ − rᵢ en pares simultáneos. °C, puntos porcentuales de humedad relativa o escala relativa del sustrato, según magnitud; diferencias en escala de intervalo. | Referencia identificada, proximidad, tolerancia de emparejamiento y condiciones registradas. Sin referencia disponible: no estimable. No denominar humedad volumétrica al índice relativo sin calibración. |


El calendario esperado se fijará antes de observar los fallos. Se identificarán el inicio y final de cada ventana y el intervalo de adquisición o publicación que corresponda al punto evaluado. El control local y la publicación de telemetría tienen funciones distintas; sus frecuencias configuradas no se utilizarán como si fueran frecuencias medidas. Cada ventana se representará mediante límites temporales inequívocos, incluyendo el extremo inicial y excluyendo el final para impedir doble conteo entre ventanas consecutivas. Los cambios de configuración abrirán segmentos diferenciados.

Cada oportunidad esperada admitirá como máximo una lectura válida; se definirá la asignación a intervalos temporales antes del ensayo y se contabilizarán aparte las lecturas adicionales. Una misma lectura no cubrirá dos oportunidades. La expresión «tiempo evaluable» del Capítulo II requiere precisar el denominador antes de la campaña. En este protocolo se propone fijar la ventana programada, de modo que las pérdidas técnicas permanezcan en el balance; su confirmación deberá constar en la versión académica aprobada. La completitud contará oportunidades de registro; la cobertura representará tiempo respaldado por observaciones aceptables. Las interrupciones no reducirán retroactivamente la duración prevista. Se informarán por separado duración prevista, duración evaluable y longitud de los vacíos. Antes del ensayo se resolverá [DATO PENDIENTE DE VERIFICACIÓN: calendario de adquisición y publicación, tolerancia de correspondencia y separación temporal admisible — configuración del ensayo y protocolo aprobado]. La humedad del sustrato conservará su escala relativa mientras no se documente una conversión validada para el material utilizado.

### 3.5.2 Desempeño de la regulación térmica

El segundo objetivo específico (OE2) se abordará mediante periodos comparables del mismo módulo o unidades cuya equivalencia pueda justificarse. La condición de manejo será el factor de comparación; la temperatura y su error serán respuestas observadas. Consigna, estado inicial, características del recinto y condiciones externas relevantes se documentarán como controles o covariables de contexto. Su simple registro no equivale a un control experimental completo. La Tabla 15 delimita los parámetros y los requisitos que condicionan su interpretación.

**Tabla 15**
*Operacionalización del contraste de regulación térmica: OE2*

| Parámetro | Definición conceptual y tipo | Definición operacional, indicador y escala | Procedimiento, criterio y estado |
|---|---|---|---|
| Condición de manejo | Factor de comparación: manejo de referencia frente a condición integrada. Variable explicativa prevista, nominal. | Identificador de condición, periodo, secuencia y configuración. | Comparador, asignación, estabilización y arrastre pendientes. Ninguna condición se denominará control experimental sin diseño documentado. |
| Seguimiento térmico | Desviación entre temperatura y consigna; fundamento de realimentación y evaluación: Skogestad (2003). Variable de respuesta. | eᵢ = Tᵢ − rᵢ; IAEᵥ ≈ Σ[(abs(eᵢ)+abs(eᵢ₊₁))/2]Δtᵢ; Eₜ = IAEᵥ/Dᵥ. Unidades: °C, °C·s y °C, respectivamente; error firmado en escala de intervalo y magnitudes absolutas en escala de razón. | Integrar solo intervalos válidos dentro de ventanas comparables. Consigna y adopción de Eₜ pendientes del protocolo; no trasladar valores de simulación al cultivo. |
| Permanencia térmica | Tiempo dentro o fuera de un intervalo fundamentado para el contexto del estudio. Respuesta temporal. | Duración fuera del intervalo y proporción respecto del tiempo evaluable. Segundos y porcentaje, escala de razón. | Límites agronómicos y regla de reconstrucción entre lecturas pendientes. Umbrales de alarma configurados no sustituyen ese fundamento. |
| Respuesta dinámica | Evolución ante una perturbación comparable, con retardo y respuesta transitoria; Skogestad (2003). | Trayectoria del error y duración de recuperación bajo criterio predefinido. °C y segundos; error firmado de intervalo y duración de razón; definición operacional condicionada. | Perturbación, intensidad, instante y banda de recuperación pendientes. Interrupción o ausencia de retorno: registrar censura, sin asignar tiempo cero. |


La normalización Eₜ = IAEᵥ/Dᵥ conserva la definición operacional propuesta en el Capítulo II y requiere adopción en el protocolo.

[ECUACIÓN: E_t = IAE_v / D_v]

El subíndice v identifica el tiempo válido y la integral calculada exclusivamente sobre él. La aproximación trapezoidal utilizará los valores absolutos del error en instantes consecutivos y la separación temporal realmente observada. La duración Dᵥ será la suma de esos mismos intervalos válidos, expresada en segundos. Se mantendrá así correspondencia entre numerador y denominador. El procedimiento interpola linealmente el error absoluto entre observaciones próximas; su precisión depende de la resolución temporal. No se integrará sobre vacíos que excedan el límite admisible, ni se supondrá que el actuador o la temperatura mantuvieron durante ellos el último valor recibido.

Un menor Eₜ describirá menor desviación media absoluta dentro de las condiciones y duraciones evaluadas. Esa diferencia no demostrará, por sí sola, superioridad general del sistema ni beneficio productivo. Si las coberturas o condiciones iniciales difieren sustancialmente, se presentarán ambas trayectorias con sus limitaciones y se evitará resumirlas como un contraste equivalente. El tiempo fuera del intervalo y la recuperación solo se estimarán cuando se resuelva [DATO PENDIENTE DE VERIFICACIÓN: consigna común, intervalo térmico fundamentado, comparador, ventanas, estabilización y perturbaciones admisibles — protocolo y revisión agronómica].

La Figura 7 distingue los periodos que se pretende comparar y las condiciones comunes que deberán comprobarse. El esquema no representa un orden de aplicación ya definido ni acredita asignación aleatoria.

**Figura 7**
*Esquema propuesto del contraste térmico por periodos*

![Figura 7: esquema metodológico propuesto](assets/figura-7.png)

### 3.5.3 Identificación visual y oportunidad de alertas

El tercer objetivo específico (OE3) exige distinguir identificación correcta, funcionamiento del circuito de alertas y oportunidad respecto de un signo observable. La taxonomía declarada contempla hojas sanas, signos de tizones e insectos asociados al cultivo, pero necesita confirmación para el escenario y el material realmente disponibles. Su presencia en una configuración no acredita casos etiquetados. Antes de evaluar se precisarán las clases, su definición observable y si la tarea consiste en clasificación de imágenes, detección de objetos o ambas. La Tabla 16 conserva esa distinción.

**Tabla 16**
*Operacionalización de la identificación visual y oportunidad: OE3*

| Parámetro | Definición conceptual y tipo | Definición operacional, indicador y escala | Procedimiento, criterio y estado |
|---|---|---|---|
| Identificación visual | Concordancia entre predicción y referencia anotada, conforme al Capítulo II y Padilla et al. (2021). Respuesta de clasificación o detección. | Precisión = VP/(VP+FP); sensibilidad = VP/(VP+FN). Proporciones por clase, escala de razón. Precisión promedio (AP) y su media entre clases (mAP) solo con protocolo de detección definido. | Anotación independiente; unidad y emparejamiento predefinidos. Clases, umbral de confianza e intersección sobre unión pendientes. Datos locales y pesos entrenados no acreditados. |
| Latencia técnica | Tiempo transcurrido entre captura y emisión verificable de alerta, definido operacionalmente en el Capítulo II. Respuesta temporal. | L = t(alerta) − t(captura). Segundos, escala de razón cuando los relojes lo permiten. | Vincular captura, inferencia y alerta por identificador. Distinguir procesamiento, transporte y visualización. Sin trazabilidad temporal: no estimable. |
| Oportunidad local | Relación de una alerta correcta con la aparición observable del signo, según el Capítulo II. Respuesta temporal por caso. | Registrar O−: última observación negativa; O+: primera positiva; A: alerta vinculada. Diferencias A−O+ y A−O− acotan el desfase temporal, en escala de intervalo. | Seguimiento independiente del mismo caso y calendario de observación. Sin casos elegibles o referencia suficiente: oportunidad local no estimable. Criterio de utilidad temprana pendiente. |
| Contexto y procedencia | Condiciones que delimitan la interpretación, sin tratamiento causal acreditado. Variables de control y estratificación. | Origen local, externo o sintético; planta, sesión, caso y partición. Escalas nominales. | Separar evaluación local del piloto externo; agrupar imágenes relacionadas antes de particionar y aumentar. Una caja no mide superficie lesionada ni severidad agronómica. |


[ECUACIÓN: Precisión = VP/(VP+FP); Sensibilidad = VP/(VP+FN)]

VP representa verdaderos positivos; FP, falsos positivos; y FN, falsos negativos. Los conteos se reconstruirán con las reglas de coincidencia y la unidad de análisis acordadas.

En detección, cada predicción se asociará como máximo a una anotación de la misma clase mediante una regla preestablecida de coincidencia espacial. Las detecciones adicionales sobre el mismo objeto no incrementarán los verdaderos positivos. En clasificación se evaluará la etiqueta de la imagen con su referencia y no se importará automáticamente la interpretación de métricas de localización. La precisión promedio requerirá declarar su definición, clases incluidas y umbral o conjunto de umbrales de intersección sobre unión (Padilla et al., 2021). Todo denominador nulo se informará como no estimable, acompañado del conteo que explica esa condición.

El instante de aparición del signo generalmente estará comprendido entre O− y O+, no necesariamente coincidirá con la primera fotografía positiva. Por eso se conservarán ambas observaciones y su separación. Sin una última observación negativa no se obtendrá un intervalo cerrado de aparición. La latencia del procesamiento podrá medirse aunque no exista seguimiento agronómico suficiente; ese resultado no autorizará a afirmar detección temprana. La Tabla 17 resume las salidas que deberán mantener esta separación en el Capítulo IV.

**Tabla 17**
*Matriz de consistencia entre objetivos, parámetros y salidas previstas*

| Objetivo específico | Pregunta operativa y constructo | Evidencia exigida | Salida prevista y límite |
|---|---|---|---|
| OE1. Caracterizar continuidad y calidad del registro | ¿Qué proporción del calendario y del tiempo queda respaldada, y con qué concordancia? | Telemetría fechada, calendario esperado, registro de fallos y referencia simultánea cuando exista. | Completitud, cobertura, vacíos y diferencias por sensor; sin exactitud instalada inferida. |
| OE2. Comparar desempeño de regulación térmica | ¿Cómo difiere el error entre condiciones comparables? | Consigna, condiciones, secuencia, temperatura y perturbaciones documentadas. | Trayectorias e indicadores por periodo; contraste descriptivo mientras falte replicación defendible. |
| OE3. Estimar identificación y oportunidad | ¿Qué se identifica correctamente y cuándo se alerta frente a signos independientes? | Imágenes y anotaciones, particiones por grupo, eventos de alerta y seguimiento de casos. | Métricas por clase, latencia y oportunidad solo si es estimable; piloto externo separado. |


## 3.6 Procesamiento y análisis de datos

El procesamiento se organizará como una cadena reproducible desde el registro original hasta las tablas y representaciones del Capítulo IV. Se conservarán por separado evidencia documental, configuración, ejecución de software, simulación, datos externos y medición local. Esta separación permitirá conocer qué tipo de afirmación sostiene cada producto. Un resultado generado con datos sintéticos servirá para comprobar el procedimiento dentro de ese escenario; no se incorporará como observación del invernadero.

### 3.6.1 Integración, identificación y conservación

Antes de calcular indicadores se elaborará un registro de procedencia con identificador del ensayo, origen, fecha, responsable, instrumento y estado de verificación. Los originales se preservarán sin edición; las correcciones se efectuarán sobre copias derivadas mediante un historial que indique motivo y transformación. La identificación del conjunto y su huella de integridad permitirán relacionar una tabla con los datos que la originaron. Esta cadena de evidencia es pertinente al estudio de sistemas en contexto, donde las conclusiones deben poder relacionarse con las observaciones y sus condiciones (Runeson & Höst, 2009).

La matriz temporal incorporará identificación del módulo y sensor, variable, unidad, lectura, tiempo de captura, tiempo de recepción, condición, consigna y marca de calidad cuando estén disponibles. Un campo ausente no se reconstruirá por conjetura. Los reinicios del dispositivo se identificarán como discontinuidades del reloj relativo. Se documentará la transformación entre hora local y referencia temporal común; las duraciones se calcularán con relojes comparables. Cuando solo exista tiempo de recepción, se explicitará esa limitación y no se estimará automáticamente el instante físico de medición.

La matriz visual incorporará procedencia, derechos de uso, planta o unidad observada, sesión, caso, anotación, partición, predicción y evento de alerta asociado. Los datos externos conservarán su licencia y condiciones originales. Las anotaciones se elaborarán sin consultar las predicciones que se evaluarán. Las discrepancias entre anotadores quedarán registradas y serán revisadas antes de cerrar la referencia, sin forzar acuerdos para mejorar la puntuación del modelo. [DATO PENDIENTE DE VERIFICACIÓN: identidad y competencia de los anotadores, guía definitiva y procedimiento de adjudicación — registros de anotación y revisión especializada].

### 3.6.2 Depuración y reglas de transformación

La depuración distinguirá registro ausente, inválido, repetido y válido. Una lectura extrema compatible con el fenómeno se conservará: no se descartará porque empeore el desempeño. Las reglas de invalidez atenderán a errores verificables del instrumento, unidades incompatibles, valores imposibles para su salida, tiempos incoherentes o corrupción. Cada exclusión llevará motivo. Los límites aceptados y cualquier transformación física deberán quedar fijados antes de analizar los resultados comparativos.

La deduplicación se apoyará en el identificador de captura, sensor y secuencia disponibles. Si dos registros comparten hora pero representan adquisiciones distintas, no se considerarán duplicados por esa coincidencia aislada. Cuando no exista identificador suficiente, se conservará la ambigüedad en el informe. La recepción repetida de un mismo mensaje no aumentará el numerador de completitud. Tampoco se sustituirán las ausencias por cero, porque ese valor produciría una observación física artificial y alteraría el error térmico.

Los intervalos válidos se construirán después de ordenar los registros y comprobar la cronología. La duración evaluable se calculará mediante su unión, sin contar dos veces solapamientos. La comparación con referencias empleará pares cuya separación respete una tolerancia predefinida, informando también pares descartados. Si se presenta una visualización regularizada, deberá distinguirse de la serie original. No se utilizará una interpolación de presentación para recuperar artificialmente cobertura o prolongar tramos evaluables.

En visión, la partición se efectuará por planta, caso o grupo de captura antes de aplicar aumentos. Los aumentos se aplicarán exclusivamente a originales del conjunto de entrenamiento y sus variantes permanecerán en ese conjunto; validación y prueba conservarán imágenes sin esos aumentos. Las capturas cercanas de la misma planta no se distribuirán libremente entre entrenamiento y prueba. La proporción previamente descrita en documentación técnica se tratará como propuesta hasta disponer del inventario real y su agrupación. El conjunto de prueba permanecerá reservado; la elección de umbrales y ajustes utilizará entrenamiento y validación.

### 3.6.3 Cálculo y preparación de salidas

La implementación analítica prevista empleará las herramientas y dependencias declaradas en materiales. Sus rangos declarados no se presentarán como versiones efectivamente instaladas. Antes de procesar un ensayo se registrarán versiones resueltas, configuración y reglas de cálculo. Las rutinas inspeccionadas de simulación térmica asumen una separación temporal fija, mientras que el protocolo de medición exige respetar los tiempos observados. Se comprobará por ello la concordancia del cálculo con intervalos irregulares, faltantes y denominadores antes de utilizarlo sobre evidencia local.

La documentación visual incluye valores ilustrativos establecidos de antemano. No se usarán como métricas obtenidas de un modelo. Para producir una estimación será necesario disponer de anotaciones y predicciones efectivas, conservar su correspondencia y reconstruir los conteos. Las imágenes geométricas generadas artificialmente comprobarán únicamente aspectos del flujo sintético. Su existencia o su separación por unidades artificiales no acreditará diversidad biológica ni generalización al cultivo.

Las salidas previstas se ordenan en la Tabla 18. Cada cuadro de resultados deberá mostrar universo elegible, observaciones aceptadas, exclusiones, tiempo evaluable y limitaciones pertinentes. Las representaciones temporales mostrarán interrupciones visibles, consigna y cambios de condición. Las matrices visuales incluirán soporte por clase para que una proporción elevada basada en pocos casos no se interprete como una evaluación amplia.

**Tabla 18**
*Cadena prevista de procesamiento y salidas para el Capítulo IV*

| Etapa | Entrada y transformación | Control de integridad | Salida prevista y estado |
|---|---|---|---|
| Incorporación | Telemetría, capturas, anotaciones, referencias y eventos identificados por procedencia. | Preservación del original, permisos e identificación del ensayo. | Inventario de conjuntos; evidencia local pendiente. |
| Validación | Verificación de unidades, relojes, identificadores y reglas de admisibilidad. | Marcas de invalidez, duplicación, ausencia y motivo de exclusión. | Balance de datos y vacíos por objetivo; procedimiento propuesto. |
| Integración temporal | Ordenamiento, emparejamiento y construcción de intervalos válidos. | No unir interrupciones inadmisibles ni reducir denominadores previstos. | Matriz temporal y cobertura del OE1; ejecución local pendiente. |
| Evaluación térmica | Error, integración temporal y contraste de ventanas elegibles. | Consigna y contexto comunes, duración evaluable y registro de cambios. | Trayectorias y Eₜ del OE2, si se aprueba; sin resultados locales acreditados. |
| Evaluación visual | Asociación entre anotaciones y predicciones, seguida de enlace con eventos. | Partición por grupo, referencia independiente y denominadores explícitos. | Métricas, latencia y oportunidad del OE3; oportunidad local no estimable actualmente. |
| Presentación | Resúmenes por unidad y periodo; organización OE1–OE3. | Correspondencia entre tabla, datos, método y alcance. | Tablas y gráficos del Capítulo IV; productos previstos, sin cifras anticipadas. |


La Figura 8 representa esta cadena como un procedimiento propuesto. Las ramas de cálculo conservarán la procedencia de sus datos y una salida de no estimabilidad cuando falten referencia o denominador; ninguna transformación completará artificialmente una interrupción.

**Figura 8**
*Cadena propuesta de conservación, validación y procesamiento*

![Figura 8: esquema metodológico propuesto](assets/figura-8.png)

## 3.7 Análisis estadístico (Diseño experimental)

Este apartado se adapta a un análisis descriptivo del módulo y sus periodos elegibles. Su inclusión permite declarar las condiciones necesarias para un contraste defendible y la forma de resumir las observaciones. No se dispone de una hipótesis académicamente aprobada ni de replicación local documentada que sustente inferencia. Por tanto, no se fijan hipótesis estadísticas, significación, potencia ni pruebas de comparación como si ya existiera un experimento ejecutado.

La condición de manejo constituirá el factor previsto del contraste térmico, con referencia e integración como niveles cuya realización deberá documentarse. El módulo durante un periodo bajo una condición será la unidad sobre la que recae la intervención; las lecturas serán observaciones repetidas. Si ambas condiciones se aplican sucesivamente en el mismo recinto, el cambio de periodo puede coincidir con cambios meteorológicos o del cultivo. Un número elevado de lecturas no transforma esa secuencia en múltiples réplicas independientes. Del mismo modo, las plantas de un mismo recinto comparten exposición térmica.

La adaptación es necesaria porque el problema central no se resuelve seleccionando otra prueba estadística. Una prueba sobre filas dependientes conservaría una unidad de replicación incorrecta. Primero deberán establecerse comparabilidad, asignación, repetición y estructura temporal. Los métodos de autocorrelación permiten examinar dependencia entre observaciones a distintos retardos; la ausencia de autocorrelación detectable tampoco demuestra por sí sola aleatoriedad completa (National Institute of Standards and Technology [NIST], s. f.). Esa revisión servirá para describir la serie, sin convertirla en autorización automática para inferir efectos.

Se presentarán duración prevista y evaluable, conteos, proporciones, mediana, cuartiles y extremos observados según la escala de cada indicador. La media y dispersión se interpretarán junto con la trayectoria temporal, especialmente cuando existan cambios de régimen. Los resúmenes se calcularán primero por periodo o caso y conservarán su identidad. Una diferencia entre condiciones se describirá con unidades físicas y contexto; no se acompañará de valores de probabilidad ni intervalos inferenciales construidos a partir de lecturas tratadas como independientes.

La sensibilidad del resumen se examinará mediante decisiones metodológicas justificadas, como la separación entre estabilización y evaluación o el límite admisible entre observaciones. Se conservará el cálculo principal y se explicará qué cambia bajo reglas alternativas plausibles. Estas comparaciones no se escogerán después para favorecer al sistema. Los fallos, periodos incompletos y casos sin referencia formarán parte del balance del estudio, aunque no permitan estimar todos los indicadores.

Para visión se mantendrán separados conteos por imagen, objeto y caso. Varias fotografías del mismo signo aportarán seguimiento, pero no equivaldrán a varios episodios independientes. Se reportará el número de plantas, sesiones y casos que sostienen cada evaluación cuando esa información exista. Sin referencia local suficiente, la oportunidad quedará no estimable; el desempeño con imágenes externas se limitará al dominio representado por ellas. Una asociación temporal entre alerta y signo no demostrará diagnóstico etiológico ni prevención del daño.

Una futura ampliación inferencial requerirá un protocolo adicional que justifique unidades independientes, replicación, secuencia o asignación, control del arrastre y análisis de la dependencia. También deberá precisar la hipótesis, el efecto de interés y los supuestos del modelo antes del cálculo de tamaño muestral. Mientras esas condiciones no se documenten, las conclusiones se restringirán a la factibilidad y al comportamiento observado del caso delimitado. Se conservará una cadena verificable entre evidencia y afirmación, conforme al rigor del estudio de caso en ingeniería de software (Runeson & Höst, 2009), sin extender resultados del prototipo a otros invernaderos o ciclos de cultivo.

# Referencias

[APA 7 genérico, pendiente de confirmar con el manual] Plantillas bibliográficas y sangría francesa conservadas provisionalmente.

Hevner, A. R. (2007). A three cycle view of design science research. Scandinavian Journal of Information Systems, 19(2), 87–92. https://aisel.aisnet.org/sjis/vol19/iss2/4/

Joint Committee for Guides in Metrology. (2012). International vocabulary of metrology – Basic and general concepts and associated terms (VIM) (3rd ed., JCGM 200:2012). Bureau International des Poids et Mesures. https://doi.org/10.59161/JCGM200-2012

National Institute of Standards and Technology. (s. f.). 1.3.3.1. Autocorrelation plot. En NIST/SEMATECH e-Handbook of Statistical Methods. https://www.itl.nist.gov/div898/handbook/eda/section3/autocopl.htm

Padilla, R., Passos, W. L., Dias, T. L. B., Netto, S. L., & da Silva, E. A. B. (2021). A comparative analysis of object detection metrics with a companion open-source toolkit. Electronics, 10(3), 279. https://doi.org/10.3390/electronics10030279

Runeson, P., & Höst, M. (2009). Guidelines for conducting and reporting case study research in software engineering. Empirical Software Engineering, 14, 131–164. https://doi.org/10.1007/s10664-008-9102-8

Skogestad, S. (2003). Simple analytic rules for model reduction and PID controller tuning. Journal of Process Control, 13, 291–309. https://doi.org/10.1016/S0959-1524(02)00062-8
