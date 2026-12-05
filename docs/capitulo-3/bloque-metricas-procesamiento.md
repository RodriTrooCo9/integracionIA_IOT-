## 3.5 Parámetros de evaluación (según objetivos)

La evaluación seguirá los tres objetivos específicos del Capítulo I tomado como referencia provisional. El primer objetivo corresponde a la calidad del registro; el segundo, al contraste de regulación térmica; y el tercero, a la identificación visual y oportunidad de alertas. Esta secuencia conserva las definiciones del Capítulo II y establece qué datos permitirán responder cada pregunta. Los indicadores se presentan como procedimientos previstos: su inclusión en una matriz no acredita mediciones locales ni anticipa resultados favorables.

Para evitar que una misma cifra represente fenómenos diferentes, se distinguirán el valor físico observado, la integridad de su registro, la respuesta del controlador y la interpretación visual. Una recepción completa de mensajes puede coexistir con mediciones sesgadas; una temperatura próxima a la consigna puede corresponder a un periodo exterior favorable; y una alerta rápida puede carecer de identificación correcta. Por ello, las dimensiones se evaluarán de forma complementaria y conservarán sus denominadores, condiciones y fuentes de referencia.

### 3.5.1 Continuidad y calidad del registro

El OE1 comprende temperatura del aire, humedad relativa y humedad del sustrato. La Tabla 14 organiza su medición sin atribuir al dispositivo una exactitud instalada que todavía no se ha acreditado. La comparación simultánea con una referencia permitirá describir diferencias bajo las condiciones observadas. El término calibración se reservará para un procedimiento documentado con referencias e incertidumbres identificadas, siguiendo la distinción metrológica entre calibración y ajuste (Joint Committee for Guides in Metrology [JCGM], 2012). Un ajuste de escala efectuado en el prototipo no constituirá por sí mismo trazabilidad metrológica.

**Tabla 14**
*Operacionalización de la continuidad y calidad del registro: OE1*

| Parámetro | Definición conceptual y tipo | Definición operacional, indicador y escala | Procedimiento, criterio y estado |
|---|---|---|---|
| Integridad del registro | Calidad informacional del seguimiento, según la definición operacional del Capítulo II. Variable de respuesta descriptiva; sin tratamiento causal propio. | Completitud: C = 100 × Nᵥ/Nₑ. Nᵥ: registros únicos válidos; Nₑ: registros esperados en la ventana prevista. Porcentaje, escala de razón. | Contabilizar por sensor y punto de recepción. Conservar duplicados identificados en el original. Frecuencia efectiva y calendario pendientes de verificación. |
| Continuidad | Disponibilidad temporal del seguimiento, definida en el Capítulo II. Dimensión temporal. | Cobertura: K = 100 × Dᵥ/Dₚ. Dᵥ: duración respaldada por intervalos válidos; Dₚ: duración prevista. Porcentaje, escala de razón. | Unir intervalos evaluables sin superposición; no cubrir interrupciones largas. Tolerancia máxima entre observaciones y meta de cobertura pendientes de justificación. |
| Correspondencia temporal | Relación entre el instante del fenómeno registrado y el de su recepción. Dimensión de sincronización. | Diferencia entre tiempo de recepción y captura, cuando los relojes sean comparables. Segundos, escala de intervalo. | Registrar origen del reloj, sincronización y reinicios. Sin sincronización acreditada, describir recepción y declarar no estimable el retraso absoluto entre equipos. |
| Concordancia instrumental | Relación entre indicaciones y valores de referencia bajo condiciones definidas; fundamento metrológico: JCGM (2012). | Diferencia dᵢ = xᵢ − rᵢ en pares simultáneos. °C, puntos porcentuales de humedad relativa o escala relativa del sustrato, según magnitud; diferencias en escala de intervalo. | Referencia identificada, proximidad, tolerancia de emparejamiento y condiciones registradas. Sin referencia disponible: no estimable. No denominar humedad volumétrica al índice relativo sin calibración. |


El calendario esperado se fijará antes de observar los fallos. Se identificarán el inicio y final de cada ventana y el intervalo de adquisición o publicación que corresponda al punto evaluado. El control local y la publicación de telemetría tienen funciones distintas; sus frecuencias configuradas no se utilizarán como si fueran frecuencias medidas. Cada ventana se representará mediante límites temporales inequívocos, incluyendo el extremo inicial y excluyendo el final para impedir doble conteo entre ventanas consecutivas. Los cambios de configuración abrirán segmentos diferenciados.

La completitud contará oportunidades de registro; la cobertura representará tiempo respaldado por observaciones aceptables. Las interrupciones no reducirán retroactivamente la duración prevista. Se informarán por separado duración prevista, duración evaluable y longitud de los vacíos. Antes del ensayo se resolverá [DATO PENDIENTE DE VERIFICACIÓN: calendario de adquisición y publicación, tolerancia de correspondencia y separación temporal admisible — configuración del ensayo y protocolo aprobado]. La humedad del sustrato conservará su escala relativa mientras no se documente una conversión validada para el material utilizado.

### 3.5.2 Desempeño de la regulación térmica

El OE2 se abordará mediante periodos comparables del mismo módulo o unidades cuya equivalencia pueda justificarse. La condición de manejo será el factor de comparación; la temperatura y su error serán respuestas observadas. Consigna, estado inicial, características del recinto y condiciones externas relevantes se documentarán como controles o covariables de contexto. Su simple registro no equivale a un control experimental completo. La Tabla 15 delimita los parámetros y los requisitos que condicionan su interpretación.

**Tabla 15**
*Operacionalización del contraste de regulación térmica: OE2*

| Parámetro | Definición conceptual y tipo | Definición operacional, indicador y escala | Procedimiento, criterio y estado |
|---|---|---|---|
| Condición de manejo | Factor de comparación: manejo de referencia frente a condición integrada. Variable explicativa prevista, nominal. | Identificador de condición, periodo, secuencia y configuración. | Comparador, asignación, estabilización y arrastre pendientes. Ninguna condición se denominará control experimental sin diseño documentado. |
| Seguimiento térmico | Desviación entre temperatura y consigna; fundamento de realimentación y evaluación: Skogestad (2003). Variable de respuesta. | eᵢ = Tᵢ − rᵢ; IAEᵥ ≈ Σ[(abs(eᵢ)+abs(eᵢ₊₁))/2]Δtᵢ; Eₜ = IAEᵥ/Dᵥ. Unidades: °C, °C·s y °C, respectivamente; error firmado en escala de intervalo y magnitudes absolutas en escala de razón. | Integrar solo intervalos válidos dentro de ventanas comparables. Consigna y adopción de Eₜ pendientes del protocolo; no trasladar valores de simulación al cultivo. |
| Permanencia térmica | Tiempo dentro o fuera de un intervalo fundamentado para el contexto del estudio. Respuesta temporal. | Duración fuera del intervalo y proporción respecto del tiempo evaluable. Segundos y porcentaje, escala de razón. | Límites agronómicos y regla de reconstrucción entre lecturas pendientes. Umbrales de alarma configurados no sustituyen ese fundamento. |
| Respuesta dinámica | Evolución ante una perturbación comparable, con retardo y respuesta transitoria; Skogestad (2003). | Trayectoria del error y duración de recuperación bajo criterio predefinido. °C y segundos; error firmado de intervalo y duración de razón; definición operacional condicionada. | Perturbación, intensidad, instante y banda de recuperación pendientes. Interrupción o ausencia de retorno: registrar censura, sin asignar tiempo cero. |


La normalización Eₜ = IAEᵥ/Dᵥ conserva la definición operacional propuesta en el Capítulo II y requiere adopción en el protocolo. El subíndice v identifica el tiempo válido y la integral calculada exclusivamente sobre él. La aproximación trapezoidal utilizará los valores absolutos del error en instantes consecutivos y la separación temporal realmente observada. La duración Dᵥ será la suma de esos mismos intervalos válidos, expresada en segundos. Se mantendrá así correspondencia entre numerador y denominador. El procedimiento interpola linealmente el error absoluto entre observaciones próximas; su precisión depende de la resolución temporal. No se integrará sobre vacíos que excedan el límite admisible, ni se supondrá que el actuador o la temperatura mantuvieron durante ellos el último valor recibido.

Un menor Eₜ describirá menor desviación media absoluta dentro de las condiciones y duraciones evaluadas. Esa diferencia no demostrará, por sí sola, superioridad general del sistema ni beneficio productivo. Si las coberturas o condiciones iniciales difieren sustancialmente, se presentarán ambas trayectorias con sus limitaciones y se evitará resumirlas como un contraste equivalente. El tiempo fuera del intervalo y la recuperación solo se estimarán cuando se resuelva [DATO PENDIENTE DE VERIFICACIÓN: consigna común, intervalo térmico fundamentado, comparador, ventanas, estabilización y perturbaciones admisibles — protocolo y revisión agronómica].

### 3.5.3 Identificación visual y oportunidad de alertas

El OE3 exige distinguir identificación correcta, funcionamiento del circuito de alertas y oportunidad respecto de un signo observable. La taxonomía declarada contempla hojas sanas, signos de tizones e insectos asociados al cultivo, pero necesita confirmación para el escenario y el material realmente disponibles. Su presencia en una configuración no acredita casos etiquetados. Antes de evaluar se precisarán las clases, su definición observable y si la tarea consiste en clasificación de imágenes, detección de objetos o ambas. La Tabla 16 conserva esa distinción.

**Tabla 16**
*Operacionalización de la identificación visual y oportunidad: OE3*

| Parámetro | Definición conceptual y tipo | Definición operacional, indicador y escala | Procedimiento, criterio y estado |
|---|---|---|---|
| Identificación visual | Concordancia entre predicción y referencia anotada, conforme al Capítulo II y Padilla et al. (2021). Respuesta de clasificación o detección. | Precisión = VP/(VP+FP); sensibilidad = VP/(VP+FN). Proporciones por clase, escala de razón. AP y mAP solo con protocolo de detección definido. | Anotación independiente; unidad y emparejamiento predefinidos. Clases, umbral de confianza e intersección sobre unión pendientes. Datos locales y pesos entrenados no acreditados. |
| Latencia técnica | Tiempo transcurrido entre captura y emisión verificable de alerta, definido operacionalmente en el Capítulo II. Respuesta temporal. | L = tₐ − t꜀. Segundos, escala de razón cuando los relojes lo permiten. | Vincular captura, inferencia y alerta por identificador. Distinguir procesamiento, transporte y visualización. Sin trazabilidad temporal: no estimable. |
| Oportunidad local | Relación de una alerta correcta con la aparición observable del signo, según el Capítulo II. Respuesta temporal por caso. | Registrar O−: última observación negativa; O+: primera positiva; A: alerta vinculada. Diferencias A−O+ y A−O− acotan el desfase temporal, en escala de intervalo. | Seguimiento independiente del mismo caso y calendario de observación. Sin casos elegibles o referencia suficiente: oportunidad local no estimable. Criterio de utilidad temprana pendiente. |
| Contexto y procedencia | Condiciones que delimitan la interpretación, sin tratamiento causal acreditado. Variables de control y estratificación. | Origen local, externo o sintético; planta, sesión, caso y partición. Escalas nominales. | Separar evaluación local del piloto externo; agrupar imágenes relacionadas antes de particionar y aumentar. Una caja no mide superficie lesionada ni severidad agronómica. |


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

En visión, la partición se efectuará por planta, caso o grupo de captura antes de aplicar aumentos. Todas las variantes de una misma imagen permanecerán en el conjunto de entrenamiento al que pertenezca su original. Las capturas cercanas de la misma planta no se distribuirán libremente entre entrenamiento y prueba. La proporción previamente descrita en documentación técnica se tratará como propuesta hasta disponer del inventario real y su agrupación. El conjunto de prueba permanecerá reservado; la elección de umbrales y ajustes utilizará entrenamiento y validación.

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

## 3.7 Análisis estadístico (Diseño experimental)

Este apartado se adapta a un análisis descriptivo del módulo y sus periodos elegibles. Su inclusión permite declarar las condiciones necesarias para un contraste defendible y la forma de resumir las observaciones. No se dispone de una hipótesis académicamente aprobada ni de replicación local documentada que sustente inferencia. Por tanto, no se fijan hipótesis estadísticas, significación, potencia ni pruebas de comparación como si ya existiera un experimento ejecutado.

La condición de manejo constituirá el factor previsto del contraste térmico, con referencia e integración como niveles cuya realización deberá documentarse. El módulo durante un periodo bajo una condición será la unidad sobre la que recae la intervención; las lecturas serán observaciones repetidas. Si ambas condiciones se aplican sucesivamente en el mismo recinto, el cambio de periodo puede coincidir con cambios meteorológicos o del cultivo. Un número elevado de lecturas no transforma esa secuencia en múltiples réplicas independientes. Del mismo modo, las plantas de un mismo recinto comparten exposición térmica.

La adaptación es necesaria porque el problema central no se resuelve seleccionando otra prueba estadística. Una prueba sobre filas dependientes conservaría una unidad de replicación incorrecta. Primero deberán establecerse comparabilidad, asignación, repetición y estructura temporal. Los métodos de autocorrelación permiten examinar dependencia entre observaciones a distintos retardos; la ausencia de autocorrelación detectable tampoco demuestra por sí sola aleatoriedad completa (National Institute of Standards and Technology [NIST], s. f.). Esa revisión servirá para describir la serie, sin convertirla en autorización automática para inferir efectos.

Se presentarán duración prevista y evaluable, conteos, proporciones, mediana, cuartiles y extremos observados según la escala de cada indicador. La media y dispersión se interpretarán junto con la trayectoria temporal, especialmente cuando existan cambios de régimen. Los resúmenes se calcularán primero por periodo o caso y conservarán su identidad. Una diferencia entre condiciones se describirá con unidades físicas y contexto; no se acompañará de valores de probabilidad ni intervalos inferenciales construidos a partir de lecturas tratadas como independientes.

La sensibilidad del resumen se examinará mediante decisiones metodológicas justificadas, como la separación entre estabilización y evaluación o el límite admisible entre observaciones. Se conservará el cálculo principal y se explicará qué cambia bajo reglas alternativas plausibles. Estas comparaciones no se escogerán después para favorecer al sistema. Los fallos, periodos incompletos y casos sin referencia formarán parte del balance del estudio, aunque no permitan estimar todos los indicadores.

Para visión se mantendrán separados conteos por imagen, objeto y caso. Varias fotografías del mismo signo aportarán seguimiento, pero no equivaldrán a varios episodios independientes. Se reportará el número de plantas, sesiones y casos que sostienen cada evaluación cuando esa información exista. Sin referencia local suficiente, la oportunidad quedará no estimable; el desempeño con imágenes externas se limitará al dominio representado por ellas. Una asociación temporal entre alerta y signo no demostrará diagnóstico etiológico ni prevención del daño.

Una futura ampliación inferencial requerirá un protocolo adicional que justifique unidades independientes, replicación, secuencia o asignación, control del arrastre y análisis de la dependencia. También deberá precisar la hipótesis, el efecto de interés y los supuestos del modelo antes del cálculo de tamaño muestral. Mientras esas condiciones no se documenten, las conclusiones se restringirán a la factibilidad y al comportamiento observado del caso delimitado. Se conservará una cadena verificable entre evidencia y afirmación, conforme al rigor del estudio de caso en ingeniería de software (Runeson & Höst, 2009), sin extender resultados del prototipo a otros invernaderos o ciclos de cultivo.
