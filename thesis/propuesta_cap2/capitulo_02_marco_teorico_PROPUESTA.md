# CAPÍTULO II. FUNDAMENTACIÓN TEÓRICA Y LEGAL

El presente capítulo desarrolla el sustento científico, tecnológico, conceptual y normativo de la solución planteada en el Capítulo I para el monitoreo ambiental, la regulación térmica y la detección temprana de plagas en cultivos de papa (*Solanum tuberosum* L.) bajo invernadero. En coherencia con los objetivos específicos y la hipótesis del estudio, se abordan: (1) los antecedentes y vacíos del estado del arte; (2) las bases teóricas y tecnológicas de fisiología vegetal, control PID en rango partido, visión artificial con fusión multimodal y arquitectura IoT; y (3) los conceptos centrales y el marco institucional y legal boliviano hacia el diseño metodológico del Capítulo III.

---

## 2.1 Antecedentes y estado del arte

### 2.1.1 Estudios previos pertinentes

La convergencia entre el Internet de las Cosas (IoT), el control automático de procesos y la visión por computadora ha impulsado la gestión de cultivos protegidos dentro de la Agricultura 4.0 (Liu et al., 2021). Para contextualizar el prototipo propuesto, se analizaron investigaciones recientes en cuatro ejes temáticos.

#### a) Control climático IoT y regulación PID en invernaderos

Las redes de sensores basadas en microcontroladores de bajo consumo y protocolos ligeros han reemplazado progresivamente a los sistemas cableados de alto costo. En una revisión sistemática, Ayaz et al. (2019) analizaron la integración de sensores de temperatura, humedad relativa y humedad del sustrato con plataformas inalámbricas, evidenciando mejoras en la estabilidad térmica bajo cubierta, aunque advirtieron deficiencias en la calibración de sensores económicos y en la resiliencia ante cortes de red. De modo complementario, Farooq et al. (2020) compararon arquitecturas IoT agrícolas y señalaron que los esquemas publicación/suscripción optimizan el ancho de banda frente a HTTP, pero destacaron que la mayoría de los prototipos se limitan al monitoreo pasivo sin cerrar el lazo de control.

Perez Rojas y Cortes (2007) desarrollaron modelación térmica y respuestas simuladas de control P, PI y PID, con sintonización de Ziegler–Nichols (pp. 61–71). El documento plantea una implementación posterior (p. 74); por ello no se le atribuye validación física ni superioridad cuantificada de error estacionario. Avanzando hacia la integración telemétrica, Wardihani et al. (2024) implementaron monitoreo y actuación remota mediante MQTT y nodos embebidos; sin embargo, su regulación operó por umbrales discretos (*On/Off*) sin optimización dinámica. Para superar las oscilaciones del control discreto y los retardos térmicos, Huang et al. (2024) propusieron un algoritmo PID de neurona única (*Single Neuron PID*) sobre microcontrolador con RT-Thread, reduciendo el error estacionario y el tiempo de establecimiento frente al PID clásico, aunque sin incorporar detección visual de plagas ni riesgo fitopatológico.

#### b) Visión artificial para la detección de plagas y enfermedades en papa

El diagnóstico visual automatizado mediante aprendizaje profundo ofrece una alternativa objetiva frente a la inspección manual tardía. Mohanty et al. (2016) entrenaron redes neuronales convolucionales (CNN) sobre *PlantVillage* —incluyendo hojas de papa sanas y con tizón temprano y tardío—, logrando 99,35 % de exactitud en laboratorio, pero documentaron una fuerte caída de desempeño en imágenes de campo con fondos complejos. Para cerrar esta brecha, Singh et al. (2020) presentaron *PlantDoc*, un conjunto de datos en condiciones reales anotado mediante cajas delimitadoras a nivel de hoja completa.

Con detectores de una etapa, Li, Wu et al. (2024) adaptaron YOLOv5 con ShuffleNetV2, atención por coordenadas y BiFPN para detectar *Phytophthora infestans* en campo, logrando +3,22 % en mAP respecto al modelo base. Asimismo, Li, Chen et al. (2024) combinaron YOLOv5s con convoluciones deformables, módulos CBAM, pérdida WIoU y SRN-DeblurNet, alcanzando 90,3 % de precisión ante oclusiones; no obstante, ambos trabajos operan sobre bancos de imágenes desconectados de sensores y actuadores. En el ámbito hispanoamericano, Pineda Medina et al. (2023) desarrollaron una plataforma web en Python para diagnosticar *Alternaria solani* y *Phytophthora infestans* en *Solanum tuberosum* L., aunque mediante carga manual diferida y sin particionado de alta resolución para lesiones incipientes.

#### c) Sistemas integrados IoT, control automático e inteligencia artificial

La articulación simultánea de sensórica IoT, actuación cerrada e inteligencia artificial sigue siendo limitada por restricciones de latencia y heterogeneidad de protocolos (Liu et al., 2021). Arias Barragán et al. (2025) diseñaron un invernadero inteligente que combina telemetría IoT, control ambiental e IA de supervisión, demostrando viabilidad conceptual pero sin abordar la epidemiología de *Phytophthora infestans* ni objetos diminutos. Por su parte, Zhang et al. (2023) integraron trampas cromáticas LED con cámara fija y YOLOv5 mejorado (*copy-paste*) para detectar insectos pequeños en tiempo real (mosca blanca, trips, áfidos y minadores), aunque sin regulación PID ni riesgo fúngico. Igualmente, Mac et al. (2024) propusieron un robot móvil con control difuso y CNN+DCGAN para tomate en invernadero, cuya complejidad mecánica eleva el costo frente a nodos fijos de bajo costo.

#### d) Estudios en Bolivia, la región andina y Latinoamérica

En los Andes, Andrade-Piedra et al. (2005), junto con el CIP, parametrizaron el modelo *LATEBLIGHT* para *Phytophthora infestans*, demostrando su alta sensibilidad a la temperatura nocturna y la duración de humedad elevada. En Colombia y Ecuador, Wilches Ortiz et al. (2022) confirmaron la correlación directa entre temperatura, humedad relativa y severidad del tizón tardío en papa. En ingeniería aplicada, Chanchí-Golondrino et al. (2022) implementaron en Colombia monitoreo IoT de bajo costo sin control PID ni visión; Valle-Medina et al. (2025) lograron 99,18 % de exactitud y F1 de 98,7 % con *Vision Transformers* sobre *PlantVillage* en laboratorio.

En Ecuador, Aguilar Polit (2025) presenta monitoreo IoT para *Solanum phureja*. El resumen institucional disponible (p. 8 del PDF de nueve páginas) reporta un ahorro de agua del **32,7 %**, pero también declara que no se obtuvieron tubérculos en el sistema aeropónico. Al no disponer allí de metodología y datos completos, el porcentaje se conserva únicamente como resultado declarado por el autor, no recalculado, y no acredita rendimiento de tubérculos ni ausencia de PID o visión.

En Bolivia, Donaire Eguívar y Garcia (2006) compararon tratamientos agroecológico, químico y del agricultor contra *P. infestans* en dos sistemas de producción de Candelaria, Colomi (Cochabamba). Este antecedente corresponde a parcelas de campo y no valida el desempeño de un invernadero IoT. En la UMSS, el resumen institucional de Mamani Rivas (2021, fecha del registro) describe regulación PID mediante SIMATIC S7 y el bloque CONT_C; el de Cruz Huanca (2022, fecha del registro) describe gestión IoT de humedad, ventilación y soluciones para cultivos aeropónicos verticales. Ambos archivos completos tienen acceso restringido: no se han verificado sus costos, métricas ni la ausencia de módulos de IA. Estos registros delimitan antecedentes consultables, pero no bastan para afirmar que toda la literatura boliviana utiliza PLC costosos o carece de integración.

En síntesis, aunque existen avances maduros por separado en IoT, PID y visión profunda, persiste una escasez de prototipos integrados de bajo costo para papa en condiciones altoandinas, lo que sustenta directamente la pertinencia del presente proyecto.

### 2.1.2 Aportes y vacíos relacionados con el proyecto

El contraste de los antecedentes confirma aportes consolidados en telemetría MQTT (Ayaz et al., 2019; Farooq et al., 2020; Wardihani et al., 2024), análisis simulado de regulación PID (Perez Rojas & Cortes, 2007), evaluación de control (Huang et al., 2024) y capacidad discriminativa de detectores YOLO y ViT (Li, Wu et al., 2024; Valle-Medina et al., 2025). No obstante, persisten tres vacíos transversales: (1) la necesidad de comprobar integración entre regulación y riesgo fitosanitario en los casos revisados; (2) la pérdida de sensibilidad visual ante lesiones incipientes e insectos diminutos por submuestreo y cambio de dominio laboratorio-campo; y (3) la necesidad de evaluar la fusión explicable entre microclima y visión. La **Tabla 1** resume los estudios más representativos y la **Tabla 2** sintetiza los vacíos frente al aporte del proyecto.

**Tabla 1**  
*Síntesis comparativa de estudios previos relevantes sobre control climático IoT/PID, visión artificial y sistemas integrados*

| Autor / Año | País | Cultivo | Tecnología IoT / Control | Método IA | Métrica reportada | Limitación o vacío |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Mohanty et al. (2016) | Suiza / EE. UU. | Múltiples (incl. papa) | No aplica (*offline*) | CNN (AlexNet / GoogLeNet) | Exactitud 99,35 % (*PlantVillage*) | Caída en campo real; sin IoT ni control |
| Singh et al. (2020) | India | Múltiples (incl. papa) | No aplica (*dataset* campo) | Faster R-CNN / SSD | mAP base en *PlantDoc* | Hoja completa; sin telemetría |
| Mamani Rivas (2021, registro) | Bolivia (UMSS) | Tomate | SIMATIC S7 / PID CONT_C, según resumen | No comprobado | Sin métrica cotejada | PDF restringido; costo no comprobado |
| Chanchí-Golondrino et al. (2022) | Colombia | Agricultura urbana | Nodos embebidos IoT | No incluye | Persistencia telemática | Monitoreo pasivo; sin PID ni IA |
| Cruz Huanca (2022, registro) | Bolivia (UMSS) | Aeropónicos | IoT, humedad y ventilación, según resumen | No comprobado | Sin métrica cotejada | PDF restringido; ausencia de PID/IA no acreditada |
| Arias Barragán et al. (2025) | Colombia | Bajo cubierta | Sensórica IoT + control | Supervisión con IA | Operación integrada | Sin validación en papa ni XAI |
| Pineda Medina et al. (2023) | Cuba | Papa (*S. tuberosum*) | App web Python | Clasificación IA (*A. solani*, *P. infestans*) | Diagnóstico funcional web | Carga manual diferida; sin IoT ni control |
| Zhang et al. (2023) | China | Invernadero | Trampa LED + cámara | YOLOv5 + *copy-paste* | Detección en tiempo real | Sin control PID ni riesgo fúngico |
| Huang et al. (2024) | China | Hortalizas | MCU + RT-Thread / SNPID | Neurona única (control) | Menor error vs. PID clásico | Sin visión artificial ni alerta MIP |
| Li, Wu et al. (2024) | China | Papa (*S. tuberosum*) | No aplica (visual) | YOLOv5 + ShuffleNetV2 + BiFPN | +3,22 % mAP sobre base | Desconectado de sensores y actuadores |
| Wardihani et al. (2024) | Indonesia | Invernadero | Nodos IoT + MQTT | No incluye | Control remoto en tiempo real | Umbrales discretos; sin PID ni IA |
| Aguilar Polit (2025) | Ecuador | Papa (*S. phureja*) | Monitoreo IoT | No comprobado | Ahorro 32,7 % declarado en resumen | PDF disponible de 9 pp.; sin tubérculos ni datos completos |
| Valle-Medina et al. (2025) | Ecuador | Papa (*S. tuberosum*) | No aplica (*PlantVillage*) | Vision Transformer (ViT) | Exactitud 99,18 %; F1 98,7 % | Solo laboratorio; sin despliegue IoT |

*Nota.* Síntesis de fuentes con distintos niveles de acceso: los registros UMSS y el resumen UISEK no equivalen a una revisión de sus trabajos completos. Véase verificacion_fuentes.md.

**Tabla 2**  
*Matriz de vacíos identificados en el estado del arte frente a la propuesta del proyecto*

| Dimensión | Vacío identificado en la literatura | Respuesta planteada por el proyecto |
| :--- | :--- | :--- |
| **Integración arquitectónica** | Desconexión entre telemetría IoT, control climático e inferencia visual. | Arquitectura ciberfísica unificada (ESP32 + MQTT + FastAPI/InfluxDB + visión y riesgo). |
| **Regulación microclimática** | Integración entre control y riesgo pendiente de comparación en los casos revisados. | PID discreto en rango partido (*split-range*) en ESP32 con filtrado y sintonía SIMC / Optuna. |
| **Objetos pequeños** | Pérdida de sensibilidad en lesiones incipientes y vectores por submuestreo. | Detección YOLO26n/YOLO11n asistida por inferencia particionada SAHI (320×320 px). |
| **Fusión clima-visión y XAI** | Ausencia de correlación entre historial microclimático y alertas comprensibles. | Modelo multimodal (XGBoost calibrado + valores SHAP) combinando clima y visión. |
| **Contexto andino** | Escasez de prototipos integrados de bajo costo para *S. tuberosum* en altura. | Prototipo reproducible adaptado a rangos de papa a ~3.600 m s. n. m. |

*Nota.* Elaboración propia a partir del contraste entre los antecedentes y el alcance del proyecto.

En consecuencia, la contribución central del proyecto consiste en integrar en una plataforma accesible la regulación térmica PID en borde, la detección visual particionada y la estimación explicable de riesgo fitosanitario para papa bajo invernadero andino.

---

## 2.2 Bases teóricas y tecnológicas

### 2.2.1 Modelos y fundamentos que sustentan el estudio

Establecidos los vacíos del estado del arte, se desarrollan los modelos físicos, matemáticos y computacionales que sustentan la fisiología del cultivo, la dinámica térmica de control y la analítica de inteligencia artificial.

#### 2.2.1.1 Fisiología de *Solanum tuberosum* L., física de invernadero y fitosanidad

El cultivo de papa (*Solanum tuberosum* L.) forma parte de los sistemas alimentarios andinos (FAO, 2009). [DATO FALTANTE: confirmar cultivar empleado y fuente primaria para su clasificación y requerimientos; no se confirmó el informe INIAF de 2023 citado en el borrador.] En La Paz (~$3.600\text{ m s. n. m.}$), la ecuación hipsométrica de Allen et al. (1998) indica una presión barométrica cercana a $65\text{ kPa}$ ($P = 101{,}3\,[(293 - 0{,}0065z)/293]^{5{,}26}$), lo que reduce la densidad del aire y la constante psicrométrica ($\gamma = 0{,}665 \times 10^{-3} P \approx 0{,}043\text{ kPa }^\circ\text{C}^{-1}$). El invernadero actúa como volumen de control termodinámico que amortigua heladas nocturnas y estabiliza el intercambio de energía y vapor de agua (van Straten et al., 2011; FAO, 2013).

Fisiológicamente, el crecimiento foliar óptimo requiere $20\text{--}25\,^\circ\text{C}$ diurnos y la tuberización exige noches frescas ($10\text{--}15\,^\circ\text{C}$) y temperaturas edáficas de $15\text{--}18\,^\circ\text{C}$; temperaturas nocturnas $> 20\text{--}25\,^\circ\text{C}$ inhiben la señal tuberígena *StSP6A* (Struik, 2007; Haverkort, 2018). El intercambio gaseoso depende de la humedad relativa ($\text{HR}$) y del déficit de presión de vapor ($\text{DPV}$), calculado mediante la ecuación de Tetens-Magnus (Allen et al., 1998):

$$e_s(T) = 0{,}6108 \exp\left(\frac{17{,}27\,T}{T + 237{,}3}\right), \qquad \text{DPV} = e_s(T)\left(1 - \frac{\text{HR}}{100}\right)$$

Rangos de $\text{HR}$ de $60\text{--}80\,\%$ y $\text{DPV}$ de $0{,}4\text{--}1{,}2\text{ kPa}$ sostienen la transpiración, mientras $\text{DPV} < 0{,}4\text{ kPa}$ favorece patógenos y $\text{DPV} > 1{,}5\text{ kPa}$ induce cierre estomático; asimismo, se requieren $\text{PAR}$ de $300\text{--}600\,\mu\text{mol m}^{-2}\text{s}^{-1}$ y humedad de sustrato de $25\text{--}35\,\%$ VWC (FAO, 2013; Haverkort, 2018). Cuando el enfriamiento radiativo nocturno reduce la temperatura foliar por debajo del punto de rocío ($T_{dp}$), obtenido por inversión a partir de la presión de vapor real $e_a$:

$$T_{dp} = \frac{237{,}3 \ln(e_a / 0{,}6108)}{17{,}27 - \ln(e_a / 0{,}6108)}$$

se condensa agua libre sobre el follaje, detonando procesos infecciosos (Allen et al., 1998; van Straten et al., 2011).

La incidencia fitosanitaria responde al triángulo epidemiológico entre hospedante, patógeno y microclima favorable, cuya interrupción mediante control IoT–PID y alerta temprana se representa en la **Figura 1**.

**Figura 1**  
*Triángulo fitopatológico y regulación microclimática en el cultivo de papa (Solanum tuberosum L.) bajo invernadero*

![Triángulo fitopatológico y microclima en papa bajo invernadero](/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/figuras/fig1_triangulo_enfermedad_microclima.png)

*Nota.* Elaboración propia con base en Agrios (2005), Allen et al. (1998), Andrade-Piedra et al. (2005) y Kroschel et al. (2020).

Entre las enfermedades foliares, *Phytophthora infestans* (tizón tardío) esporula entre $12\text{ y }18\,^\circ\text{C}$ y expande lesiones entre $18\text{ y }22\,^\circ\text{C}$ con $\text{HR} \ge 90\,\%$ y horas de hoja mojada ($\text{LWH}$), cuantificándose su riesgo mediante los criterios de Hutton (dos días con $T_{\min} \ge 10\,^\circ\text{C}$ y $\ge 6\text{ h}$ de $\text{HR} \ge 90\,\%$) y el modelo *LATEBLIGHT* (Agrios, 2005; Andrade-Piedra et al., 2005). El tizón temprano (*Alternaria solani*) prospera entre $20\text{ y }28\,^\circ\text{C}$ con humedad alternante (Agrios, 2005). En plagas entomológicas destacan las moscas blancas (*Trialeurodes vaporariorum*, $24\text{--}28\,^\circ\text{C}$; *Bemisia tabaci*, $26\text{--}32\,^\circ\text{C}$), la mosca minadora (*Liriomyza huidobrensis*), el pulgón verde (*Myzus persicae*, vector de PVY y PLRV) y la polilla de la papa (*Phthorimaea operculella*) (Kroschel et al., 2020). El Manejo Integrado de Plagas (Stern et al., 1959) requiere distinguir monitoreo de umbrales de acción. [DATO FALTANTE: validar el criterio de severidad del 5 % y los umbrales específicos; no se los considera UDE universal ni diagnóstico confirmado de esta tesis.] (**Tabla 3**).

**Tabla 3**  
*Rangos microclimáticos óptimos y umbrales fitosanitarios críticos para Solanum tuberosum L. bajo invernadero*

| Variable / Agente | Rango óptimo o seguro | Umbral crítico o de riesgo | Fuente indicada / estado |
| :--- | :--- | :--- | :--- |
| Temperatura del aire (día / noche) | $20\text{--}25\,^\circ\text{C}$ / $10\text{--}15\,^\circ\text{C}$ | $< 2\,^\circ\text{C}$ (helada) o $> 25\,^\circ\text{C}$ noche | Struik (2007); Haverkort (2018) |
| Temperatura del sustrato / suelo | $15\text{--}18\,^\circ\text{C}$ | $< 8\,^\circ\text{C}$ o $> 24\,^\circ\text{C}$ | Struik (2007) |
| Humedad relativa ($\text{HR}$) y $\text{DPV}$ | $60\text{--}80\,\%$ / $0{,}4\text{--}1{,}2\text{ kPa}$ | $\text{HR} \ge 90\,\%$ ($\text{DPV} < 0{,}4$) o $\text{DPV} > 1{,}5\text{ kPa}$ | Allen et al. (1998); FAO (2013) |
| Radiación ($\text{PAR}$) y suelo ($\text{VWC}$) | $300\text{--}600\,\mu\text{mol m}^{-2}\text{s}^{-1}$ / $25\text{--}35\,\%$ | $< 150\,\mu\text{mol m}^{-2}\text{s}^{-1}$ / $< 20\,\%$ VWC | Haverkort (2018) |
| Tizón tardío (*Phytophthora infestans*) | $\text{HR} < 85\,\%$, sin agua libre | $12\text{--}22\,^\circ\text{C}$, $\text{HR} \ge 90\,\%$ ($\text{LWH} \ge 6\text{ h}$); sev. $> 5\,\%$ | Andrade-Piedra et al. (2005); Agrios (2005) |
| Tizón temprano (*Alternaria solani*) | $\text{HR} < 80\,\%$, ventilación activa | $20\text{--}28\,^\circ\text{C}$ con $\text{HR} > 90\,\%$ alterna; sev. $> 5\,\%$ | Agrios (2005) |
| Moscas blancas (*T. vap.* / *B. tabaci*) | $< 22\,^\circ\text{C}$, malla antiáfidos | $24\text{--}32\,^\circ\text{C}$; $\ge 10$ ninfas / $100$ hojas | Kroschel et al. (2020) |
| Mosca minadora (*L. huidobrensis*) | Parasitoides naturales | Daño foliar temprano $\le 5\,\%$ / minas activas | Kroschel et al. (2020) |
| Pulgón (*Myzus persicae*) | Exclusión y trampas amarillas | $3\text{--}10$ áfidos / $100$ hojas (semilla) | Kroschel et al. (2020) |
| Polilla (*Phthorimaea operculella*) | Aporque alto y feromonas | [DATO FALTANTE: umbral de acción validado para especie, trampa y contexto] | Fuente específica por confirmar; manual SENASAG (2022) no localizado |

*Nota.* Rangos heredados pendientes de validación agronómica específica; esta revisión no confirma todos los umbrales de la tabla. Se retiraron los valores de polilla sin respaldo recuperable.

Los rangos propuestos requieren justificar especie, cultivar y contexto antes de adoptarse como consignas o alertas del prototipo.

#### 2.2.1.2 Dinámica térmica y control PID

En lazo cerrado, el controlador opera sobre el error $e(t) = r(t) - y(t)$ entre consigna y variable medida para generar una acción $u(t)$ que rechace perturbaciones externas $d(t)$ (Ogata, 2010). A diferencia del control *On/Off* con histéresis $\Delta h$, que induce oscilaciones límite y desgaste mecánico por inercia y retardo (Åström & Hägglund, 1995), la dinámica térmica del invernadero se modela como un sistema de primer orden con tiempo muerto (**FOPDT**):

$$G(s) = \frac{Y(s)}{U(s)} = \frac{K\, e^{-\theta s}}{\tau s + 1} \tag{1}$$

donde $K$ es la ganancia estática ($\Delta y_{ss} / \Delta u$), $\tau$ la constante de tiempo térmica y $\theta$ el tiempo muerto de transporte; la razón $\theta / \tau$ cuantifica la dificultad de control (Åström & Hägglund, 1995; Skogestad, 2003). El controlador **PID** continuo (formas ISA y paralela) se expresa como (Ogata, 2010):

$$u(t) = K_p \left[ e(t) + \frac{1}{T_i} \int_{0}^{t} e(\xi)\, d\xi + T_d \frac{de(t)}{dt} \right] = K_p\, e(t) + K_i \int_{0}^{t} e(\xi)\, d\xi + K_d \frac{de(t)}{dt} \tag{2}$$

donde P aporta respuesta inmediata, I anula el error estacionario ($e_{ss} \to 0$) y D amortigua la tendencia del error. Para sintonizar $(K_p, T_i, T_d)$ destacan: (1) **Ziegler y Nichols (1942)**, agresivo ante retardos; (2) **Cohen-Coon (1953)**, que incorpora $\theta / \tau$; (3) **IMC / SIMC de Skogestad (2003)**, parametrizado por la constante deseada $\tau_c$:

$$K_p = \frac{1}{K} \frac{\tau}{\tau_c + \theta}, \qquad T_i = \min\big(\tau,\; 4(\tau_c + \theta)\big) \tag{3}$$

y (4) **optimización bayesiana con Optuna / TPE**, que minimiza un costo multiobjetivo $J(\boldsymbol{\phi})$ mediante densidades condicionales $p(\boldsymbol{\phi} \mid J < J^*)$ y $p(\boldsymbol{\phi} \mid J \ge J^*)$ (Bergstra et al., 2011; Akiba et al., 2019).

En microcontroladores con periodo $T_s$, para evitar el *derivative kick* ante saltos de $r[k]$, la acción derivativa se calcula sobre la variable de proceso filtrada $y_f[k]$ (Åström & Hägglund, 1995):

$$u_P[k] = K_p\, e[k], \qquad u_I[k] = u_I[k-1] + K_i\, T_s\, e[k], \qquad u_D[k] = -K_d \frac{y_f[k] - y_f[k-1]}{T_s} \tag{4}$$

Para impedir el *integral windup* ante saturación $[u_{\min}, u_{\max}]$, se aplica **anti-windup por *clamping* condicional**. La salida normalizada $u[k] \in [-100, +100]$ gobierna una estrategia en **rango partido (*split-range*)**: $u > 0$ modula calefacción mediante SSR y $u < 0$ comanda extracción por PWM, con banda muerta central. El lazo interno rápido se subordina a un lazo externo supervisor en **cascada** (Ogata, 2010), según muestra la **Figura 2**.

**Figura 2**  
*Lazo de control PID discreto en rango partido y lazo externo supervisor en cascada*

![Lazo de control PID discreto en rango partido y cascada](/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/figuras/fig2_lazo_control_pid_cascada.png)

*Nota.* Elaboración propia con base en Åström y Hägglund (1995), Ogata (2010), Pearson (2002) y Skogestad (2003).

La señal medida se protege mediante un **filtro de Hampel** ($|y[k] - m_k| > \gamma \cdot 1{,}4826\,\text{MAD}_k$; Pearson, 2002) seguido de un **promedio móvil exponencial (EMA)**:

$$y_f[k] = \alpha\, y_{\text{Hampel}}[k] + (1 - \alpha)\, y_f[k-1], \qquad \alpha \in (0, 1] \tag{5}$$

Finalmente, el lazo cerrado se evalúa con métricas temporales ($t_r$, $t_s$, $M_p$, $e_{ss}$), criterios integrales de error y variación total de control ($TV_u$) (Ogata, 2010; Skogestad, 2003):

$$\text{IAE} = \int_{0}^{T} |e(t)|\, dt, \qquad \text{ISE} = \int_{0}^{T} e(t)^2\, dt, \qquad \text{ITAE} = \int_{0}^{T} t\, |e(t)|\, dt \tag{6}$$

$$TV_u = \sum_{k=1}^{N} \big|u[k] - u[k-1]\big| \tag{7}$$

Estas ecuaciones fundamentan el modelado térmico del invernadero, la sintonización híbrida SIMC/Optuna y la implementación discreta en el nodo embebido.

#### 2.2.1.3 Modelos de inteligencia artificial, visión por computadora y fusión multimodal de riesgo

Las redes neuronales convolucionales (**CNN**) extraen jerarquías espaciales desde bordes cromáticos hasta morfologías de lesiones (LeCun et al., 2015). Mediante **aprendizaje por transferencia** (Pan & Yang, 2010), se reutilizan pesos preentrenados para reducir el sobreajuste en conjuntos agrícolas limitados, distinguiendo entre clasificación foliar global y **detección de objetos** con cajas delimitadoras (semántica de hoja completa frente a lesión o vector). Frente a detectores de dos etapas como **Faster R-CNN** (Ren et al., 2017), la familia **YOLO** de una etapa (Redmon et al., 2016) ofrece baja latencia en CPU.

El sistema adopta **YOLO11n** y **YOLO26n** (Ultralytics, 2026); este último incorpora inferencia *NMS-free*, supresión de pérdida DFL, balanceo *ProgLoss*, asignación *STAL* para objetos pequeños y optimizador *MuSGD*. Para evitar pérdida de resolución en insectos diminutos y lesiones tempranas, se integra **SAHI** (*Slicing Aided Hyper Inference*), ejecutando el detector sobre parches superpuestos de $320 \times 320$ píxeles antes de fusionar cajas (Akyon et al., 2022). Durante el entrenamiento se aplica aumento de datos y filtrado de duplicados para prevenir **fuga de datos**, evaluando con *Precision*, *Recall*, *F1-Score*, **IoU** y **mAP@0.50 / mAP@0.50:0.95** (Padilla et al., 2020), mitigando el cambio de dominio entre *PlantVillage* (Mohanty et al., 2016) y *PlantDoc* (Singh et al., 2020) con despliegue en **ONNX Runtime**.

Para anticipar brotes antes de síntomas visibles, el riesgo bioclimático se modela con **XGBoost** (Chen & Guestrin, 2016), ajustado mediante **calibración isotónica** (Zadrozny & Elkan, 2002) y evaluado con **Brier Score** (Brier, 1950), **ROC-AUC** (Fawcett, 2006) y **PR-AUC** (Saito & Rehmsmeier, 2015). Su interpretabilidad local se obtiene con valores **SHAP** (Lundberg & Lee, 2017), integrándose en una **fusión multimodal ponderada** con la evidencia visual de YOLO+SAHI (**Figura 3**).

**Figura 3**  
*Flujo conceptual de detección visual con YOLO y SAHI y fusión multimodal mediante XGBoost y valores SHAP*

![Flujo conceptual de visión YOLO+SAHI y fusión XGBoost/SHAP](/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/figuras/fig3_flujo_vision_sahi_fusion.png)

*Nota.* Elaboración propia con base en Akyon et al. (2022), Chen y Guestrin (2016), Lundberg y Lee (2017), Ultralytics (2026) y Zadrozny y Elkan (2002).

Esta sinergia permite detectar anomalías en CPU con baja latencia y emitir alertas explicables que retroalimentan al lazo supervisor.

---

### 2.2.2 Fundamentos tecnológicos

La arquitectura del prototipo sigue las recomendaciones **ITU-T Y.4000** (ITU, 2012; Atzori et al., 2010) y **ISO/IEC 30141** (ISO/IEC, 2018, 2024), articulándose en cuatro capas —percepción en borde, red y transporte, procesamiento/*middleware* y aplicación— bajo el Modelo en V de **VDI/VDE 2206** (2021) (**Figura 4**).

**Figura 4**  
*Arquitectura IoT por capas basada en ISO/IEC 30141 e ITU-T Y.4000 alineada al prototipo*

![Arquitectura IoT por capas ISO/IEC 30141 e ITU-T Y.4000](/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/figuras/fig4_arquitectura_iot_capas.png)

*Nota.* Elaboración propia con base en ISO/IEC (2018, 2024), ITU (2012), Boeckl et al. (2019) y VDI/VDE (2021).

El nodo de campo emplea un microcontrolador **ESP32** (Xtensa® LX6 doble núcleo, 240 MHz, 520 KB SRAM, Wi-Fi 802.11 b/g/n) con SAR ADC de 12 bits, **LEDC PWM** por hardware, buses $\text{I}^2\text{C}$/OneWire y **Watchdog Timer** de 10 s (Espressif Systems, 2023). La **Tabla 4** detalla los transductores integrados.

**Tabla 4**  
*Especificaciones técnicas de los sensores implementados en el nodo de campo*

| Sensor | Variable medida | Principio físico | Interfaz / Pin | Rango y exactitud nominal |
| :--- | :--- | :--- | :--- | :--- |
| **Sensirion SHT31** | T° y HR del aire | CMOSens® capacitivo + *bandgap* | $\text{I}^2\text{C}$ (`0x44`) | $-40\text{ a }+125\,^\circ\text{C}$ ($\pm 0{,}2\,^\circ\text{C}$); $0\text{–}100\,\%\text{ HR}$ ($\pm 2\,\%$) |
| **Rohm BH1750FVI** | Iluminancia | Fotodiodo $V(\lambda)$ + ADC 16 bits | $\text{I}^2\text{C}$ (`0x23`) | $1\text{–}65.535\text{ lx}$ (ext. $100.000\text{ lx}$); $\pm 20\,\%$ |
| **DS18B20** | T° del suelo | Unión semiconductora | OneWire | $-55\text{ a }+125\,^\circ\text{C}$ ($\pm 0{,}5\,^\circ\text{C}$); 9–12 bits |
| **Capacitivo v1.2** | Humedad suelo | Permitividad ($\varepsilon_r$) + NE555 | ADC (`GPIO 34`) | Salida ~1,0–3,0 V; sin corrosión electrolítica |
| **Flotador magnético** | Nivel de agua | *Reed switch* + imán | Digital (`GPIO 35`) | Binario (protección marcha en seco) |

*Nota.* Datos nominales de Analog Devices (2019), ROHM Semiconductor (2011) y Sensirion (2022).

El **SHT31** supera en estabilidad al DHT22 (Sensirion, 2022), el **capacitivo v1.2** evita la electrólisis de sondas resistivas YL-69, y, como extensión hidráulica, la **caudalimetría de efecto Hall** posibilita cuantificar el consumo hídrico ($\text{L/m}^2/\text{semana}$). La etapa de potencia integra un **calefactor PTC 220 V AC** con SSR *zero-cross* (ventana 2.000 ms, `GPIO 23`), un **extractor DC 12 V** gobernado por MOSFET **IRLZ44N** ($55\,\text{V}$, $47\,\text{A}$, $R_{DS(\text{on})} \le 22\,\text{m}\Omega$; Infineon Technologies, 2014) con **PWM a 25 kHz** (`GPIO 19`), y relés optoacoplados para **humidificador ultrasónico** (`GPIO 18`) y **bomba de diafragma** (`GPIO 26`).

Las comunicaciones emplean **MQTT** (ISO/IEC 20922, 2016) sobre Wi-Fi (QoS 0 para telemetría 1 Hz; QoS 1 para consignas) frente a **CoAP** (Shelby et al., 2014) y **HTTP/REST** (**Tabla 5**).

**Tabla 5**  
*Comparación técnica de protocolos de comunicación IoT*

| Criterio | MQTT (ISO/IEC 20922) | CoAP (RFC 7252) | HTTP/REST |
| :--- | :--- | :--- | :--- |
| **Transporte / Paradigma** | TCP / Pub-Sub (*broker*) | UDP / Petición-Respuesta | TCP / Petición-Respuesta |
| **Fiabilidad / Sobrecarga** | QoS 0, 1, 2 / Muy baja (≥2 B) | CON / NON / Muy baja (4 B) | TCP / Alta (cabeceras texto) |
| **Uso en el proyecto** | **Telemetría 1 Hz y comandos** | Descartado (6LoWPAN) | **APIs de gestión e inferencia** |

*Nota.* Elaboración propia basada en ISO/IEC (2016) y Shelby et al. (2014).

El *broker* **Mosquitto 2.0.18** alimenta a **Telegraf 1.30.0 → InfluxDB 2.7.5 → Grafana 10.4.1**, junto con **FastAPI**, **Django**, alertas en **Telegram** y persistencia relacional en **SQLite WAL** (SQLite Consortium, 2024). Bajo computación en el borde (Shi et al., 2016), el ESP32 ejecuta el filtrado y el PID a 10 Hz localmente para sostener la estabilidad ante caídas de red, aplicando controles de ciberseguridad IoT (Boeckl et al., 2019) con autenticación **PBKDF2-SHA512** en Mosquitto, *tokens* de API y validación física de rangos.

De este modo, la plataforma tecnológica descrita integra adquisición determinista en el nodo ESP32, mensajería ligera MQTT y persistencia dual para soportar el control climático en tiempo real y la analítica fitosanitaria del prototipo.

---

## 2.3 Marco conceptual y contextual

### 2.3.1 Conceptos centrales

Con el fin de unificar el vocabulario técnico del estudio, se definen dieciséis conceptos centrales alineados con la arquitectura del proyecto:

1. **Sistema ciberfísico (CPS).** Integración de cómputo, comunicación y control con procesos físicos mediante retroalimentación en tiempo real (Lee, 2008; Baheti & Gill, 2011).
2. **IoT agrícola.** Interconexión de sensores, microcontroladores y actuadores mediante protocolos ligeros para adquirir y procesar variables agroclimáticas en tiempo real (Ayaz et al., 2019; Farooq et al., 2020).
3. **Microclima de invernadero.** Condiciones físicas inmediatas que rodean al dosel vegetal en un volumen semicerrado según su balance energético e hídrico (van Straten et al., 2011).
4. **Déficit de presión de vapor (DPV / VPD).** Gradiente entre presión de vapor de saturación ($e_s$) y real ($e_a$) en kPa que impulsa la transpiración y regula los estomas (Allen et al., 1998).
5. **Punto de rocío ($T_{dp}$).** Temperatura a la cual el aire alcanza saturación ($100\,\%\text{ HR}$), generando agua libre sobre las hojas propicia para *Phytophthora infestans* (Allen et al., 1998; Andrade-Piedra et al., 2005).
6. **Controlador PID.** Algoritmo en lazo cerrado que combina acciones proporcional ($K_p$), integral ($K_i$) y derivativa ($K_d$) sobre el error para estabilizar el proceso (Åström & Hägglund, 1995).
7. **Sistema FOPDT.** Modelo lineal de primer orden con tiempo muerto caracterizado por ganancia ($K$), constante de tiempo ($\tau$) y retardo ($\theta$) (Skogestad, 2003).
8. **Control en rango partido (*split-range*).** Partición de una única señal continua de control para comandar dos actuadores opuestos —calefactor y extractor— de forma excluyente (Seborg et al., 2016).
9. **Control en cascada.** Arquitectura jerárquica donde un lazo externo supervisor ajusta dinámicamente la consigna de un lazo interno rápido (Åström & Hägglund, 1995; Seborg et al., 2016).
10. **Aprendizaje profundo y visión por computadora.** Redes neuronales multicapa que aprenden representaciones visuales jerárquicas directamente desde píxeles (LeCun et al., 2015).
11. **Detección de objetos frente a clasificación.** Localización de múltiples instancias mediante cajas delimitadoras evaluadas con IoU y mAP, frente a una etiqueta global única (Amjoud & Amrouch, 2023; Padilla et al., 2020).
12. **Detección temprana de plagas.** Identificación incipiente de síntomas (severidad $\le 5\,\%$) o vectores antes de umbrales epidémicos, apoyada en criterios bioclimáticos (AHDB, 2020; Wilches Ortiz et al., 2022).
13. **Manejo Integrado de Plagas (MIP).** Estrategia sistémica que combina monitoreo, umbrales de acción y control ambiental para mantener plagas bajo el nivel de daño económico (Cruz-Trujillo et al., 2021; Stern et al., 1959).
14. **Telemetría y serie temporal.** Adquisición, transmisión y almacenamiento cronológico indexado por *timestamp* para auditar redes y entrenar modelos (Chanchí-Golondrino et al., 2022; OASIS, 2014).
15. **Computación en el borde (*Edge*) frente a la nube.** Ejecución local de tareas críticas de baja latencia (PID a 10 Hz) en el nodo físico, reservando al servidor la analítica pesada (Shi et al., 2016; Liu et al., 2021).
16. **Fusión multimodal e IA explicable (XAI).** Combinación de datos climáticos y visuales con atribuciones cuantitativas (SHAP) para auditar cada alerta (Chen & Guestrin, 2016; Lundberg & Lee, 2017).

Estos dieciséis conceptos delimitan con precisión el dominio terminológico que articula la fundamentación teórica con el diseño metodológico.

### 2.3.2 Contexto institucional y marco legal

#### Contexto institucional y productivo

El proyecto se enmarca en la **Universidad Salesiana de Bolivia (USB)**, Campus La Paz —Zona Achachicala (Av. Chacaltaya N.º 1258, `16°31'20.1"S, 68°07'25.6"W`, ~**3.600–3.650 m s. n. m.**)—, dentro de la **Carrera de Ingeniería de Sistemas** (USB, 2026a, 2026b). Dicha altitud impone baja presión barométrica, elevada amplitud térmica diaria y riesgo de heladas nocturnas que condicionan el cultivo protegido.

La papa (*Solanum tuberosum* L.) tiene relevancia alimentaria en Bolivia y la región andina (Devaux et al., 2020). En los cuadros del Instituto Nacional de Estadística [INE] consultados el 1 de diciembre de 2026, el año agrícola **2021–2022 (preliminar)** registra aproximadamente **196.068 ha** y **1.254.891 t** de papa en Bolivia; para **2022–2023 (preliminar)** se registran **208.897 ha** y **1.167.305 t**. En La Paz, las mismas series registran **55.789 ha y 269.672 t** en 2021–2022 y **61.237 ha y 190.796 t** en 2022–2023 (INE, s. f.-a, s. f.-b). Son años agrícolas, no años civiles; la nota del cultivo incluye la campaña de invierno del año anterior. Se conservaron los archivos, las celdas y sus hashes en el informe de verificación. Las cifras sustituyen los intervalos incompatibles del borrador, sin atribuir causalmente sus variaciones a heladas o plagas ni extrapolarlas al recinto de la tesis. [DATO FALTANTE: fuente primaria para el diagnóstico productivo local y sus causas.]

#### Marco legal boliviano y normativo técnico aplicable

El prototipo se inscribe en disposiciones constitucionales, leyes sectoriales y normas técnicas vigentes verificadas al **16 de noviembre de 2026**, con carácter estrictamente técnico-académico. La **Constitución Política del Estado (CPE, 2009)** establece el derecho a la alimentación (Art. 16), el mandato universitario en investigación y TIC (Art. 103), la conservación ambiental (Art. 342) y la soberanía alimentaria (Arts. 405 y 407) (Estado Plurinacional de Bolivia, 2009). En el ámbito agrario y ambiental aplican la **Ley N.º 144** (Revolución Productiva Comunitaria Agropecuaria, 2011), la **Ley N.º 300** (Madre Tierra y Vivir Bien, 2012) y la **Ley N.º 1333** (Medio Ambiente, 1992) (Estado Plurinacional de Bolivia, 2011a, 2012; República de Bolivia, 1992). En sanidad vegetal e innovación rigen la **Ley N.º 830** (2016) —que consolidó al **SENASAG** derogando los arts. 2–4 de la **Ley N.º 2061** (2000)— y el **Decreto Supremo N.º 29611** (2008) que creó el **INIAF** (Estado Plurinacional de Bolivia, 2008, 2016; República de Bolivia, 2000). En telecomunicaciones y estándares técnicos aplican la **Ley N.º 164** (2011), la norma eléctrica boliviana **NB 777:2024** (IBNORCA, 2024), **ISO/IEC 20922:2016** (MQTT) e **ISO/IEC 30141:2024** (arquitectura IoT) (Estado Plurinacional de Bolivia, 2011b; ISO/IEC, 2016, 2024) (**Tabla 6**).

**Tabla 6**  
*Síntesis del marco legal boliviano y normativo técnico aplicable al proyecto*

| Norma / Estándar | Año | Ente emisor | Relación directa con el proyecto | Vigencia verificada |
| :--- | :--- | :--- | :--- | :--- |
| CPE (Arts. 16, 103, 342, 405, 407) | 2009 | Estado Plurinacional de Bolivia | Derecho alimentario, rol universitario en TIC y soberanía alimentaria. | Vigente (16/11/2026) |
| Ley N.º 144 | 2011 | Asamblea Legislativa Plurinacional | Innovación y productividad sostenible en cultivos estratégicos (papa). | Vigente (16/11/2026) |
| Ley N.º 300 | 2012 | Asamblea Legislativa Plurinacional | Manejo agroecológico y reducción de agroquímicos mediante MIP. | Vigente (16/11/2026) |
| Ley N.º 1333 | 1992 | Congreso Nacional de Bolivia | Conservación hídrica y prevención de contaminación ambiental. | Vigente (16/11/2026) |
| Ley N.º 830 y Ley N.º 2061 | 2016 / 2000 | Asamblea / Congreso Nacional | Régimen fitosanitario (SENASAG); Ley 830 derogó arts. 2–4 de Ley 2061. | Ley 830 vigente |
| Decreto Supremo N.º 29611 | 2008 | Órgano Ejecutivo de Bolivia | Investigación agropecuaria y certificación de semilla (INIAF). | Vigente (16/11/2026) |
| Ley N.º 164 | 2011 | Asamblea Legislativa Plurinacional | Regulación del espectro radioeléctrico y enlaces TIC (Wi-Fi IoT). | Vigente (16/11/2026) |
| Norma Boliviana NB 777 | 2024 | IBNORCA | Seguridad eléctrica en baja tensión (etapa 220 V AC del calefactor). | Vigente, 3.ª rev. |
| ISO/IEC 20922 (MQTT v3.1.1) | 2016 | ISO / IEC / OASIS | Estandarización de mensajería publicación/suscripción IoT. | Vigente (16/11/2026) |
| ISO/IEC 30141 (IoT) | 2024 | ISO / IEC | Arquitectura de referencia, interoperabilidad y resiliencia IoT. | Vigente, 2.ª ed. |

*Nota.* Elaboración propia con base en textos oficiales consultados el 16 de noviembre de 2026 en la Gaceta Oficial de Bolivia, LexiVox, IBNORCA e ISO/IEC.

La articulación del contexto institucional de la USB en Achachicala, la relevancia productiva paceña y el marco normativo vigente otorga pertinencia social y respaldo técnico al sistema integrado IoT–PID–IA.

---

## Síntesis del capítulo

La fundamentación teórica, tecnológica y legal desarrollada proporciona el soporte integral para el diseño metodológico del Capítulo III. A partir de los vacíos del estado del arte (Tablas 1 y 2), se definieron los umbrales fisiológicos y epidemiológicos de *Solanum tuberosum* L. a 3.600 m s. n. m. (Tabla 3 y Figura 1), el modelado FOPDT y control PID discreto en rango partido y cascada con filtrado Hampel–EMA (Figura 2 y Ecuaciones 1–7), y el flujo de visión YOLO26n/YOLO11n + SAHI fusionado con XGBoost y SHAP (Figura 3). Asimismo, la arquitectura IoT por capas (Figura 4, Tablas 4 y 5) y el marco legal aplicable (Tabla 6) sientan las bases para estructurar en el Capítulo III la ingeniería en Modelo en V y la validación cuasiexperimental comparativa.

---

## Referencias

Agriculture and Horticulture Development Board [AHDB]. (2020). *Development and implementation of a new national warning system for potato late blight in Great Britain (Hutton Criteria)*. AHDB Horticulture. https://horticulture.ahdb.org.uk/development-and-implementation-of-a-new-national-warning-system-for-potato-late-blight-in-great-britain-hutton-criteria

Agrios, G. N. (2005). *Plant pathology* (5.ª ed.). Elsevier Academic Press.

Aguilar Polit, M. A. (2025). *Evaluación de la eficiencia en el crecimiento de la papa “Solanum phureja” mediante el uso de IoT y sensórica en producción hidropónica* [Trabajo de titulación, Universidad Internacional SEK Ecuador; grado específico por aclarar]. https://repositorio.uisek.edu.ec/handle/123456789/5442

Akiba, T., Sano, S., Yanase, T., Ohta, T., & Koyama, M. (2019). Optuna: A next-generation hyperparameter optimization framework. En *Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining* (pp. 2623–2631). ACM. https://doi.org/10.1145/3292500.3330701

Akyon, F. C., Altinuc, S. O., & Temizel, A. (2022). Slicing aided hyper inference and fine-tuning for small object detection. En *2022 IEEE International Conference on Image Processing (ICIP)* (pp. 966–970). IEEE. https://doi.org/10.1109/ICIP46576.2022.9897990

Allen, R. G., Pereira, L. S., Raes, D., & Smith, M. (1998). *Crop evapotranspiration: Guidelines for computing crop water requirements* (FAO Irrigation and Drainage Paper No. 56). Food and Agriculture Organization of the United Nations. https://www.fao.org/4/x0490e/x0490e00.htm

Amjoud, A. B., & Amrouch, M. (2023). Object detection using deep learning, CNNs and vision transformers: A review. *IEEE Access*, *11*, 35479–35516. https://doi.org/10.1109/ACCESS.2023.3266093

Analog Devices. (2019). *DS18B20: Programmable resolution 1-Wire digital thermometer* [Hoja de datos]. https://www.analog.com/media/en/technical-documentation/data-sheets/DS18B20.pdf

Andrade-Piedra, J. L., Hijmans, R. J., Forbes, G. A., Fry, W. E., & Nelson, R. J. (2005). Simulation of potato late blight in the Andes. I: Modification and parameterization of the LATEBLIGHT model. *Phytopathology*, *95*(10), 1191–1199. https://doi.org/10.1094/PHYTO-95-1191

Arias Barragán, L., Aparicio, A., Alirio González, R., Nuncira, T., & Penagos, D. (2025). Invernadero inteligente con control de variables de cultivos usando herramientas de IA. *Encuentro Internacional de Educación en Ingeniería (ACOFI)*. https://doi.org/10.26507/paper.4274

Åström, K. J., & Hägglund, T. (1995). *PID controllers: Theory, design, and tuning* (2.ª ed.). Instrument Society of America.

Atzori, L., Iera, A., & Morabito, G. (2010). The Internet of Things: A survey. *Computer Networks*, *54*(15), 2787–2805. https://doi.org/10.1016/j.comnet.2010.05.010

Ayaz, M., Ammad-Uddin, M., Sharif, Z., Mansour, A., & Aggoune, E.-H. M. (2019). Internet-of-Things (IoT)-based smart agriculture: Toward making the fields talk. *IEEE Access*, *7*, 129551–129583. https://doi.org/10.1109/ACCESS.2019.2932609

Baheti, R., & Gill, H. (2011). Cyber-physical systems. En T. Samad & A. M. Annaswamy (Eds.), *The impact of control technology* (pp. 161–166). IEEE Control Systems Society.

Bergstra, J., Bardenet, R., Bengio, Y., & Kégl, B. (2011). Algorithms for hyper-parameter optimization. En *Advances in Neural Information Processing Systems* (Vol. 24, pp. 2546–2554). Curran Associates.

Boeckl, K., Fagan, M., Fisher, W., Lefkovitz, N., Megas, K., Nadeau, E., Piccarreta, B., O’Rourke, D. G., & Scarfone, K. (2019). *Considerations for managing Internet of Things (IoT) cybersecurity and privacy risks* (NISTIR 8228). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.IR.8228

Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review*, *78*(1), 1–3. https://doi.org/10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2

Centro de Investigación y Promoción del Campesinado [CIPCA]. (2022). *La producción de papa en Bolivia y su importancia en la seguridad alimentaria del altiplano*. CIPCA. https://www.cipca.org.bo/ [FUENTE POR CONFIRMAR: título y año heredados no acreditados; no se usa para respaldar afirmaciones. Consulta del 01/12/2026 en verificacion_fuentes.md.]

Chanchí-Golondrino, G. E., Ospina-Alarcón, M. A., & Saba, M. (2022). Sistema IoT para el monitoreo de variables climatológicas en cultivos de agricultura urbana. *Revista Científica*, *44*(2), 257–271. https://doi.org/10.14483/23448350.18470

Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. En *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD '16)* (pp. 785–794). ACM. https://doi.org/10.1145/2939672.2939785

Cohen, G. H., & Coon, G. A. (1953). Theoretical consideration of retarded control. *Transactions of the ASME*, *75*(5), 827–834.

Cruz Huanca, G. (2022). *Automatizacion y gestion de procesos de cultivos aeroponicos verticales utilizando tecnología IoT* [Registro institucional de trabajo de diplomado, Universidad Mayor de San Simón; PDF restringido]. http://ddigital.umss.edu.bo/handle/123456789/34974

Cruz-Trujillo, J. J., Hernández-Gutiérrez, V., Sánchez-Leal, L. C., & Fuentes-Quintero, L. S. (2021). Alternativas de control biorracionales sobre *Phytophthora infestans*, fitopatógeno causante de la gota en papa. *Nova*, *19*(36), 31–48. https://doi.org/10.22490/24629448.5287

Devaux, A., Goffart, J.-P., Petsakos, A., Kromann, P., Gatto, M., Okello, J. J., Suarez, V., & Hareau, G. (2020). Global food security, contributions from sustainable potato agri-food systems. En H. Campos & O. Ortiz (Eds.), *The potato crop: Its agricultural, nutritional and social contribution to humankind* (pp. 3–35). Springer. https://doi.org/10.1007/978-3-030-28683-5_1

Donaire Eguívar, R., & Garcia, W. (2006). Alternativa agroecológica para el control del tizón tardío, *Phytophthora infestans*, de la papa en Colomi - Bolivia. *Acta Nova*, *3*(3), 564–577. https://www.scielo.org.bo/scielo.php?pid=S1683-07892006000200009&script=sci_arttext

Espressif Systems. (2023). *ESP32 series datasheet* (Version 4.3). https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf

Estado Plurinacional de Bolivia. (2008). *Decreto Supremo N.º 29611, de 25 de junio de 2008, que crea el Instituto Nacional de Innovación Agropecuaria y Forestal (INIAF)*. Gaceta Oficial del Estado Plurinacional de Bolivia. https://www.gacetaoficialdebolivia.gob.bo/

Estado Plurinacional de Bolivia. (2009). *Constitución Política del Estado Plurinacional de Bolivia*. Gaceta Oficial del Estado Plurinacional de Bolivia. https://www.gacetaoficialdebolivia.gob.bo/

Estado Plurinacional de Bolivia. (2011a). *Ley N.º 144, de 26 de junio de 2011, Ley de la Revolución Productiva Comunitaria Agropecuaria*. Gaceta Oficial del Estado Plurinacional de Bolivia. https://www.gacetaoficialdebolivia.gob.bo/

Estado Plurinacional de Bolivia. (2011b). *Ley N.º 164, de 8 de agosto de 2011, Ley General de Telecomunicaciones, Tecnologías de Información y Comunicación, y del Servicio Postal*. Gaceta Oficial del Estado Plurinacional de Bolivia. https://www.gacetaoficialdebolivia.gob.bo/

Estado Plurinacional de Bolivia. (2012). *Ley N.º 300, de 15 de octubre de 2012, Ley Marco de la Madre Tierra y Desarrollo Integral para Vivir Bien*. Gaceta Oficial del Estado Plurinacional de Bolivia. https://www.gacetaoficialdebolivia.gob.bo/

Estado Plurinacional de Bolivia. (2016). *Ley N.º 830, de 6 de septiembre de 2016, Ley de Sanidad Agropecuaria e Inocuidad Alimentaria*. Gaceta Oficial del Estado Plurinacional de Bolivia. https://www.gacetaoficialdebolivia.gob.bo/

Farooq, M. S., Riaz, S., Abid, A., Umer, T., & Zikria, Y. B. (2020). Role of IoT technology in agriculture: A systematic literature review. *Electronics*, *9*(2), 319. https://doi.org/10.3390/electronics9020319

Fawcett, T. (2006). An introduction to ROC analysis. *Pattern Recognition Letters*, *27*(8), 861–874. https://doi.org/10.1016/j.patrec.2005.10.010

Haverkort, A. J. (2018). *Potato handbook: Crop of the future*. PotatoWorld.

Huang, S., Xiang, H., Leng, C., Dai, T., & He, G. (2024). Intelligent regulation of temperature and humidity in vegetable greenhouses based on Single Neuron PID algorithm. *Electronics*, *13*(11), 2083. https://doi.org/10.3390/electronics13112083

Infineon Technologies. (2014). *IRLZ44N: HEXFET power MOSFET* [Hoja de datos]. https://www.infineon.com/dgdl/irlz44npbf.pdf

Instituto Boliviano de Normalización y Calidad [IBNORCA]. (2024). *Norma Boliviana NB 777 (Partes 1–4): Diseño y construcción de instalaciones eléctricas interiores en baja tensión* (3.ª rev.). IBNORCA. https://www.ibnorca.org/

Instituto Nacional de Estadística [INE]. (s. f.-a). *Bolivia: Producción por año agrícola, según cultivos, 1984–2025* [Conjunto de datos; incluye hojas departamentales]. Recuperado el 1 de diciembre de 2026, de https://nube.ine.gob.bo/index.php/s/sDryAo3LRxEvQcr/download

Instituto Nacional de Estadística [INE]. (s. f.-b). *Bolivia: Superficie cultivada, por año agrícola, según cultivo, 1984–2025* [Conjunto de datos; incluye hojas departamentales]. Recuperado el 1 de diciembre de 2026, de https://nube.ine.gob.bo/index.php/s/6kBAE1i0Ys4tF0U/download

Instituto Nacional de Innovación Agropecuaria y Forestal [INIAF]. (2023). *Certificación y producción de semilla de papa de calidad en el Altiplano boliviano*. Ministerio de Desarrollo Rural y Tierras. [FUENTE POR CONFIRMAR: título y año heredados no acreditados; no se usa para respaldar afirmaciones. Consulta del 01/12/2026 en verificacion_fuentes.md.]

International Organization for Standardization & International Electrotechnical Commission [ISO/IEC]. (2016). *Information technology — Message Queuing Telemetry Transport (MQTT) v3.1.1* (ISO/IEC 20922:2016). https://www.iso.org/standard/69466.html

International Organization for Standardization & International Electrotechnical Commission [ISO/IEC]. (2018). *Internet of Things (IoT) — Reference architecture* (ISO/IEC 30141:2018). https://www.iso.org/standard/65695.html

International Organization for Standardization & International Electrotechnical Commission [ISO/IEC]. (2024). *Internet of Things (IoT) — Reference architecture* (ISO/IEC 30141:2024, 2.ª ed.). ISO.

International Telecommunication Union [ITU]. (2012). *Overview of the Internet of things* (Recommendation ITU-T Y.4000/Y.2060). https://www.itu.int/rec/T-REC-Y.2060-201206-I

Kroschel, J., Mujica, N., Okonya, J., & Alyokhin, A. (2020). Insect pests affecting potatoes in tropical, subtropical, and temperate regions. En H. Campos & O. Ortiz (Eds.), *The potato crop: Its agricultural, nutritional and social contribution to humankind* (pp. 251–306). Springer. https://doi.org/10.1007/978-3-030-28683-5_8

LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. *Nature*, *521*(7553), 436–444. https://doi.org/10.1038/nature14539

Lee, E. A. (2008). Cyber physical systems: Design challenges. En *2008 11th IEEE International Symposium on Object and Component-Oriented Real-Time Distributed Computing (ISORC)* (pp. 363–369). IEEE. https://doi.org/10.1109/ISORC.2008.25

Li, J., Chen, H., Li, G., Liu, Y., Yang, Y., Liu, X., & Wang, C. Y. (2024). Detection method of potato leaf disease based on YOLOv5s. *Journal of Agricultural Engineering*, *55*(3), 1587. https://doi.org/10.4081/jae.2024.1587

Li, J., Wu, J., Liu, R., Shu, G., Liu, X., Zhu, K., Wang, C. L., & Zhu, T. (2024). Potato late blight leaf detection in complex environments. *Scientific Reports*, *14*, 30519. https://doi.org/10.1038/s41598-024-82272-3

Liu, Y., Ma, X., Shu, L., Hancke, G. P., & Abu-Mahfouz, A. M. (2021). From Industry 4.0 to Agriculture 4.0: Current status, enabling technologies, and research challenges. *IEEE Transactions on Industrial Informatics*, *17*(6), 4322–4334. https://doi.org/10.1109/TII.2020.3003910

Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. En *Advances in Neural Information Processing Systems* (Vol. 30, pp. 4765–4774). Curran Associates. https://doi.org/10.48550/arXiv.1705.07874

Mac, T. T., Nguyen, T.-D., Dang, H.-K., Nguyen, D.-T., & Nguyen, X.-T. (2024). Intelligent agricultural robotic detection system for greenhouse tomato leaf diseases using soft computing techniques and deep learning. *Scientific Reports*, *14*, 23887. https://doi.org/10.1038/s41598-024-75285-5

Mamani Rivas, R. (2021). *Diseño de la automatización de un invernadero, para el cultivo de tomate* [Registro institucional de trabajo, Universidad Mayor de San Simón; grado específico y año de portada por confirmar, PDF restringido]. http://ddigital.umss.edu.bo/handle/123456789/25048

Ministerio de Desarrollo Productivo y Economía Plural. (2022). *Boletín estadístico del sector agropecuario: Cultivo de papa en el departamento de La Paz*. Estado Plurinacional de Bolivia. https://www.produccion.gob.bo/ [FUENTE POR CONFIRMAR: título y año heredados no acreditados; no se usa para respaldar afirmaciones. Consulta del 01/12/2026 en verificacion_fuentes.md.]

Ministerio de Desarrollo Rural y Tierras [MDRyT]. (2023). *Observatorio Agroambiental y Productivo (OAP): Reporte de producción agrícola nacional*. Estado Plurinacional de Bolivia. [FUENTE POR CONFIRMAR: título y año heredados no acreditados; no se usa para respaldar afirmaciones. Consulta del 01/12/2026 en verificacion_fuentes.md.]

Mohanty, S. P., Hughes, D. P., & Salathé, M. (2016). Using deep learning for image-based plant disease detection. *Frontiers in Plant Science*, *7*, Article 1419. https://doi.org/10.3389/fpls.2016.01419

OASIS. (2014). *MQTT Version 3.1.1* [OASIS Standard]. https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html

Ogata, K. (2010). *Modern control engineering* (5.ª ed.). Prentice Hall.

Organización de las Naciones Unidas para la Alimentación y la Agricultura [FAO]. (2009). *Año Internacional de la Papa 2008: Nueva luz sobre un tesoro enterrado*. FAO.

Organización de las Naciones Unidas para la Alimentación y la Agricultura [FAO]. (2013). *Good agricultural practices for greenhouse vegetable crops: Principles for Mediterranean climate areas* (FAO Plant Production and Protection Paper No. 217). FAO.

Padilla, R., Netto, S. L., & da Silva, E. A. B. (2020). A survey on performance metrics for object-detection algorithms. En *2020 International Conference on Systems, Signals and Image Processing (IWSSIP)* (pp. 237–242). IEEE. https://doi.org/10.1109/IWSSIP48289.2020.9145130

Pan, S. J., & Yang, Q. (2010). A survey on transfer learning. *IEEE Transactions on Knowledge and Data Engineering*, *22*(10), 1345–1359. https://doi.org/10.1109/TKDE.2009.191

Pearson, R. K. (2002). Outliers in process modeling and identification. *IEEE Transactions on Control Systems Technology*, *10*(1), 55–63. https://doi.org/10.1109/87.974338

Perez Rojas, H., & Cortes, M. de P. (2007). *Simulación y control de la temperatura dentro de un invernadero* [Trabajo de grado para optar al título de Ingeniero de Diseño y Automatización Electrónica, Universidad de La Salle]. https://hdl.handle.net/20.500.14625/25016

Pineda Medina, D., Miranda Cabrera, I., Alfonso de la Cruz, R., Guerra Arzuaga, L., Canales Becerra, H., Gonzáles Torres, J., & Amari, S. (2023). Sistema para el diagnóstico de plagas de *Solanum tuberosum* L. mediante técnicas de inteligencia artificial. *Revista de Protección Vegetal*, *38*, e16. https://censa.edicionescervantes.com/index.php/RPV/article/view/1298

Redmon, J., Divvala, S., Girshick, R., & Farhadi, A. (2016). You Only Look Once: Unified, real-time object detection. En *2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)* (pp. 779–788). IEEE. https://doi.org/10.1109/CVPR.2016.91

Ren, S., He, K., Girshick, R., & Sun, J. (2017). Faster R-CNN: Towards real-time object detection with region proposal networks. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, *39*(6), 1137–1149. https://doi.org/10.1109/TPAMI.2016.2577031

República de Bolivia. (1992). *Ley N.º 1333, de 27 de abril de 1992, Ley del Medio Ambiente*. Gaceta Oficial de Bolivia. https://www.gacetaoficialdebolivia.gob.bo/

República de Bolivia. (2000). *Ley N.º 2061, de 16 de marzo de 2000, Ley de Creación del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria (SENASAG)*. Gaceta Oficial de Bolivia. https://www.gacetaoficialdebolivia.gob.bo/

ROHM Semiconductor. (2011). *BH1750FVI: Digital 16bit serial output type ambient light sensor IC* [Hoja de datos]. https://www.rohm.com/products/sensors-mems/ambient-light-sensor-ics/bh1750fvi-product [ENLACE PRIMARIO POR CONFIRMAR: la página de producto devuelve 404 el 01/12/2026; no se presenta como enlace reparado.]

Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLOS ONE*, *10*(3), Article e0118432. https://doi.org/10.1371/journal.pone.0118432

Seborg, D. E., Edgar, T. F., Mellichamp, D. A., & Doyle, F. J., III. (2016). *Process dynamics and control* (4.ª ed.). John Wiley & Sons.

Sensirion. (2022). *Datasheet SHT3x-DIS: Humidity and temperature sensor* (Version 7). https://sensirion.com/media/documents/213E6A3B/63A5A569/Datasheet_SHT3x_DIS.pdf

Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria [SENASAG]. (2022). *Manual de manejo integrado de plagas en el cultivo de papa*. Ministerio de Desarrollo Rural y Tierras. [FUENTE POR CONFIRMAR: título y año heredados no acreditados; no se usa para respaldar afirmaciones. Consulta del 01/12/2026 en verificacion_fuentes.md.]

Shelby, Z., Hartke, K., & Bormann, C. (2014). *The Constrained Application Protocol (CoAP)* (RFC 7252). Internet Engineering Task Force (IETF). https://doi.org/10.17487/RFC7252

Shi, W., Cao, J., Zhang, Q., Li, Y., & Xu, L. (2016). Edge computing: Vision and challenges. *IEEE Internet of Things Journal*, *3*(5), 637–646. https://doi.org/10.1109/JIOT.2016.2579198

Singh, D., Jain, N., Jain, P., Kayal, P., Kumawat, S., & Batra, N. (2020). PlantDoc: A dataset for visual plant disease detection. En *Proceedings of the 7th ACM IKDD CoDS and 25th COMAD* (pp. 249–253). ACM. https://doi.org/10.1145/3371158.3371196

Skogestad, S. (2003). Simple analytic rules for model reduction and PID controller tuning. *Journal of Process Control*, *13*(4), 291–309. https://doi.org/10.1016/S0959-1524(02)00062-8

SQLite Consortium. (2024). *Write-Ahead Logging*. SQLite Documentation. https://www.sqlite.org/wal.html

Stern, V. M., Smith, R. F., van den Bosch, R., & Hagen, K. S. (1959). The integrated control concept. *Hilgardia*, *29*(2), 81–101. https://doi.org/10.3733/hilg.v29n02p081

Struik, P. C. (2007). Responses of the potato plant to temperature. En D. Vreugdenhil, J. Bradshaw, C. Gebhardt, F. Govers, D. K. L. MacKerron, M. A. Taylor, & H. A. Ross (Eds.), *Potato biology and biotechnology: Advances and perspectives* (pp. 367–393). Elsevier. https://doi.org/10.1016/B978-044451018-1/50060-9

Ultralytics. (2026). *Ultralytics YOLO26: End-to-end NMS-free object detection documentation*. https://docs.ultralytics.com/models/yolo26/

Universidad Salesiana de Bolivia [USB]. (2026a). *Carrera de Ingeniería de Sistemas — Campus La Paz (Achachicala)*. https://www.usalesiana.edu.bo/

Universidad Salesiana de Bolivia [USB]. (2026b). *Misión, visión y modelo educativo salesiano*. https://www.usalesiana.edu.bo/

Valle-Medina, F. D., Castillo-Heredia, L. J., Correa-Peralta, M. A., & Guzmán-Seraquive, J. E. (2025). Clasificación de enfermedades en hojas de papa utilizando Transformadores de Visión. *Novasinergia*, *8*(1), 142–156. https://doi.org/10.37135/ns.01.15.06

van Straten, G., van Willigenburg, G., van Henten, E., & van Ooteghem, R. (2011). *Optimal control of greenhouse cultivation*. CRC Press. https://doi.org/10.1201/b10321

Verein Deutscher Ingenieure & Verband der Elektrotechnik Elektronik Informationstechnik [VDI/VDE]. (2021). *Development of mechatronic and cyber-physical systems* (VDI/VDE 2206:2021-11). Beuth Verlag.

Wardihani, E. D., Sari, E. U., Helmy, Nugroho, A. S., Badruzzaman, Y., Nursyahid, A., Setyawan, T. A., & Nugraha, M. F. I. (2024). Monitoring and controlling of IoT-based greenhouse parameters with the MQTT protocol. *Jurnal Nasional Teknik Elektro dan Teknologi Informasi*, *13*(1), 38–43. https://doi.org/10.22146/jnteti.v13i1.8564

Wilches Ortiz, W. A., Vargas Díaz, R., & Espitia Malagón, E. (2022). Efectos del clima y su relación con el tizón tardío (*Phytophthora infestans* (Mont.) de Bary) en cultivo de papa (*Solanum tuberosum* L.). *Siembra*, *9*(2), e4008. https://doi.org/10.29166/siembra.v9i2.4008

Zadrozny, B., & Elkan, C. (2002). Transforming classifier scores into accurate multiclass probability estimates. En *Proceedings of the Eighth ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD '02)* (pp. 694–699). ACM. https://doi.org/10.1145/775047.775151

Zhang, X., Bu, J., Zhou, X., & Wang, X. (2023). Automatic pest identification system in the greenhouse based on deep learning and machine vision. *Frontiers in Plant Science*, *14*, 1255719. https://doi.org/10.3389/fpls.2023.1255719

Ziegler, J. G., & Nichols, N. B. (1942). Optimum settings for automatic controllers. *Transactions of the ASME*, *64*(8), 759–765. https://doi.org/10.1115/1.4019264
