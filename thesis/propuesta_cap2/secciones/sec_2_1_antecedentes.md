## 2.1 Antecedentes y estado del arte

### 2.1.1 Estudios previos pertinentes

La convergencia entre el Internet de las Cosas (IoT), el control automático de procesos y la inteligencia artificial aplicada a la visión por computadora ha transformado la gestión de cultivos protegidos en el marco de la denominada Agricultura 4.0 (Liu et al., 2021). Para contextualizar científicamente el desarrollo de un prototipo integrado orientado al cultivo de papa (*Solanum tuberosum* L.) en invernadero, se examinaron investigaciones recientes y trabajos de referencia organizados en cuatro ejes temáticos: (a) control climático mediante IoT y algoritmos proporcionales-integrales-derivativos (PID) en invernaderos; (b) visión artificial aplicada a la detección de plagas y enfermedades en papa; (c) sistemas integrados que articulan sensórica IoT, actuación automática e inteligencia artificial; y (d) estudios desarrollados en Bolivia, la región andina y Latinoamérica.

#### a) Control climático IoT y regulación PID en invernaderos

El monitoreo y la regulación de variables microclimáticas bajo cubierta han evolucionado desde arquitecturas cableadas de alto costo hacia redes de sensores inalámbricos basadas en microcontroladores de bajo consumo y protocolos ligeros de telemetría. En una revisión sistemática sobre agricultura inteligente basada en IoT, Ayaz et al. (2019) analizaron la integración de sensores ambientales de temperatura, humedad relativa y humedad del sustrato con plataformas de comunicación inalámbrica, evidenciando que la disponibilidad continua de datos reduce la variabilidad térmica en ambientes protegidos, aunque advirtieron limitaciones recurrentes en la calibración de sensores de bajo costo y en la resiliencia ante interrupciones de conectividad. De forma complementaria, Farooq et al. (2020) compararon arquitecturas IoT por capas y protocolos de transporte en aplicaciones agrícolas, señalando que los esquemas basados en publicación/suscripción optimizan el ancho de banda y el consumo energético frente a peticiones HTTP tradicionales, pero destacaron que gran parte de los prototipos reportados se limitan al monitoreo pasivo sin cerrar el lazo de control físico.

Perez Rojas y Cortes (2007) desarrollaron modelación térmica y respuestas simuladas de control P, PI y PID, con sintonización de Ziegler–Nichols (pp. 61–71). El documento plantea una implementación posterior (p. 74); por ello no se le atribuye validación física ni superioridad cuantificada de error estacionario. Avanzando hacia la integración telemétrica, Wardihani et al. (2024) implementaron un sistema de monitoreo y control de parámetros de invernadero mediante el protocolo MQTT y nodos embebidos, logrando supervisión remota en tiempo real y accionamiento automatizado de ventilación y riego; sin embargo, la regulación se apoyó en umbrales discretos y careció de algoritmos de optimización dinámica para minimizar el sobrepaso térmico.

Para superar las oscilaciones propias del control todo-nada (On/Off) y las limitaciones del PID convencional frente a la inercia térmica y los retardos de transporte en invernaderos, Huang et al. (2024) propusieron un algoritmo PID de neurona única (*Single Neuron PID*, SNPID) ejecutado sobre un microcontrolador con sistema en tiempo real RT-Thread para regular temperatura y humedad en invernaderos hortícolas. Los autores demostraron una reducción significativa del error en estado estacionario y del tiempo de establecimiento frente al PID clásico; sin embargo, su arquitectura se concentró exclusivamente en la regulación climática y no incorporó mecanismos de detección visual de plagas ni modelos predictivos de riesgo fitopatológico.

#### b) Visión artificial para la detección de plagas y enfermedades en papa

La identificación automatizada de patologías foliares mediante aprendizaje profundo (*deep learning*) ha cobrado impulso como alternativa al diagnóstico visual manual, frecuentemente tardío y subjetivo. En un estudio fundacional, Mohanty et al. (2016) entrenaron redes neuronales convolucionales (CNN) sobre el conjunto de datos *PlantVillage* —que incluye imágenes de hojas de papa sanas y afectadas por tizón temprano y tardío—, alcanzando una exactitud de clasificación de 99,35 % en condiciones controladas; no obstante, los propios autores documentaron una caída drástica del desempeño al evaluar los modelos sobre fotografías capturadas en campo con fondos complejos e iluminación variable. Para abordar esta brecha de dominio, Singh et al. (2020) introdujeron el conjunto de datos *PlantDoc*, compuesto por imágenes adquiridas en entornos reales no controlados y anotadas mediante cajas delimitadoras a nivel de hoja completa, estableciendo una línea base realista para tareas de detección de enfermedades agrícolas en condiciones heterogéneas.

Con el auge de los detectores de una etapa, diversas investigaciones recientes han adaptado arquitecturas de la familia YOLO (*You Only Look Once*) específicamente para patologías en *Solanum tuberosum*. Li, Wu et al. (2024) desarrollaron una variante ligera basada en YOLOv5 que incorpora bloques ShuffleNetV2, atención por coordenadas y una red piramidal bidireccional (BiFPN) para detectar tizón tardío (*Phytophthora infestans*) en entornos agrícolas complejos, reportando un incremento de 3,22 % en precisión media promedio (mAP) respecto al modelo base. En la misma línea, Li, Chen et al. (2024) combinaron una arquitectura YOLOv5s mejorada —con convoluciones deformables, módulos de atención CBAM y función de pérdida WIoU— junto con una red de desenfoque inverso (SRN-DeblurNet) para procesar imágenes de campo de tizón tardío en papa, logrando una precisión de 90,3 % y mayor robustez ante oclusiones y movimiento. Pese a sus avances métricos, ambos trabajos operan de manera aislada sobre bancos de imágenes sin vinculación con sensores microclimáticos ni con actuadores que modifiquen las condiciones favorables al patógeno.

En el contexto hispanoamericano, Pineda Medina et al. (2023) implementaron una plataforma web desarrollada en Python para el diagnóstico visual de *Alternaria solani* y *Phytophthora infestans* en hojas de *Solanum tuberosum* L. mediante técnicas de inteligencia artificial, validando la utilidad de las aplicaciones web para asistir a productores y técnicos agrícolas. Sin embargo, el sistema se concibió como una herramienta de consulta diferida a partir de fotografías cargadas manualmente, sin adquisición automática en sitio, sin particionado de alta resolución para objetos diminutos ni integración con un lazo de control ambiental.

#### c) Sistemas integrados IoT, control automático e inteligencia artificial

La articulación simultánea de hardware IoT, regulación ambiental e inteligencia artificial constituye una línea emergente dentro de los sistemas ciberfísicos agrícolas (Liu et al., 2021). En una revisión crítica, Liu et al. (2021) identificaron que, si bien existen abundantes desarrollos parciales en sensórica inalámbrica o en visión computacional independiente, la integración efectiva en tiempo real entre borde (*edge*), nube y actuación cerrada sigue siendo limitada debido a restricciones de latencia, costo computacional y heterogeneidad de protocolos.

Entre las experiencias que buscan cerrar esta brecha, Arias Barragán et al. (2025) presentaron el diseño de un invernadero inteligente que articula adquisición de variables microclimáticas mediante IoT, control automatizado de condiciones ambientales y herramientas de inteligencia artificial para la supervisión del cultivo. Aunque el estudio demuestra la viabilidad conceptual de unificar ambos mundos en un entorno protegido, no aborda la epidemiología específica de *Phytophthora infestans* ni integra inferencia particionada para plagas entomológicas pequeñas. Por su parte, Zhang et al. (2023) desarrollaron un sistema integrado en invernadero que combina hardware de captura —trampas cromáticas adhesivas con iluminación LED— con un modelo YOLOv5 mejorado y aumento de datos mediante *copy-pasting* para identificar en tiempo real insectos de tamaño reducido (mosca blanca, trips, áfidos y minadores). Este antecedente resulta altamente pertinente para la detección temprana de vectores en ambientes protegidos, aunque no incorpora control PID del microclima ni fusión con modelos bioclimáticos de riesgo fúngico.

Asimismo, Mac et al. (2024) propusieron un sistema robótico agrícola inteligente para invernaderos que integra navegación autónoma basada en control difuso con clasificación de enfermedades foliares en tomate mediante aprendizaje profundo enriquecido con redes generativas antagónicas (DCGAN). Si bien la propuesta demuestra el potencial de combinar control automático e inteligencia artificial en cultivos protegidos, el uso de plataformas robóticas móviles incrementa significativamente el costo de implementación respecto a nodos fijos de bajo costo y no contempla el cultivo de papa ni la regulación térmica de alta montaña.

#### d) Estudios en Bolivia, la región andina y Latinoamérica

En la región andina y Latinoamérica, la investigación sobre papa (*Solanum tuberosum*) y automatización de invernaderos responde a problemáticas particulares de altura, variabilidad climática y seguridad alimentaria. Desde el ámbito fitopatológico andino, Andrade-Piedra et al. (2005), en colaboración con el Centro Internacional de la Papa (CIP), parametrizaron y validaron el modelo epidemiológico LATEBLIGHT para simular epidemias de *Phytophthora infestans* en los Andes, demostrando la alta sensibilidad del patógeno a la temperatura nocturna y a la duración de la humedad relativa elevada. En Colombia y Ecuador, Wilches Ortiz et al. (2022) confirmaron empíricamente la correlación directa entre variables microclimáticas —temperatura, humedad relativa y precipitación/rocío— y la severidad del tizón tardío en papa, aportando sustento cuantitativo para utilizar series climáticas como predictores de riesgo sanitario.

En el plano de la ingeniería aplicada en Latinoamérica, Chanchí-Golondrino et al. (2022) desarrollaron un sistema IoT de bajo costo en Colombia para el monitoreo continuo de variables climatológicas en agricultura urbana con persistencia telemática en la nube, demostrando la viabilidad económica de nodos embebidos en contextos regionales, aunque sin lazos de control PID ni módulos de visión artificial. Valle-Medina et al. (2025) aplicaron Transformadores de Visión (*Vision Transformers*, ViT) con aprendizaje por transferencia sobre imágenes de hojas de papa (*PlantVillage*), alcanzando una exactitud de 99,18 % y un puntaje F1 de 98,7 % en la clasificación de tizón temprano y tardío, aunque sobre un conjunto de datos de laboratorio sin despliegue en invernadero ni integración IoT.

En Ecuador, Aguilar Polit (2025) presenta monitoreo IoT para *Solanum phureja*. El resumen institucional disponible (p. 8 del PDF de nueve páginas) reporta un ahorro de agua del **32,7 %**, pero también declara que no se obtuvieron tubérculos en el sistema aeropónico. Al no disponer allí de metodología y datos completos, el porcentaje se conserva únicamente como resultado declarado por el autor, no recalculado, y no acredita rendimiento de tubérculos ni ausencia de PID o visión.

En Bolivia, Donaire Eguívar y Garcia (2006) compararon tratamientos agroecológico, químico y del agricultor contra *P. infestans* en dos sistemas de producción de Candelaria, Colomi (Cochabamba). Este antecedente corresponde a parcelas de campo y no valida el desempeño de un invernadero IoT. En la UMSS, el resumen institucional de Mamani Rivas (2021, fecha del registro) describe regulación PID mediante SIMATIC S7 y el bloque CONT_C; el de Cruz Huanca (2022, fecha del registro) describe gestión IoT de humedad, ventilación y soluciones para cultivos aeropónicos verticales. Ambos archivos completos tienen acceso restringido: no se han verificado sus costos, métricas ni la ausencia de módulos de IA. Estos registros delimitan antecedentes consultables, pero no bastan para afirmar que toda la literatura boliviana utiliza PLC costosos o carece de integración.

En síntesis, los antecedentes revisados demuestran madurez individual en el monitoreo IoT, el control PID de invernaderos y la detección foliar mediante aprendizaje profundo, pero confirman la escasez de soluciones integradas de bajo costo que articulen estas tres dimensiones de forma coordinada para el cultivo de papa en entornos andinos. Esta brecha fundamenta directamente la pertinencia del presente proyecto, orientado a integrar telemetría IoT, regulación microclimática PID en borde y detección temprana de plagas mediante visión artificial y fusión de riesgo en un prototipo unificado.

---

### 2.1.2 Aportes y vacíos relacionados con el proyecto

El análisis conjunto de los estudios previos permite identificar aportes metodológicos y tecnológicos consolidados, así como vacíos críticos que justifican el desarrollo de una arquitectura integrada. En primer lugar, en el eje de instrumentación y comunicaciones, las investigaciones de Ayaz et al. (2019), Farooq et al. (2020), Chanchí-Golondrino et al. (2022) y Wardihani et al. (2024) confirman que los microcontroladores de bajo costo con conectividad Wi-Fi y protocolo MQTT permiten adquirir series microclimáticas continuas con latencia reducida y bajo consumo de ancho de banda. Sin embargo, el aporte suele detenerse en la capa de monitoreo o en la conmutación discreta (On/Off), lo que genera histéresis amplia y oscilaciones térmicas perjudiciales para cultivos sensibles al termoperiodismo como la papa.

En control automático, Perez Rojas y Cortes (2007) muestran respuestas simuladas P, PI y PID; el resumen de Mamani Rivas (2021, fecha del registro) describe un regulador industrial, sin métricas ni costos cotejados. Estas evidencias no acreditan superioridad universal frente a control manual o por umbrales. Las comparaciones requieren protocolos y métricas compatibles.

En tercer lugar, en el eje de visión computacional e inteligencia artificial, Mohanty et al. (2016), Singh et al. (2020), Pineda Medina et al. (2023), Li, Wu et al. (2024), Li, Chen et al. (2024) y Valle-Medina et al. (2025) evidencian la alta capacidad discriminativa de las CNN, los detectores YOLO y los *Vision Transformers* para identificar *Phytophthora infestans* y *Alternaria solani*. Empero, persisten tres limitaciones recurrentes: (1) el sesgo de dominio entre imágenes de laboratorio (*PlantVillage*) y fondos complejos de invernadero (*PlantDoc*); (2) la pérdida de sensibilidad frente a insectos vectores o lesiones incipientes de pocos píxeles cuando se submuestrea la imagen completa; y (3) la ausencia de acoplamiento entre la detección visual, las variables microclimáticas causales (como periodos de hoja mojada y déficit de presión de vapor) y un mecanismo de explicación comprensible para el operador.

La **Tabla 1** sintetiza comparativamente una selección representativa de los estudios previos analizados, destacando su contexto geográfico, enfoque tecnológico, métricas reportadas y principales limitaciones.

**Tabla 1.** *Síntesis comparativa de estudios previos relevantes sobre control climático IoT/PID, visión artificial y sistemas integrados en agricultura protegida*

| Autor / Año | País | Cultivo | Tecnología IoT / Control | Método IA | Métrica reportada | Limitación o vacío |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Mohanty et al. (2016) | Suiza / EE. UU. | Múltiples (incl. papa) | No aplica (banco offline) | CNN (AlexNet / GoogLeNet) | Exactitud 99,35 % (*PlantVillage*) | Fuerte caída en campo real; sin IoT ni control |
| Singh et al. (2020) | India | Múltiples (incl. papa) | No aplica (dataset campo) | Faster R-CNN / SSD | mAP base en *PlantDoc* | Anotación a nivel hoja completa; sin telemetría |
| Mamani Rivas (2021, registro) | Bolivia (UMSS) | Tomate | SIMATIC S7 / PID CONT_C, según resumen | No comprobado | Sin métrica cotejada | PDF restringido; costo no comprobado |
| Chanchí-Golondrino et al. (2022) | Colombia | Agricultura urbana | Nodos embebidos IoT / nube | No incluye | Persistencia telemática continua | Solo monitoreo pasivo; sin control PID ni IA |
| Cruz Huanca (2022, registro) | Bolivia (UMSS) | Aeropónicos | IoT, humedad y ventilación, según resumen | No comprobado | Sin métrica cotejada | PDF restringido; ausencia de PID/IA no acreditada |
| Arias Barragán et al. (2025) | Colombia | Cultivos bajo cubierta | Sensórica IoT + control ambiental | Supervisión con IA | Operación integrada en prototipo | Sin validación en papa andina ni modelos explicables |
| Pineda Medina et al. (2023) | Cuba | Papa (*S. tuberosum*) | Aplicación web Python | Clasificación IA (*A. solani*, *P. infestans*) | Diagnóstico funcional web | Carga manual diferida; sin IoT ni control |
| Zhang et al. (2023) | China | Cultivos en invernadero | Trampa LED + cámara fija | YOLOv5 + *copy-paste* | Detección en tiempo real | Sin regulación PID del microclima ni riesgo fúngico |
| Huang et al. (2024) | China | Hortalizas | MCU + RT-Thread / Single Neuron PID | Red neuronal de 1 neurona (control) | Menor error estacionario vs. PID | Sin visión artificial ni alerta fitosanitaria |
| Li, Wu et al. (2024) | China | Papa (*S. tuberosum*) | No aplica (inferencia visual) | YOLOv5 + ShuffleNetV2 + BiFPN | +3,22 % mAP sobre base | Desconectado de sensores y actuación climática |
| Li, Chen et al. (2024) | China | Papa (*S. tuberosum*) | No aplica (inferencia visual) | YOLOv5s + CBAM + SRN-DeblurNet | Precisión 90,3 % | No integra control ambiental ni objetos diminutos |
| Wardihani et al. (2024) | Indonesia | Invernadero | Nodos IoT + protocolo MQTT | No incluye | Control remoto en tiempo real | Regulación por umbrales discretos; sin PID ni IA |
| Mac et al. (2024) | Vietnam | Tomate | Robot móvil + control difuso | CNN + DCGAN | Identificación foliar autónoma | Alto costo mecánico; no aplica a papa ni clima fijo |
| Aguilar Polit (2025) | Ecuador | Papa (*S. phureja*) | Monitoreo IoT | No comprobado | Ahorro 32,7 % declarado en resumen | PDF disponible de 9 pp.; sin tubérculos ni datos completos |
| Valle-Medina et al. (2025) | Ecuador | Papa (*S. tuberosum*) | No aplica (dataset *PlantVillage*) | Vision Transformer (ViT) | Exactitud 99,18 %; F1 98,7 % | Evaluado en laboratorio; sin despliegue en invernadero |

*Nota.* Elaboración propia a partir de las fuentes de la subsección 2.1.1, con límites de acceso y contenido registrados en verificacion_fuentes.md.

A partir de las limitaciones sistematizadas en la Tabla 1, la **Tabla 2** expone la matriz de vacíos detectados en la literatura frente al aporte específico que plantea el proyecto de investigación.

**Tabla 2.** *Matriz de vacíos identificados en el estado del arte frente a la propuesta del proyecto*

| Dimensión | Vacío identificado en la literatura | Respuesta planteada por el proyecto |
| :--- | :--- | :--- |
| **Integración arquitectónica** | Desconexión entre telemetría IoT, lazo de control climático e inferencia visual de plagas (trabajos aislados en un solo eje). | Arquitectura ciberfísica unificada en borde y servidor (ESP32 + MQTT + FastAPI/InfluxDB + módulo de visión y riesgo). |
| **Regulación microclimática** | Integración entre control y riesgo pendiente de comparación en los casos revisados. | PID discreto en ESP32 con parámetros y protocolo de evaluación por documentar. |
| **Detección visual de objetos pequeños** | Pérdida de precisión en lesiones incipientes e insectos vectores diminutos por submuestreo en detectores estándar. | Detección con arquitectura YOLO de última generación asistida por inferencia particionada SAHI (*Slicing Aided Hyper Inference*). |
| **Fusión clima-visión y explicabilidad** | Ausencia de correlación entre historial microclimático (DPV, humedad foliar) y alertas visuales comprensibles. | Modelo predictivo multimodal (XGBoost + valores SHAP) que combina riesgo bioclimático y detecciones visuales. |
| **Contexto regional y cultivo** | Escasez de prototipos integrados de bajo costo diseñados para *Solanum tuberosum* L. en condiciones de altiplano andino. | Prototipo reproducible adaptado a rangos térmicos de papa y requerimientos de invernadero en altura (~3.600 m s. n. m.). |

*Nota.* Elaboración propia a partir del contraste entre los antecedentes revisados y el alcance tecnológico del proyecto.

En consecuencia, los vacíos identificados confirman que la contribución central del proyecto radica en articular, dentro de una arquitectura accesible y reproducible, la regulación térmica de precisión en borde, la detección visual asistida por particionado para objetos pequeños y la estimación explicable de riesgo fitosanitario orientada al cultivo de papa en el contexto andino boliviano.

---

## Referencias verificadas de la sección (APA 7)

Aguilar Polit, M. A. (2025). *Evaluación de la eficiencia en el crecimiento de la papa “Solanum phureja” mediante el uso de IoT y sensórica en producción hidropónica* [Trabajo de titulación, Universidad Internacional SEK Ecuador; grado específico por aclarar]. https://repositorio.uisek.edu.ec/handle/123456789/5442

Andrade-Piedra, J. L., Hijmans, R. J., Forbes, G. A., Fry, W. E., & Nelson, R. J. (2005). Simulation of potato late blight in the Andes. I: Modification and parameterization of the LATEBLIGHT model. *Phytopathology*, *95*(10), 1191–1199. https://doi.org/10.1094/PHYTO-95-1191

Arias Barragán, L., Aparicio, A., Alirio González, R., Nuncira, T., & Penagos, D. (2025). Invernadero inteligente con control de variables de cultivos usando herramientas de IA. *Encuentro Internacional de Educación en Ingeniería (ACOFI)*. https://doi.org/10.26507/paper.4274

Ayaz, M., Ammad-Uddin, M., Sharif, Z., Mansour, A., & Aggoune, E.-H. M. (2019). Internet-of-Things (IoT)-based smart agriculture: Toward making the fields talk. *IEEE Access*, *7*, 129551–129583. https://doi.org/10.1109/ACCESS.2019.2932609

Chanchí-Golondrino, G. E., Ospina-Alarcón, M. A., & Saba, M. (2022). Sistema IoT para el monitoreo de variables climatológicas en cultivos de agricultura urbana. *Revista Científica*, *44*(2), 257–271. https://doi.org/10.14483/23448350.18470

Cruz Huanca, G. (2022). *Automatizacion y gestion de procesos de cultivos aeroponicos verticales utilizando tecnología IoT* [Registro institucional de trabajo de diplomado, Universidad Mayor de San Simón; PDF restringido]. http://ddigital.umss.edu.bo/handle/123456789/34974

Donaire Eguívar, R., & Garcia, W. (2006). Alternativa agroecológica para el control del tizón tardío, *Phytophthora infestans*, de la papa en Colomi - Bolivia. *Acta Nova*, *3*(3), 564–577. https://www.scielo.org.bo/scielo.php?pid=S1683-07892006000200009&script=sci_arttext

Farooq, M. S., Riaz, S., Abid, A., Umer, T., & Zikria, Y. B. (2020). Role of IoT technology in agriculture: A systematic literature review. *Electronics*, *9*(2), 319. https://doi.org/10.3390/electronics9020319

Huang, S., Xiang, H., Leng, C., Dai, T., & He, G. (2024). Intelligent regulation of temperature and humidity in vegetable greenhouses based on Single Neuron PID algorithm. *Electronics*, *13*(11), 2083. https://doi.org/10.3390/electronics13112083

Li, J., Chen, H., Li, G., Liu, Y., Yang, Y., Liu, X., & Wang, C. Y. (2024). Detection method of potato leaf disease based on YOLOv5s. *Journal of Agricultural Engineering*, *55*(3), 1587. https://doi.org/10.4081/jae.2024.1587

Li, J., Wu, J., Liu, R., Shu, G., Liu, X., Zhu, K., Wang, C. L., & Zhu, T. (2024). Potato late blight leaf detection in complex environments. *Scientific Reports*, *14*, 30519. https://doi.org/10.1038/s41598-024-82272-3

Liu, Y., Ma, X., Shu, L., Hancke, G. P., & Abu-Mahfouz, A. M. (2021). From Industry 4.0 to Agriculture 4.0: Current status, enabling technologies, and research challenges. *IEEE Transactions on Industrial Informatics*, *17*(6), 4322–4334. https://doi.org/10.1109/TII.2020.3003910

Mac, T. T., Nguyen, T.-D., Dang, H.-K., Nguyen, D.-T., & Nguyen, X.-T. (2024). Intelligent agricultural robotic detection system for greenhouse tomato leaf diseases using soft computing techniques and deep learning. *Scientific Reports*, *14*, 23887. https://doi.org/10.1038/s41598-024-75285-5

Mamani Rivas, R. (2021). *Diseño de la automatización de un invernadero, para el cultivo de tomate* [Registro institucional de trabajo, Universidad Mayor de San Simón; grado específico y año de portada por confirmar, PDF restringido]. http://ddigital.umss.edu.bo/handle/123456789/25048

Mohanty, S. P., Hughes, D. P., & Salathé, M. (2016). Using deep learning for image-based plant disease detection. *Frontiers in Plant Science*, *7*, 1419. https://doi.org/10.3389/fpls.2016.01419

Perez Rojas, H., & Cortes, M. de P. (2007). *Simulación y control de la temperatura dentro de un invernadero* [Trabajo de grado para optar al título de Ingeniero de Diseño y Automatización Electrónica, Universidad de La Salle]. https://hdl.handle.net/20.500.14625/25016

Pineda Medina, D., Miranda Cabrera, I., Alfonso de la Cruz, R., Guerra Arzuaga, L., Canales Becerra, H., Gonzáles Torres, J., & Amari, S. (2023). Sistema para el diagnóstico de plagas de *Solanum tuberosum* L. mediante técnicas de inteligencia artificial. *Revista de Protección Vegetal*, *38*, e16. https://censa.edicionescervantes.com/index.php/RPV/article/view/1298

Singh, D., Jain, N., Jain, P., Kayal, P., Kumawat, S., & Batra, N. (2020). PlantDoc: A dataset for visual plant disease detection. En *Proceedings of the 7th ACM IKDD CoDS and 25th COMAD* (pp. 249–253). ACM. https://doi.org/10.1145/3371158.3371196

Valle-Medina, F. D., Castillo-Herdia, L. J., Correa-Peralta, M. A., & Guzmán-Seraquive, J. E. (2025). Clasificación de enfermedades en hojas de papa utilizando Transformadores de Visión. *Novasinergia*, *8*(1), 142–156. https://doi.org/10.37135/ns.01.15.06

Wardihani, E. D., Sari, E. U., Helmy, Nugroho, A. S., Badruzzaman, Y., Nursyahid, A., Setyawan, T. A., & Nugraha, M. F. I. (2024). Monitoring and controlling of IoT-based greenhouse parameters with the MQTT protocol. *Jurnal Nasional Teknik Elektro dan Teknologi Informasi*, *13*(1), 38–43. https://doi.org/10.22146/jnteti.v13i1.8564

Wilches Ortiz, W. A., Vargas Díaz, R., & Espitia Malagón, E. (2022). Efectos del clima y su relación con el tizón tardío (*Phytophthora infestans* (Mont.) de Bary) en cultivo de papa (*Solanum tuberosum* L.). *Siembra*, *9*(2), e4008. https://doi.org/10.29166/siembra.v9i2.4008

Zhang, X., Bu, J., Zhou, X., & Wang, X. (2023). Automatic pest identification system in the greenhouse based on deep learning and machine vision. *Frontiers in Plant Science*, *14*, 1255719. https://doi.org/10.3389/fpls.2023.1255719
