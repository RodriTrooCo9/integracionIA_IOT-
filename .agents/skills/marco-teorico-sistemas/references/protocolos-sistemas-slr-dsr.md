# Protocolos Científicos para Ingeniería de Sistemas: SLR, DSR y Operacionalización

## 1. Revisión Sistemática de la Literatura (RSL / SLR — Kitchenham & Charters, 2007)
Para dotar de rigor auditable y repetible a la sección **2.1 Antecedentes / Estado del Arte**, aplicar el proceso en tres fases (Kitchenham & Charters, 2007; Becker et al. / UNLP):

### Fase A1: Planificar / Diseñar la Revisión
1. **Justificar la necesidad** de la revisión en relación con el problema de tesis.
2. **Formular preguntas de revisión mediante PICOC** (Petticrew & Roberts; Kitchenham):
   - **P (Population):** Sistema, organización, usuarios, dominio de software o conjunto de datos afectado.
   - **I (Intervention):** Tecnología, arquitectura, algoritmo, metodología o artefacto evaluado.
   - **C (Comparison):** Solución base, método tradicional o enfoque alternativo de contraste.
   - **O (Outcome):** Métricas de resultado (latencia, precisión, usabilidad, seguridad, eficiencia, costos).
   - **C (Context):** Entorno académico, industrial, empresarial o socio-técnico específico.
3. **Protocolo de búsqueda:**
   - Cadena booleana (*search string*) con sinónimos, siglas y variantes en inglés y español (`AND`, `OR`, comillas).
   - Metadatos objetivo: título, resumen y palabras clave.
   - Bibliotecas digitales seleccionadas: **Scopus, IEEE Xplore, ACM Digital Library, SpringerLink, ScienceDirect, SciELO, Redalyc** y repositorios institucionales de tesis.
4. **Criterios de selección y calidad:**
   - *Inclusión:* relevancia directa con las variables, ventana temporal **≤ 5 años**, revisión por pares o tesis evaluada, idioma (español/inglés), disponibilidad de texto completo y resultados medibles.
   - *Exclusión:* duplicados entre bases de datos, literatura gris sin arbitraje, estudios sin validación empírica o métricas, versiones previas de un mismo trabajo.
   - *Prueba piloto:* validar la cadena con estudios semilla conocidos y refinar criterios antes de ejecutar la búsqueda definitiva.

### Fase A2: Conducir la Revisión
1. Ejecutar búsquedas y eliminar duplicados.
2. Filtrado por etapas (título/resumen → conclusiones → texto completo) y aplicación de *backward/forward snowballing* cuando la literatura sea escasa.
3. Evaluación de calidad metodológica (sesgo, validez, rigor experimental) y extracción estructurada de datos usando una **Plantilla de Extracción de Datos** (ID, título, autores, revista/congreso, año, biblioteca digital, contexto, objetivo, metodología/técnica, hallazgos, métricas y limitaciones).

### Fase A3: Documentar y Sintetizar en la Tesis
- Presentar un resumen compacto del protocolo (cadena, bases, ventana y flujo de filtrado).
- Redactar cada antecedente seleccionado (**≤ 200 palabras**) con: **Autor(es) y año → Objetivo → Metodología/tecnología → Hallazgo cuantitativo/cualitativo → Limitación/brecha y aporte específico a la tesis**.
- Consolidar en una **Tabla de Síntesis del Estado del Arte** que evidencie la brecha científica.

---

## 2. Design Science Research (DSR — Hevner et al., 2004; Hevner, 2007)
Cuando la tesis de Ingeniería de Sistemas diseñe, construya o evalúe un **artefacto** (constructo, modelo, método o instanciación de software/arquitectura), fundamentar explícitamente el marco teórico en los **Tres Ciclos de Hevner**:
1. **Ciclo de Relevancia (*Relevance Cycle*):** Conecta el entorno contextual (organización, usuarios, restricciones, problema real) con los requisitos del proyecto y devuelve el artefacto para pruebas de campo o validación piloto.
2. **Ciclo de Rigor (*Rigor Cycle*):** Conecta el proyecto con la **base de conocimiento científico existente** (teorías, modelos matemáticos, estándares, métodos de evaluación — núcleo del Capítulo II) y retorna el nuevo conocimiento generado al corpus científico.
3. **Ciclo de Diseño (*Design Cycle*):** Bucle iterativo central de *construcción y evaluación* (*generate/test*) que refina el artefacto frente a requisitos y restricciones usando teorías del Ciclo de Rigor.

> **Aplicación en 2.2:** Explicar explícitamente qué teorías del *Rigor Cycle* informan las decisiones de diseño del artefacto y qué métricas de evaluación se derivan de ellas, evitando que el proyecto se perciba como un desarrollo empírico aislado.

---

## 3. Pasos de Elaboración desde Variables (Monje Álvarez, 2011; Escuela de Investigación)
1. Identificar elementos teóricos a partir de preguntas, objetivos e hipótesis.
2. Seleccionar variables o categorías de estudio.
3. Mapear relaciones tentativas: antecedentes/independientes (X), resultados/dependientes (Y), mediadores (M) y moderadores (Z).
4. Esquematizar relaciones (X → Y, con M/Z) y alinearlas con el diseño metodológico.
5. Redactar y sustentar cada vínculo desde la teoría elegida.

---

## 4. Operacionalización de Variables y Escalas de Medición (Sección 2.3)

### Distinción Crítica de Definiciones
| Tipo | Qué explica | Origen | Ejemplo en Ingeniería de Sistemas |
| :--- | :--- | :--- | :--- |
| **Definición Conceptual** | Qué es la variable en términos abstractos y teóricos. | Autor o estándar adoptado en 2.2 (siempre con cita). | Grado en que un sistema responde a solicitudes de usuario dentro de umbrales de tiempo y uso de recursos (ISO/IEC 25010). |
| **Definición Operacional** | Procedimiento empírico exacto, instrumento, script o métrica con que se medirá. | Diseño instrumental de la tesis (herramienta, unidad, condición experimental). | Latencia promedio en milisegundos (ms) y tasa de transacciones por segundo (TPS) registradas mediante pruebas de carga automatizadas bajo 500 usuarios concurrentes. |

### Reglas de la Matriz de Operacionalización
- **Dimensiones:** Mínimo **2 dimensiones** por variable compleja (derivadas estrictamente de la teoría adoptada, nunca inventadas arbitrariamente).
- **Indicadores:** Entre **2 y 4 indicadores observables y medibles** por dimensión.
- **Escalas de medición (determinan la estadística válida en Cap. III):**
  - *Nominal:* categorías sin orden (ej. tipo de fallo, protocolo usado).
  - *Ordinal:* categorías con jerarquía (ej. escala Likert de usabilidad 1–5, nivel de criticidad Bajo/Medio/Alto).
  - *Intervalo:* distancias iguales sin cero absoluto (ej. puntuaciones estandarizadas).
  - *Razón:* cero absoluto real (ej. tiempo de respuesta en ms, porcentaje de disponibilidad, precisión F1, tasa de error, costo).

### Estructura Estándar de la Tabla de Operacionalización
| Variable | Definición Conceptual (con cita) | Definición Operacional | Dimensiones | Indicadores | Escala de Medición | Instrumento / Niveles o Rangos |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| V1 (Independiente / Artefacto) | ... | ... | D1.1 / D1.2 | I1.1.1 / I1.1.2 | Nominal / Ordinal / Intervalo / Razón | Herramienta, prueba o escala valorativa |
| V2 (Dependiente / Resultado) | ... | ... | D2.1 / D2.2 | I2.1.1 / I2.1.2 | ... | ... |

### Diferencia con la Matriz de Consistencia
- La **Matriz de Operacionalización** responde *cómo se descompone y mide cada variable* (definiciones, dimensiones, indicadores, escalas e instrumento).
- La **Matriz de Consistencia** alinea en una misma fila *Problema ↔ Objetivos ↔ Hipótesis ↔ Variables ↔ Diseño/Muestra/Análisis*. Sus dimensiones deben coincidir 1:1 con las de la operacionalización.
