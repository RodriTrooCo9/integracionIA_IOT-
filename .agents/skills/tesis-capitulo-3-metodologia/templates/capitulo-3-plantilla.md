# CAPÍTULO III. DISEÑO METODOLÓGICO

> **Instrucción para el agente:** Reemplazar todos los bloques entre `<...>` únicamente con información verificada en el Perfil de Tesis, Capítulo I, Capítulo II y los artefactos reales del repositorio (código, pruebas e imágenes). Marcar cualquier dato ausente con `[DATO PENDIENTE DE VERIFICACIÓN: ...]`. Eliminar esta nota antes de entregar la versión final.

En el presente capítulo se detalla de manera sistemática y reproducible la estrategia metodológica, los recursos tecnológicos y materiales, el diseño del estudio, los criterios de selección, los instrumentos de recolección de evidencia, los parámetros de evaluación vinculados a los objetivos específicos y el protocolo de procesamiento y análisis de datos. La redacción distingue las actividades verificadas de las previstas. Su estructura amplía y formaliza la propuesta establecida en el perfil de tesis, en correspondencia directa con el planteamiento del problema (Capítulo I) y los fundamentos teóricos y normativos expuestos en el marco referencial (Capítulo II).

---

## 3.1 Delimitación temporal y espacial

### Delimitación temporal
<Especificar periodo exacto de ejecución de la investigación (mes/año de inicio y fin), desglosando el periodo de diseño/desarrollo y la ventana exacta de ejecución de pruebas y recolección de datos.>

### Delimitación espacial
<Especificar ubicación geográfica exacta (país, ciudad, institución, laboratorio, planta o entorno físico/virtual) y condiciones operativas del contexto del estudio, según su estado documentado.>

---

## 3.2 Materiales

<Párrafo introductorio explicando la clasificación de los recursos físicos, lógicos, instrumentales y de datos verificados en el proyecto.>

**Tabla 3.1**
*Especificación de materiales, equipamiento, software e instrumentos empleados en la investigación*

| Categoría | Recurso / Componente | Especificación Técnica / Versión | Propósito en la Investigación |
| :--- | :--- | :--- | :--- |
| Hardware / Equipos | `<extraer del proyecto>` | `<modelo, CPU/RAM/precisión>` | `<rol operativo>` |
| Software / Desarrollo | `<extraer de manifiestos>` | `<versión exacta>` | `<rol operativo>` |
| Pruebas / Medición | `<extraer de tests/logs>` | `<versión/calibración>` | `<rol en validación>` |
| Datasets / Insumos | `<extraer del proyecto>` | `<formato, volumen>` | `<rol en ensayos>` |

*Nota.* Elaboración propia con base en las especificaciones técnicas verificadas en el repositorio del proyecto.

---

## 3.3 Metodología

### Enfoque metodológico de investigación
<Fundamentar el método científico adoptado (ej. hipotético-deductivo, sistémico, Design Science Research) citando fuentes primarias cotejadas y vinculándolo con los objetivos del Cap. I.>

### Metodología de desarrollo y ejecución técnica
<Describir la metodología técnica empleada (ej. ciclo iterativo/ágil, ISO/IEC/IEEE 12207:2017, prototipado funcional y prueba piloto), detallando de forma reproducible cada fase: propósito, entradas, actividades previstas o acreditadas, salidas y evidencias correspondientes y criterio de cierre.>

1. **Fase 1 — `<Nombre de fase>`:** `<actividades, artefactos del proyecto y verificación>`.
2. **Fase 2 — `<Nombre de fase>`:** `<actividades, artefactos del proyecto y verificación>`.
3. **Fase 3 — `<Nombre de fase>`:** `<actividades, artefactos del proyecto y verificación>`.
4. **Fase 4 — `<Nombre de fase>`:** `<actividades, artefactos del proyecto y verificación>`.

**Figura 3.1**
*Diagrama del flujo metodológico y fases de ejecución del proyecto*

`![Flujo metodológico](<ruta_verificada_en_repositorio_o_marcador_pendiente>)`

*Nota.* Elaboración propia a partir del protocolo y las evidencias disponibles. Identificar el estado de cada fase.

---

## 3.4 Planteamiento del estudio

<Párrafo articulador conectando la metodología operativa (3.3) con el diseño formal del estudio empírico.>

### 3.4.1 Tipo de estudio (Investigación o diseño)
<Declarar y justificar con soporte bibliográfico (APA 7):>
- **Enfoque:** `<Cuantitativo / Cualitativo / Mixto>` — `<justificación>`.
- **Tipo según finalidad:** `<Aplicada / Tecnológica / Básica>` — `<justificación>`.
- **Alcance / Nivel:** `<Exploratorio / Descriptivo / Correlacional / Explicativo / Proyectivo>` — `<justificación>`.
- **Diseño:** `<Experimental puro / Cuasiexperimental / No experimental transversal o longitudinal / Estudio de caso [propósito] / DSR>` — `<justificación>`.

### 3.4.2 Criterios de inclusión
<Listado de criterios observables y verificables que debieron cumplir todas las unidades de análisis, muestras, registros o escenarios de prueba para formar parte del estudio.>
- `<Criterio de inclusión 1>`
- `<Criterio de inclusión 2>`
- `<Criterio de inclusión 3>`

### 3.4.3 Criterios de exclusión
<Listado de condiciones que impidieron la incorporación de unidades aun cumpliendo inclusión (evitar negaciones literales de 3.4.2). Incluir criterios de eliminación si aplicaron durante la ejecución.>
- `<Criterio de exclusión 1>`
- `<Criterio de exclusión 2>`
- **Criterios de eliminación (si aplica):** `<condiciones de descarte durante ejecución de pruebas>`.

### 3.4.4 Población y muestra
- **Unidad de análisis:** `<definición precisa y unidades de medida>`.
- **Población ($N$) / Dominio de estudio:** `<definición delimitada espacial y temporalmente; si es estudio de caso en ingeniería, definir el dominio de artefactos por características observables>`.
- **Tipo de muestreo y justificación:** `<probabilístico / no probabilístico / censal / muestreo teórico-intencional de caso>`.
- **Determinación del tamaño muestral ($n$) o selección del caso:**
  <Incluir ecuación en LaTeX con parámetros justificados O los 5 criterios de selección de caso (representatividad estructural, complejidad acotada, documentación verificable, relevancia, condiciones declaradas).>
- **Alcance y límites de generalización:** `<generalización estadística vs. analítica y restricciones de validez externa>`.

### 3.4.5 Técnicas de recolección de datos
<Explicar la correspondencia entre técnicas (cómo se recolectó) e instrumentos (con qué herramienta/script/formulario se registró), vinculándolos a las pruebas reales del repositorio.>

**Tabla 3.2**
*Relación de técnicas, instrumentos de recolección de datos y mecanismos de validez y confiabilidad*

| Objetivo / Variable | Técnica de Recolección | Instrumento / Script de Prueba | Mecanismo de Validez y Confiabilidad | Evidencia en Proyecto / Anexo |
| :--- | :--- | :--- | :--- | :--- |
| `<OE1 / Var>` | `<técnica>` | `<instrumento>` | `<CVR / V Aiken / Cronbach / Calibración / Triangulación>` | `<ruta archivo / Anexo>` |

*Nota.* Elaboración propia.

#### Validez, confiabilidad y protocolo de aplicación
<Detallar procedimientos reales de validación por juicio de expertos, prueba piloto, calibración de sensores/equipos, reproducibilidad de pruebas automatizadas o criterios cualitativos (Lincoln & Guba, 1985; Denzin, 1978), así como permisos y consideraciones éticas.>

---

## 3.5 Parámetros de evaluación (según objetivos)

<Párrafo introductorio explicando cómo cada Objetivo Específico del Capítulo I se operacionaliza en variables, dimensiones, indicadores y umbrales de aceptación sustentados en el Capítulo II.>

**Tabla 3.3**
*Operacionalización de variables y parámetros de evaluación vinculados a los objetivos específicos*

| Objetivo Específico (Cap. I) | Variable y Tipo | Definición Conceptual (Cap. II) | Definición Operacional | Dimensiones | Parámetro / Indicador | Unidad / Fórmula | Escala de Medición | Criterio / Umbral de Evaluación | Prueba / Instrumento |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `<OE1>` | `<Var (VI/VD)>` | `<definición + cita>` | `<cómo se midió>` | `<dim>` | `<indicador>` | `<unidad / LaTeX>` | `<Razón/Intervalo/Ordinal/Nominal>` | `<umbral>` | `<prueba real>` |

*Nota.* Elaboración propia alineada con los objetivos del Capítulo I y las bases teóricas del Capítulo II.

### Definición matemática de métricas técnicas (si aplica)
<Incluir en LaTeX únicamente las fórmulas de evaluación realmente utilizadas en las pruebas del proyecto, definiendo cada término.>

---

## *3.6 Procesamiento y análisis de datos

<Describir el flujo completo de transformación de datos desde su captura cruda hasta su disposición para el Capítulo IV:>
1. **Ingesta y organización:** `<formatos reales, estructura de la matriz de datos>`.
2. **Depuración y control de calidad:** `<limpieza de nulos, duplicados, outliers, sincronización>`.
3. **Herramientas y scripts utilizados:** `<software, librerías, versiones exactas y operación específica que realiza cada script del repositorio>`.
4. **Análisis descriptivo / cualitativo:** `<estadísticos descriptivos, gráficos planificados y/o fases de Análisis Temático de Braun y Clarke (2006) si aplica>`.

---

## *3.7 Análisis estadístico (Diseño experimental)

> *(Incluir únicamente si corresponde al diseño de la investigación; en caso contrario, retirar o justificar explícitamente su no aplicabilidad conforme a la naturaleza del estudio).*

### Diseño experimental y control de validez
<Definir factores, niveles, tratamientos, grupo control vs. experimental, unidad experimental, número de réplicas, aleatorización y mitigación de amenazas a la validez interna, externa, de constructo y de conclusión.>

### Hipótesis estadísticas y nivel de significancia
- **Hipótesis nula ($H_0$):** `<enunciado formal>`
- **Hipótesis alternativa ($H_1$):** `<enunciado formal>`
- **Nivel de significancia:** `<Nivel y potencia justificados y preespecificados, si procede inferencia>`.

### Protocolo de pruebas de supuestos e inferencia estadística
1. **Diagnóstico de distribución:** `<diagnóstico de la distribución de residuos o diferencias, según el diseño>`.
2. **Prueba de homocedasticidad:** `<Levene si aplica comparación de grupos>`.
3. **Prueba inferencial principal y alternativa no paramétrica:** `<ej. t de Student / ANOVA + Tukey HSD si cumple supuestos; U de Mann–Whitney / Wilcoxon / Kruskal–Wallis + Dunn si no cumple normalidad>`.
4. **Criterio de decisión:** Rechazar $H_0$ cuando el valor $p < \alpha$.
