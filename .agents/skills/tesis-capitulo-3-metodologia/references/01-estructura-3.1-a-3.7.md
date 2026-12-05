# Guía Normativa Estricta: Estructura del Capítulo III (3.1 a 3.7)

Esta guía define los requisitos obligatorios, límites de contenido y criterios de transición desde el **Perfil de Tesis** para cada subsección del **Capítulo III** según el formato universitario oficial.

---

## 1. Regla de Expansión desde el Perfil de Tesis

El Capítulo III **presenta un contenido similar al del perfil de tesis, solo que de forma más amplia en su estructura y redacción**. Esta ampliación NO consiste en "relleno" verbal, sino en cuatro transformaciones concretas:

| Dimensión | Perfil de Tesis (Propuesta) | Capítulo III de Tesis (Informe Final) |
| :--- | :--- | :--- |
| **Tiempo verbal** | Futuro (*"se aplicará"*, *"se diseñará"*). | Pasado impersonal (*"se aplicó"*, *"se diseñó"*). |
| **Nivel de detalle** | Enunciativo / planificado. | **Reproducible:** cualquier ingeniero o investigador puede replicar entorno, pruebas, instrumentos y análisis paso a paso. |
| **Fundamentación** | Mención breve del enfoque/método. | Justificación epistemológica y metodológica sustentada en autores canónicos (APA 7) y alineada al Cap. II. |
| **Evidencia del proyecto** | Estimada o proyectada. | Anclada a artefactos reales del repositorio (versiones exactas, hardware/software real, pruebas ejecutadas, protocolos, diagramas e imágenes verificadas). |

---

## 2. Especificación Obligatoria Punto por Punto (3.1 a 3.7)

### `3.1 Delimitación temporal y espacial`
- **Propósito:** Acotar con precisión *cuándo* y *dónde* se desarrolló el estudio y se levantaron los datos/pruebas, haciendo viable y defendible el alcance.
- **Debe incluir obligatoriamente:**
  1. **Delimitación temporal:** Periodo exacto (mes/año de inicio y fin) del desarrollo de la investigación y ventana específica de recolección de datos / ejecución de pruebas, diferenciando fases si aplica.
  2. **Delimitación espacial:** Ubicación geográfica exacta (país, departamento/región, ciudad, institución, laboratorio, planta o entorno físico/virtual donde se desplegó y evaluó el sistema).
  3. **Vínculo con Cap. I y Perfil:** Confirmar consistencia exacta con el título, problema y alcances del Cap. I (ampliando detalles operativos del entorno de pruebas).
- **Prohibido:** Frases vagas (*"en la actualidad"*, *"en el presente año"*, *"en una empresa local"*) o contradecir las fechas/lugares del Cap. I.

### `3.2 Materiales`
- **Propósito:** Inventariar de manera estructurada y reproducible todos los recursos físicos, tecnológicos, lógicos, documentales e instrumentales utilizados para construir, operar y evaluar la solución o el estudio.
- **Debe incluir obligatoriamente (según naturaleza del proyecto):**
  1. **Hardware y equipamiento físico:** Equipos de cómputo (CPU, RAM, GPU, SO), microcontroladores, sensores, actuadores, instrumentos de laboratorio/medición (marca, modelo, precisión/rango y estado de calibración si aplica).
  2. **Software, frameworks y librerías:** Lenguajes, compiladores, frameworks, motores de BD, contenedores, herramientas de análisis estadístico/cualitativo y frameworks de pruebas — **siempre con versión exacta extraída del proyecto** (`requirements.txt`, `package.json`, `Dockerfile`, etc.).
  3. **Insumos, datasets y recursos documentales:** Conjuntos de datos, normas técnicas, APIs, entornos simulados o materiales consumibles.
  4. **Presentación recomendada:** Breve narrativa clasificatoria + Tabla(s) en formato APA 7 con columnas: *Categoría | Recurso/Componente | Especificación técnica / Versión | Función en el estudio*.
- **Prohibido:** Listar materiales genéricos de oficina irrelevantes (ej. *"bolígrafos, hojas bond, escritorio"*) salvo que formen parte de un instrumento físico específico, o inventar versiones de software no presentes en el repositorio.

### `3.3 Metodología`
- **Propósito:** Explicar el camino sistemático global seguido para ejecutar la investigación y construir/validar el artefacto o proceso.
- **Debe incluir obligatoriamente:**
  1. **Método científico / lógico de investigación:** (ej. hipotético-deductivo, inductivo, analítico-sintético, sistémico, Design Science Research) justificado con autores.
  2. **Metodología de desarrollo / ingeniería / ejecución operativa** (cuando es tesis de sistemas, software o ingeniería): ej. Scrum, XP, RUP, modelo incremental/evolutivo, o fases alineadas a la norma **ISO/IEC/IEEE 12207:2017** (requisitos, arquitectura, diseño, implementación, integración, verificación, validación) y etapas de **prototipado / MVP / pruebas piloto**.
  3. **Secuencia operativa paso a paso:** Fases numeradas con *Objetivo de fase*, *Actividades ejecutadas*, *Entradas*, *Salidas/Artefactos del repositorio* y *Criterio de verificación*.
  4. **Representación visual:** Referenciar una figura de flujo metodológico (APA 7) que sintetice la secuencia completa.
- **Prohibido:** Confundir "metodología de desarrollo de software" con "diseño de investigación científica" (deben articularse explícitamente sin mezclarse como sinónimos).

### `3.4 Planteamiento del estudio`
Iniciar con un párrafo integrador de 3–5 líneas que conecte la metodología global (3.3) con el diseño riguroso del estudio empírico (3.4.1 a 3.4.5).

#### `3.4.1 Tipo de estudio (Investigación o diseño)`
- **Debe declarar y justificar con autores (APA 7) las 5 coordenadas metodológicas:**
  1. **Enfoque:** Cuantitativo, cualitativo o mixto (y su fundamento paradigmático).
  2. **Tipo / Finalidad:** Básica (pura) o aplicada / tecnológica (orientada a resolver un problema práctico).
  3. **Alcance / Nivel:** Exploratorio, descriptivo, correlacional, explicativo o proyectivo.
  4. **Diseño de investigación:** Experimental (puro, cuasiexperimental, preexperimental), No experimental (transversal o longitudinal), Estudio de caso (único o múltiple; exploratorio/descriptivo/explicativo/mejorativo) o Investigación de Ciencia del Diseño (Design Science Research).
  5. **Temporalidad y fuente de datos:** Transversal vs. longitudinal; de campo, laboratorio/experimental o documental.
- **Prohibido:** Declarar etiquetas sueltas sin justificar *por qué* corresponden a los objetivos del Cap. I, o combinar términos contradictorios (ej. *"diseño experimental sin manipulación de variables"*).

#### `3.4.2 Criterios de inclusión`
- **Propósito:** Especificar las características obligatorias y observables que debe cumplir cada unidad de análisis (persona, sistema, módulo, registro, ensayo o muestra) para ingresar al estudio.
- **Requisitos estrictos:**
  - Directamente vinculados a la pregunta de investigación y delimitación (3.1).
  - Redactados como criterios concretos, objetivos y verificables (ej. umbrales temporales, condiciones técnicas de operación, perfil de rol, integridad mínima de registros).

#### `3.4.3 Criterios de exclusión`
- **Propósito:** Especificar las condiciones cuya presencia obliga a **descartar** una unidad aun cuando cumpla los criterios de inclusión, con el fin de evitar sesgos, ruido o invalidez de datos.
- **Requisitos estrictos:**
  - **NO redactar como meras negaciones tautológicas de 3.4.2** (ej. si inclusión es *"mayor de 18 años"*, exclusión NO es *"menor de 18 años"*; exclusión sería *"registros con datos incompletos > 10% o fallos de calibración durante la captura"*).
  - Cuando corresponda a ensayos técnicos o longitudinales, añadir un breve sub-bloque de **Criterios de eliminación** (unidades que ingresaron pero debieron descartarse durante la ejecución por fallos de energía, corrupción de logs, abandono, etc.).

#### `3.4.4 Población y muestra`
- **Debe incluir obligatoriamente:**
  1. **Unidad de análisis / unidad de estudio:** Elemento mínimo medido (persona, transacción, ciclo, lote, módulo de software, arquitectura, etc.) con unidades exactas.
  2. **Población ($N$):** Conjunto total delimitado en tiempo y espacio. En estudios de caso de ingeniería de software, formular como **dominio de fenómenos/artefactos** por características observables (nunca circularmente).
  3. **Tipo de muestreo:** Probabilístico (aleatorio simple, sistemático, estratificado, conglomerados), No probabilístico (intencional/teórico, por cuotas, conveniencia declarada y justificada) o Censo ($n = N$).
  4. **Determinación del tamaño muestral ($n$):**
     - Si es cuantitativo con muestra: fórmula en LaTeX (Cochran finita/infinita, Yamane, Cohen/G*Power) con cada parámetro justificado ($Z$, $p$, $q$, $e$, $N$, potencia $1-\beta$, tamaño del efecto).
     - Si es estudio de caso en ingeniería: los **5 pasos operativos y 5 criterios de selección** (representatividad estructural, complejidad acotada, documentación verificable, relevancia y condiciones declaradas).
  5. **Alcance y límites de generalización:** Declarar explícitamente si la inferencia es **estadística** o **analítica**, y bajo qué condiciones aplican los hallazgos.

#### `3.4.5 Técnicas de recolección de datos`
- **Debe incluir obligatoriamente:**
  1. **Diferenciación explícita Técnica (el "cómo") vs. Instrumento (el "con qué"):** Presentar en narrativa + tabla comparativa vinculada a las variables/pruebas del proyecto.
  2. **Descripción técnica de cada instrumento:** Estructura, escalas (Likert, razón, métricas de telemetría/logs, scripts de pruebas automatizadas), formato y ubicación en anexos o repositorio.
  3. **Validez y confiabilidad / Rigor metodológico:**
     - Instrumentos psicométricos/encuestas: Juicio de expertos ($CVR$ de Lawshe / Ayre & Scally, $V$ de Aiken, Delphi) + prueba piloto y consistencia interna ($\alpha$ de Cronbach, $\omega$ de McDonald).
     - Instrumentos tecnológicos/hardware/software: Calibración, reproducibilidad de scripts de prueba, control de entorno, trazabilidad de logs y cobertura de casos de prueba.
     - Instrumentos cualitativos: Credibilidad, transferibilidad, dependencia, confirmabilidad (Lincoln & Guba) y triangulación (Denzin).
  4. **Protocolo de aplicación y ética:** Secuencia operativa de recolección, permisos, consentimiento informado o anonimización (si hay participantes humanos) y trazabilidad de archivos.

### `3.5 Parámetros de evaluación (según objetivos)`
- **Propósito:** Traducir cada **Objetivo Específico del Capítulo I** y los fundamentos del **Capítulo II** en parámetros observables, medibles y auditables que permitirán demostrar el cumplimiento de la tesis en el Capítulo IV.
- **Debe incluir obligatoriamente:**
  1. **Alineación 1 a 1 con los Objetivos Específicos del Cap. I:** Ningún objetivo específico puede quedar sin parámetro de evaluación ni viceversa.
  2. **Matriz de Operacionalización de Variables y Parámetros de Evaluación (Tabla APA 7):**
     - Objetivo Específico | Variable / Constructo (y tipo: VI, VD, Interviniente/Control) | Definición conceptual (citando Cap. II) | Definición operacional | Dimensiones | Indicadores / Parámetros de evaluación | Fórmula o Unidad de medida | Nivel de medición | Umbral / Criterio de aceptación | Técnica, Instrumento y Prueba del proyecto.
  3. **Definición de métricas técnicas** (si es ingeniería): fórmulas matemáticas exactas en LaTeX (ej. latencia, throughput, RMSE, MAE, precisión, recall, F1-score, error en estado estacionario, tiempo de asentamiento, tasa de falsos positivos, eficiencia energética, relación B/C, etc., únicamente las que correspondan al proyecto real).
  4. **Matriz de Consistencia:** Incluir tabla sintética o referencia explícita a su ubicación en Anexos verificando coherencia Problema–Objetivo–Hipótesis–Variables–Metodología.

### `*3.6 Procesamiento y análisis de datos` *(Sección con asterisco — Condicional)*
- **Regla de inclusión:** Incluir en toda investigación que recolecte y transforme datos empíricos, técnicos, de pruebas o discursivos (prácticamente obligatoria en tesis de ingeniería y ciencias aplicadas).
- **Debe incluir obligatoriamente:**
  1. **Flujo de procesamiento paso a paso:** (a) Recopilación e ingesta de registros crudos, (b) Depuración y limpieza (valores nulos, duplicados, outliers, sincronización de timestamps), (c) Codificación y construcción de la matriz de datos / variables compuestas, (d) Transformación y verificación de calidad.
  2. **Herramientas computacionales con rol explícito:** Especificar software y bibliotecas exactas del proyecto (ej. Python `pandas`/`numpy`/`scipy`, R, SPSS, Excel, ATLAS.ti, NVivo) detallando **qué operación** ejecuta cada herramienta (nunca solo nombrarla).
  3. **Plan de análisis descriptivo y/o cualitativo:**
     - Cuantitativo descriptivo: distribución de frecuencias, medidas de tendencia central (media, mediana, moda), dispersión (desviación estándar, varianza, rango intercuartílico) y visualizaciones planificadas (histogramas, boxplots, series temporales, curvas de desempeño).
     - Cualitativo (si aplica): protocolo de 6 fases de **Análisis Temático de Braun & Clarke (2006)**.

### `*3.7 Análisis estadístico (Diseño experimental)` *(Incluir en función de la investigación)*
- **Regla estricta de decisión:**
  - **INCLUIR OBLIGATORIAMENTE cuando:**
    - La tesis formula hipótesis estadísticas contrastables ($H_0$ vs. $H_1$).
    - Está previsto un contraste inferencial entre grupos, configuraciones o momentos (Grupo Control vs. Experimental, Pre-test vs. Post-test, Sistema Propuesto vs. Baseline/Método Tradicional).
    - Se manipulan factores/niveles para evaluar efecto sobre variables de respuesta (diseño experimental, cuasiexperimental, DCA, DBCA, diseño factorial o benchmarking estadístico riguroso).
  - **OMITIR (con justificación documentada) o ADAPTAR cuando:**
    - La tesis es puramente cualitativa, exploratoria-documental o un estudio de caso descriptivo sin contraste inferencial. **Nunca inventar pruebas estadísticas falsas para "llenar" el 3.7.** En caso de duda, consultar al tesista mostrando la evidencia de pruebas del repositorio.
- **Si se incluye, describir el diseño. Añadir los elementos inferenciales solo cuando el diseño los sustente:**
  1. **Arquitectura del diseño experimental:** Factores, niveles, tratamientos, unidad experimental, número de réplicas, estrategia de aleatorización y control de variables perturbadoras / amenazas a la validez (constructo, interna, externa, conclusión).
  2. **Hipótesis estadísticas formales:** Formulación matemática de $H_0$ y $H_1$ alineada a las hipótesis del Cap. I.
  3. **Nivel de significancia y potencia:** Justificar el nivel preespecificado y la potencia cuando el diseño requiera inferencia.
  4. **Verificación de supuestos:** Examinar la dependencia y, cuando el modelo lo requiera, la distribución y dispersión de los residuos o diferencias.
  5. **Pruebas inferenciales seleccionadas:** Ruta paramétrica vs. no paramétrica justificada por tipo de variable, número de grupos, emparejamiento y normalidad, además de tamaño del efecto y pruebas *post-hoc* (ej. Tukey HSD, Dunn-Bonferroni) cuando existan 3 o más grupos.
