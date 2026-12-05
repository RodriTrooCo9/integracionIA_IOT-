# Instrumentos, Validez, Confiabilidad, Procesamiento y Análisis Estadístico (3.4.5, 3.5, 3.6 y 3.7)

Guía técnica de referencia para redactar con rigor psicométrico, ingenieril y estadístico los apartados **3.4.5**, **3.5**, **3.6** y **3.7**.

---

## 1. Técnicas vs. Instrumentos de Recolección de Datos (3.4.5)

La validez metodológica exige distinguir la **técnica** (estrategia/procedimiento para obtener los datos) del **instrumento** (herramienta física o digital estructurada que registra el dato) (Arias, 2012; Hernández-Sampieri et al., 2014).

| Dominio / Enfoque | Técnica de Recolección | Instrumento de Registro | Uso Típico en Tesis |
| :--- | :--- | :--- | :--- |
| **Tecnológico / Experimental** | Pruebas automatizadas y benchmarking | Scripts de prueba (Pytest, JUnit, JMeter, Locust), suites de casos de prueba, profilers | Latencia, throughput, uso CPU/RAM, tasa de errores, cobertura, precisión de modelos. |
| **Tecnológico / IoT / Hardware** | Monitoreo y telemetría instrumental | Sensores calibrados, datalogger, osciloscopio, logs estructurados (CSV/JSON/BD) | Medición continua de variables físicas (temperatura, humedad, tiempo de respuesta, error PID). |
| **Cuantitativo Social / UX** | Encuesta sistemática | Cuestionario estructurado, escala Likert, escala SUS (System Usability Scale) | Percepción de usuarios, usabilidad, satisfacción, adopción tecnológica. |
| **Cuantitativo Observacional** | Observación estructurada | Lista de cotejo (checklist), guía de observación, matriz de tiempos y movimientos | Verificación de requisitos funcionales, cumplimiento normativo, auditorías. |
| **Cualitativo** | Entrevista semiestructurada / a profundidad | Guion de entrevista, grabadora de audio, matriz de transcripción | Comprensión de procesos operativos, barreras de adopción, criterio de expertos. |
| **Cualitativo** | Grupo focal / Observación participante | Protocolo de moderación, diario de campo, registro audiovisual | Dinámicas colectivas de usuarios o equipos de desarrollo. |
| **Documental** | Análisis documental / revisión de registros | Fichas bibliográficas, matriz de análisis documental, repositorios/logs históricos | Revisión de normas, manuales, incidentes históricos o línea base previa. |

---

## 2. Evaluación de Validez, Confiabilidad y Rigor Metodológico

### 2.1 Validez de Contenido Cuantitativa (Juicio de Expertos)
Panel recomendado: **5 a 10 expertos** calificados en el dominio y/o metodología.

1. **Razón de Validez de Contenido de Lawshe ($CVR$) actualizada por Ayre y Scally (2014):**
   Los jueces califican cada ítem como *esencial*, *útil pero no esencial* o *no necesario*.
   $$CVR = \frac{N_e - \frac{N}{2}}{\frac{N}{2}}$$
   Donde $N_e$ es el número de expertos que califican el ítem como *esencial* y $N$ el total de expertos.
   **Valores críticos mínimos de $CVR$ ($\alpha = 0.05$, una cola):**
   - $N = 5 \Rightarrow CVR \ge 0.99$
   - $N = 8 \Rightarrow CVR \ge 0.75$
   - $N = 10 \Rightarrow CVR \ge 0.62$
   - $N = 15 \Rightarrow CVR \ge 0.49$
   - $N = 20 \Rightarrow CVR \ge 0.42$
   - $N = 40 \Rightarrow CVR \ge 0.29$
   *(Reportar el CVI de Lawshe como el promedio de los $CVR$ de los ítems retenidos).*

2. **Coeficiente $V$ de Aiken (1985):**
   Más sensible a escalas politómicas de acuerdo (rango $0$ a $1$):
   $$V = \frac{S}{n(c - 1)}$$
   Donde $S = \sum (r_i - l_o)$ es la suma de puntuaciones menos el valor mínimo de la escala, $n$ es el número de jueces y $c$ el número de categorías de la escala. Reportar $V$ con su **intervalo de confianza al 95%** (convenciones habituales de aceptación: $V \ge 0.70$ o $V \ge 0.80$).

3. **Método Delphi:** Usar rondas anónimas iterativas con retroalimentación controlada cuando el constructo sea novedoso o requiera convergencia de consenso experto.

### 2.2 Confiabilidad Cuantitativa (Consistencia Interna y Estabilidad)
- **Alfa de Cronbach ($\alpha$):** Para escalas politómicas (ej. Likert) tras prueba piloto. Umbral riguroso recomendado: $\alpha \ge 0.80$ (mínimo aceptable exploratorio $\ge 0.70$; reportar intervalo de confianza cuando sea posible).
- **Omega de McDonald ($\omega$):** Alternativa robusta cuando no se cumple tau-equivalencia ($\omega \ge 0.80$).
- **Kappa de Cohen ($\kappa$):** Concordancia interevaluador o intraevaluador en clasificaciones categóricas.
- **Instrumentos técnicos / software / hardware:** Documentar precisión nominal del sensor/equipo, procedimiento de calibración, semilla aleatoria fija (`random_seed`) en modelos de IA/simulaciones, entorno aislado/reproducible (Docker/versiones fijadas) y repetibilidad de ensayos.

### 2.3 Rigor Cualitativo y Triangulación
- **Criterios de Lincoln y Guba (1985):**
  1. *Credibilidad* (veracidad de las interpretaciones frente a los informantes),
  2. *Transferibilidad* (descripción densa del contexto para aplicabilidad),
  3. *Dependencia / Auditabilidad* (trazabilidad transparente de decisiones),
  4. *Confirmabilidad* (neutralidad basada en evidencia empírica).
- **Triangulación de Denzin (1978):** (1) de datos (tiempos/espacios/actores), (2) de investigadores, (3) teórica, y (4) metodológica (intramétodo o intermétodo cuanti+cuali).

---

## 3. Operacionalización de Variables y Parámetros de Evaluación (3.5)

La operacionalización traduce cada variable teórica (Cap. II) en indicadores empíricos medibles alineados a los objetivos específicos (Cap. I):
- **Variable y tipo:** Independiente (causa/tratamiento), Dependiente (efecto/respuesta), Interviniente o de Control.
- **Definición conceptual:** Extraída y citada del Capítulo II.
- **Definición operacional:** Procedimiento concreto de medición o cálculo en el proyecto.
- **Dimensiones:** Facetas teóricas o módulos funcionales.
- **Indicadores / Parámetros de evaluación:** Métricas cuantificables (razones, proporciones, tasas, tiempos, índices de error, puntajes) con unidad de medida y umbral de éxito.
- **Escala / Nivel de medición:** Nominal, Ordinal, Intervalo o Razón (determina qué pruebas estadísticas son válidas en 3.6 y 3.7).
- *(En estudios cualitativos: emplear Matriz de Categorización con Categorías apriorísticas, Subcategorías emergentes y Unidades de registro).*

---

## 4. Procesamiento y Análisis de Datos (`*3.6`)

### 4.1 Secuencia Cuantitativa / Técnica (Hernández-Sampieri et al., 2014)
1. **Selección y configuración de entorno analítico** (ej. Python `pandas`/`scipy`/`statsmodels`, R, SPSS, Excel — documentar versión y scripts del repositorio).
2. **Ingesta y depuración:** Revisión de integridad, tratamiento justificado de valores faltantes, duplicados, sincronización temporal y detección de atípicos (*outliers*).
3. **Codificación y matriz de datos:** Columnas = variables/ítems/métricas; filas = casos/ensayos/timestamps; construcción de variables compuestas si aplica.
4. **Análisis descriptivo por variable:** Frecuencias absolutas/relativas, media, mediana, moda, desviación estándar, varianza, mínimo, máximo, percentiles/IQR.
5. **Visualización exploratoria:** Histogramas, diagramas de caja (*boxplots*), gráficos de dispersión, series de tiempo o matrices de confusión según naturaleza del dato.

### 4.2 Secuencia Cualitativa — Análisis Temático de Braun y Clarke (2006) (6 Fases)
1. **Familiarización con los datos:** Transcripción literal, lecturas repetidas y notas reflexivas iniciales.
2. **Generación de códigos iniciales:** Etiquetado sistemático de segmentos significativos cubriendo todo el corpus.
3. **Búsqueda de temas:** Agrupación de códigos afines en temas y subtemas candidatos.
4. **Revisión de temas:** Contraste frente a extractos codificados y corpus global para asegurar consistencia interna y distinción mutua.
5. **Definición y denominación de temas:** Delimitación conceptual precisa y nomenclatura clara.
6. **Redacción del informe analítico:** Integración de *verbatims* representativos con el marco teórico (Cap. II).

---

## 5. Análisis Estadístico y Diseño Experimental (`*3.7`)

### 5.1 Componentes del Diseño Experimental (Montgomery, 2020; Wohlin et al., 2024)
- **Factores y niveles:** Variables manipuladas y configuraciones evaluadas.
- **Tratamientos y grupo control:** Comparación entre intervención/sistema propuesto vs. línea base (*baseline*) o condición estándar.
- **Principios experimentales:** Aleatorización (control de sesgo), Replicación (estimación de error experimental y confiabilidad) y Bloqueo (control de factores de ruido).
- **Amenazas a la validez (Yin, 2018; Wohlin et al., 2024):** Declarar y mitigar amenazas a validez de *constructo*, *interna*, *externa* y de *conclusión*.

### 5.2 Árbol de Decisión de Pruebas Estadísticas Inferenciales

**Diagnóstico previo según el diseño**

1. Verificar unidad experimental, asignación, emparejamiento, dependencia temporal, pérdidas y replicación efectiva. Con mediciones repetidas, justificar el modelo o la agregación adecuada al objetivo. Un recuento de registros no demuestra independencia.
2. Cuando corresponda, evaluar distribución de residuos o diferencias con gráficos de probabilidad, revisar varianza y autocorrelación. Un valor p superior al umbral indica falta de evidencia contra el supuesto evaluado. Elegir diagnósticos por modelo y diseño.

| Objetivo Analítico | Escala de Variable | Prueba Paramétrica (Normal + Homocedástica) | Alternativas según variable y supuestos |
| :--- | :--- | :--- | :--- |
| **Comparar 2 grupos independientes** | Intervalo / Razón | $t$ de Student para muestras independientes (o Welch si varianzas desiguales) | $U$ de Mann–Whitney |
| **Comparar 2 mediciones pareadas (Pre vs. Post)** | Intervalo / Razón | $t$ de Student para muestras relacionadas | Rangos con signo de Wilcoxon |
| **Comparar $\ge 3$ grupos independientes** | Intervalo / Razón | ANOVA de un factor ($F$) + *post-hoc* Tukey HSD | Kruskal–Wallis ($H$) + *post-hoc* Dunn (corrección Bonferroni) |
| **Comparar $\ge 3$ mediciones repetidas** | Intervalo / Razón | ANOVA de medidas repetidas | Prueba de Friedman |
| **Evaluar correlación entre 2 variables** | Continua / Ordinal | Correlación $r$ de Pearson (relación lineal) | Correlación $\rho$ de Spearman (relación monotónica/ordinal) |
| **Asociación entre variables categóricas** | Nominal | — | Chi-cuadrado de Pearson ($\chi^2$) o Prueba exacta de Fisher |
| **Modelado predictivo / efecto multivariado** | Continua / Mixta | Regresión lineal múltiple / ANOVA factorial | Regresión logística / Modelos generalizados / Permutaciones |

**Regla de reporte metodológico en 3.7:**
Cuando se justifique la inferencia, especificar el nivel de significancia preestablecido, regla de decisión (rechazar $H_0$ si $p < \alpha$), estadístico de prueba ($t$, $F$, $U$, $W$, $H$, $\chi^2$, $r$, $\rho$) y medida de magnitud del efecto cuando corresponda ($d$ de Cohen, $\eta^2$, $r^2$).

Para orientar el diagnóstico, consultar el [Engineering Statistics Handbook del NIST](https://www.itl.nist.gov/div898/handbook/).
