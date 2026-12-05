---
name: tesis-capitulo-3-metodologia
description: Redacta, amplía y audita con rigor universitario el Capítulo III (Materiales y Métodos / Marco Metodológico, puntos 3.1 al 3.7) de una tesis de investigación, basándose en el Perfil de Tesis, los Capítulos I y II, y la evidencia empírica real del proyecto (código, hardware, pruebas, logs e imágenes) bajo Normas APA 7ª edición.
---

# Skill: Redacción y Auditoría Estricta del Capítulo III de Tesis (3.1 a 3.7)

Esta skill guía al agente para construir un **Capítulo III de tesis universitaria** de nivel defendible ante tribunal, manteniendo fidelidad absoluta al **formato institucional (3.1 a 3.7)**, ampliando el **Perfil de Tesis**, asegurando trazabilidad total con el **Capítulo I** y **Capítulo II**, y extrayendo toda la base técnica de los **archivos, pruebas e imágenes reales del proyecto**.

---

## Principio Rector de Operación

> **El Capítulo III presenta un contenido similar al del perfil de tesis, pero de forma más amplia en su estructura, fundamentación metodológica y redacción procedimental, cumpliendo el criterio de reproducibilidad científica y basándose en la evidencia real del proyecto.**

---

## Recursos de Referencia (Carga Progresiva)

Antes de redactar cada bloque, consultar las guías especializadas en `references/` y las plantillas en `templates/`:

- `references/01-estructura-3.1-a-3.7.md` — Especificación normativa exacta de cada subsección (3.1 a 3.7), qué incluir, qué prohibir y reglas para `*3.6` y `*3.7`.
- `references/02-diseno-metodologico-ingenieria.md` — Paradigmas, enfoques, alcances, diseños experimentales/no experimentales/estudio de caso/Design Science, ISO/IEC/IEEE 12207 y prototipado/pruebas piloto.
- `references/03-poblacion-muestra-criterios.md` — Población, unidad de análisis, criterios de inclusión/exclusión/eliminación, fórmulas muestrales (Cochran, Yamane, Krejcie & Morgan, Green, Cohen/G*Power) y guía de 5 pasos para estudios de caso en ingeniería de software.
- `references/04-instrumentos-validez-estadistica.md` — Técnicas vs. instrumentos (técnicos, cuantitativos y cualitativos), validez de contenido (Lawshe CVR / Ayre & Scally, V de Aiken, Delphi), confiabilidad (Cronbach, McDonald, Kappa), rigor cualitativo (Lincoln & Guba), triangulación (Denzin), operacionalización, Braun & Clarke (6 fases) y árbol de decisión estadística para 3.7.
- `references/05-evidencias-pruebas-imagenes-apa7.md` — Extracción forense desde código, pruebas e imágenes del repositorio + formato APA 7 y banco de referencias metodológicas canónicas.
- `templates/capitulo-3-plantilla.md` — Esqueleto completo y tablas estructuradas del Capítulo III.
- `templates/checklist-auditoria-jurado.md` — Lista de verificación obligatoria previa a la entrega final.

---

## Flujo de Trabajo Obligatorio (5 Fases Estrictas)

Para un capítulo completo, seguir las cinco fases. Para una revisión puntual, aplicar las fases y evidencias pertinentes al apartado solicitado.

### Aplicación al proyecto USB

- Consultar `AGENTS.md`, las observaciones de `agents.md` y la versión acordada de los capítulos I y II. Aplicar el manual APA 7 de la USB. Las guías y el banco bibliográfico del paquete son material de consulta. Comprobar cada atribución y la edición de los estándares en la fuente primaria antes de citarlos.
- Planificar el capítulo completo para **25–30 páginas**, incluidas las tablas y figuras integradas al texto. Reservar espacio para los materiales, el flujo metodológico y la matriz de evaluación según su pertinencia. Confirmar el conteo en el documento final renderizado, desde el inicio del Capítulo III hasta su última página.
- En el módulo de invernadero, identificar por objetivo la unidad de observación y de análisis y el nivel de asignación del tratamiento. Los registros sucesivos comparten módulo y tiempo. Evaluar orden, estabilización, arrastre, perturbaciones, comparabilidad y dependencia entre periodos. Si la replicación o el diseño resultan insuficientes, presentar el contraste como descriptivo o exploratorio y acotar la inferencia. Definir IAE con unidades de temperatura por tiempo y, si el protocolo lo adopta, normalizar por la duración observada para obtener un error medio en °C.
- Distinguir datos públicos, simulaciones, pruebas del software y ensayos locales. Para visión, definir clases, unidad, partición sin fuga entre imágenes relacionadas y referencia independiente. Separar latencia de procesamiento de oportunidad respecto del primer signo observable. Si faltan casos elegibles o referencia local, registrar la oportunidad local como no estimable.
- Separar configuración declarada, implementación comprobada y ejecución acreditada. Afirmar la adopción de Scrum, XP, RUP, modelo en V o conformidad normativa únicamente si hay registros del proceso. Un mapeo retrospectivo debe identificarse como tal. Si el cotejo deja discrepancias, registrarlas con ruta y estado, y utilizar los marcadores de evidencia pendiente. Los umbrales requieren respaldo o identificación como metas propuestas. Reservar hallazgos y contraste de hipótesis para el Capítulo IV.

### Fase 0: Auditoría Forense del Repositorio y Documentos Previos
Antes de redactar cualquier párrafo, inspeccionar los documentos y artefactos pertinentes para construir un **Inventario de Evidencias**:

1. **Localizar y leer documentos de la tesis:**
   - **Perfil de tesis** (identificar delimitación, materiales iniciales, metodología propuesta, población/muestra y técnicas aprobadas).
   - **Capítulo I** (extraer textualmente: Problema general/específicos, Preguntas, Objetivo General, Objetivos Específicos, Hipótesis si aplica, Variables, Alcances y Delimitación).
   - **Capítulo II** (extraer: definiciones conceptuales de variables, estándares técnicos, frameworks, algoritmos/modelos teóricos, ecuaciones y antecedentes).
2. **Inspeccionar el proyecto técnico real:**
   - **Código y arquitectura:** lenguajes, frameworks, versiones exactas en manifiestos (`package.json`, `requirements.txt`, `pyproject.toml`, `pom.xml`, `Cargo.toml`, `platformio.ini`, `Dockerfile`, `docker-compose.yml`, etc.).
   - **Hardware / Equipos / Infraestructura (si aplica):** microcontroladores, sensores, actuadores, servidores, specs de máquina de pruebas, red, calibraciones, datasheets.
   - **Pruebas y experimentos:** explorar `tests/`, `test/`, `benchmarks/`, `experiments/`, `evaluation/`, `logs/`, `results/`, notebooks `.ipynb`, datasets `.csv`/`.json`/`.xlsx`, reportes de ejecución, pruebas unitarias/integración/carga/estrés/campo/piloto.
   - **Imágenes y figuras existentes:** explorar `images/`, `img/`, `assets/`, `figures/`, `evidencias/`, `docs/`, capturas de ejecución, diagramas de arquitectura/flujo, esquemáticos, fotos del prototipo o escenario de pruebas.
3. **Detectar brechas de información:**
   - Listar explícitamente cualquier elemento exigido por los puntos 3.1 a 3.7 que NO aparezca en el repositorio ni en Cap. I/II/Perfil (ej. fechas exactas de recolección, tamaño poblacional $N$, constancia de juicio de expertos, especificaciones de PC de prueba).
   - **Regla de Oro:** Prohibido inventar o rellenar con supuestos ocultos. Marcar cada faltante como `[DATO PENDIENTE DE VERIFICACIÓN: ...]`.

---

### Fase 1: Matriz de Trazabilidad y Decisión Estructural (Cap. I + II → Cap. III)
Leer `references/01-estructura-3.1-a-3.7.md` y construir internamente (o en borrador verificable):

1. **Mapa de expansión del Perfil → Capítulo III:** Comparar lo prometido en el perfil contra lo ejecutado en el proyecto. Ampliar cada apartado con fundamento epistemológico, autores canónicos y protocolo reproducible.
2. **Mapeo Objetivo Específico → Parámetro de Evaluación → Prueba/Instrumento Real:** Garantizar que **el 100% de los objetivos específicos del Cap. I** tenga parámetros medibles, técnica/instrumento y prueba documentada o procedimiento propuesto identificado como pendiente.
3. **Decisión sobre apartados condicionales (`*3.6` y `*3.7`):**
   - **`*3.6 Procesamiento y análisis de datos`:** Incluir siempre que el estudio procese mediciones, logs, encuestas, entrevistas o pruebas de sistema (casi el 100% de las tesis).
   - **`*3.7 Análisis estadístico (Diseño experimental)`:** Evaluar según la tabla de decisión de `references/01-estructura-3.1-a-3.7.md`:
     - **Incluir obligatoriamente** si hay hipótesis estadística, diseño experimental/cuasiexperimental, comparación con análisis inferencial planificado, pruebas inferenciales o diseño factorial/bloques.
     - **Evaluar/consultar al tesista** si el estudio es puramente cualitativo, descriptivo-documental o de ingeniería sin contraste inferencial; en ese caso no inventar ANOVA ni pruebas $t$ artificiales, sino documentar el criterio o proponer un diseño de evaluación experimental coherente con las pruebas existentes.

---

### Fase 2: Redacción Estricta Sección por Sección (3.1 a 3.7)
Consultar `references/02-diseno-metodologico-ingenieria.md`, `references/03-poblacion-muestra-criterios.md`, `references/04-instrumentos-validez-estadistica.md` y `templates/capitulo-3-plantilla.md`.

Redactar con **prosa académica fluida, rigurosa, en tercera persona impersonal**. Usar pasado para acciones verificadas y futuro o formulación de protocolo para acciones previstas, cumpliendo obligatoriamente:

- **3.1 Delimitación temporal y espacial:** Periodo exacto (inicio–fin y fases cronológicas) y lugar exacto (país, ciudad, institución/laboratorio/entorno digital o físico, contexto operativo), ampliando la delimitación del Cap. I y del Perfil.
- **3.2 Materiales:** Clasificación técnica exhaustiva y verificada en el proyecto (Hardware/Equipos con modelos y características, Software/Entorno de desarrollo/Librerías con versiones exactas, Infraestructura/Datasets/Insumos, Instrumentos de medición/prueba), presentada en prosa explicativa + tabla(s) APA 7.
- **3.3 Metodología:** Distinguir con claridad:
  1. **Metodología de investigación científica** (método hipotético-deductivo, inductivo, analítico-sintético, sistémico, Design Science Research, etc.).
  2. **Metodología de ingeniería / desarrollo / ejecución técnica** (ej. Scrum, XP, RUP, cascada, incremental, mapeo a ISO/IEC/IEEE 12207:2017, prototipado/MVP/prueba piloto) con descripción reproducible fase por fase, entradas, actividades, salidas y evidencias del proyecto. Incluir referencia a diagrama metodológico (Figura APA 7).
- **3.4 Planteamiento del estudio:** Párrafo introductorio articulador + subapartados estrictos:
  - **3.4.1 Tipo de estudio (Investigación o diseño):** Declarar y justificar teóricamente (citando autores en APA 7): Enfoque (cuantitativo/cualitativo/mixto), Tipo/Finalidad (aplicada/tecnológica/básica), Alcance/Nivel (exploratorio/descriptivo/correlacional/explicativo/proyectivo), Diseño (experimental puro/cuasiexperimental/preexperimental/no experimental transversal o longitudinal/estudio de caso) y Temporalidad. Evitar contradicciones epistemológicas.
  - **3.4.2 Criterios de inclusión:** Condiciones observables y verificables que **deben cumplir** las unidades de análisis, sujetos, casos, muestras, registros o escenarios de prueba para ser incorporados.
  - **3.4.3 Criterios de exclusión:** Condiciones que **impiden incluir** una unidad aun cumpliendo inclusión (NO redactar como simples negaciones mecánicas de los criterios de inclusión; incluir además criterios de eliminación si durante las pruebas se descartan mediciones corruptas/incompletas).
  - **3.4.4 Población y muestra:** Definir **unidad de análisis**, **población ($N$)** (o dominio de artefactos/sistemas en estudios de caso de ingeniería de software, evitando definición circular), **tipo de muestreo** (probabilístico, no probabilístico, censal o intencional/teórico justificado), **cálculo matemático del tamaño muestral ($n$)** con fórmula en LaTeX si aplica (Cochran, Yamane, G*Power/Cohen) o los **5 criterios de selección de caso** (Pérez Rios, 2026; Yin, 2018; Runeson & Höst, 2009; Wohlin et al., 2024), declarando explícitamente el tipo de generalización (estadística vs. analítica) y sus límites.
  - **3.4.5 Técnicas de recolección de datos:** Diferenciar rigurosamente **técnica** (procedimiento: observación estructurada, pruebas automatizadas/benchmarking, telemetría/logs, encuesta, entrevista, análisis documental) de **instrumento** (herramienta concreta: script de pruebas, lista de cotejo, cuestionario, guion, sensores calibrados). Documentar **validez y confiabilidad** (juicio de expertos: $CVR$ de Lawshe / Ayre & Scally, $V$ de Aiken, Delphi; consistencia interna: $\alpha$ de Cronbach, $\omega$ de McDonald; calibración/trazabilidad en instrumentos técnicos; rigor cualitativo de Lincoln & Guba y triangulación de Denzin si aplica) + procedimiento de aplicación y aspectos éticos/permisos.
- **3.5 Parámetros de evaluación (según objetivos):** Articular explícitamente con los objetivos específicos del Cap. I y las bases teóricas del Cap. II. Incluir:
  - Narrativa de trazabilidad Objetivo → Variable/Categoría → Parámetro técnico/métrico → Umbral o criterio de éxito.
  - **Tabla de Operacionalización de Variables y Parámetros de Evaluación** (Objetivo específico, Variable y tipo, Definición conceptual [Cap. II], Definición operacional, Dimensiones, Indicadores/Parámetros, Fórmula/Unidad de medida, Nivel de medición, Técnica/Instrumento/Prueba del proyecto).
  - **Matriz de Consistencia** (o referencia cruzada a Anexo si la universidad la exige en anexos) asegurando alineación 100% sin huecos.
- **`*3.6 Procesamiento y análisis de datos`:** Explicar el pipeline completo desde datos crudos hasta tablas/gráficos listos para el Cap. IV (ingesta, depuración/limpieza de outliers o nulos, codificación, matriz de datos, herramientas software exactas con versión y rol analítico, estadística descriptiva y/o las 6 fases de Análisis Temático de Braun & Clarke si hay componente cualitativo). Nunca limitarse a nombrar el software.
- **`*3.7 Análisis estadístico (Diseño experimental)`** *(si aplica)*: Especificar modelo de diseño experimental (factores, niveles, tratamientos, grupo control vs. experimental, unidad experimental, aleatorización, replicación, control de variables extrañas/amenazas a la validez), hipótesis estadísticas ($H_0$, $H_1$), nivel de significancia preespecificado, supuestos y método inferencial solo cuando el diseño los sustente. Consultar `references/04-instrumentos-validez-estadistica.md`.

---

### Fase 3: Integración de Pruebas, Evidencias e Imágenes (APA 7)
Leer `references/05-evidencias-pruebas-imagenes-apa7.md`:

1. Mapear cada prueba real del repositorio (scripts, casos de prueba, logs, configuraciones de benchmark) al subapartado correspondiente (3.2, 3.3, 3.4.5, 3.5, 3.6 o 3.7) describiendo el protocolo exacto sin volcar resultados concluyentes del Cap. IV.
2. Referenciar **solo imágenes existentes** en el proyecto (o proponer especificaciones exactas de diagramas metodológicos a generar, claramente marcados como `[DIAGRAMA PROPUESTO A GENERAR]`).
3. Formatear **100% de tablas, figuras, citas y ecuaciones en Normas APA 7ª edición**.
4. Consolidar las referencias citadas en el Capítulo III para agregarlas a la bibliografía general de la tesis (verificando que cada cita en el texto tenga entrada APA 7).

---

### Fase 4: Auditoría Final Anti-Observaciones de Jurado
Aplicar el checklist completo de `templates/checklist-auditoria-jurado.md` antes de entregar la respuesta final.

El entregable al usuario siempre debe incluir:
1. **El texto completo del Capítulo III** (o la sección solicitada) en Markdown/LaTeX/Word-ready según el formato del proyecto.
2. **Tabla de Trazabilidad Evidencia-Proyecto** (qué archivos, pruebas e imágenes del repositorio respaldan cada subapartado del 3.1 al 3.7).
3. **Informe de Brechas (`[DATO PENDIENTE DE VERIFICACIÓN]`)** si faltó algún dato en el repositorio.
4. **Resultado de Auditoría del Checklist de Jurado** (controles aprobados / observaciones a subsanar).
