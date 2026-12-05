# Diseño Metodológico, Paradigmas e Ingeniería de Sistemas/Software

Referencia consolidada para fundamentar con rigor académico los apartados **3.3 Metodología** y **3.4.1 Tipo de estudio (Investigación o diseño)**.

---

## 1. Paradigmas y Enfoques de Investigación

Según Hernández-Sampieri y Mendoza (2018), Hernández-Sampieri et al. (2014), Creswell (2014) y Arias (2012):

| Enfoque | Base Epistemológica | Lógica | Propósito Central | Aplicación Típica en Ingeniería |
| :--- | :--- | :--- | :--- | :--- |
| **Cuantitativo** | Positivismo / Postpositivismo | Deductiva y secuencial | Medición numérica, control de variables, modelado, predicción, optimización y prueba estadística de hipótesis. | Benchmarks, experimentos controlados, sensores/IoT, control PID, ML/IA, métricas de rendimiento y encuestas estructuradas. |
| **Cualitativo** | Fenomenología / Constructivismo / Hermenéutica | Inductiva y holística | Comprensión profunda de significados, prácticas organizacionales y experiencias en contexto natural. | Entrevistas a usuarios/desarrolladores, etnografía de equipos ágiles, análisis documental y estudios de caso interpretativos. |
| **Mixto** | Pragmatismo | Integración secuencial o concurrente | Combinar evidencia numérica (tendencias/desempeño) con comprensión contextual mediante triangulación metodológica. | Evaluación técnica cuantitativa del prototipo + entrevistas/grupos focales de usabilidad y adopción organizacional. |

---

## 2. Tipología, Finalidad y Alcances (Niveles) de la Investigación

| Alcance / Nivel | Propósito Epistémico | Manejo de Variables | Control Empírico | Referente Canónico |
| :--- | :--- | :--- | :--- | :--- |
| **Exploratorio** | Familiarizarse con fenómenos poco estudiados o emergentes. | Variables no delimitadas o abiertas. | Mínimo / Abierto | Hernández-Sampieri & Mendoza (2018) |
| **Descriptivo** | Caracterizar propiedades, perfiles o desempeño del objeto de estudio. | Variables medidas de forma independiente. | Observacional / Estructurado | Tamayo y Tamayo (2004); Arias (2012) |
| **Correlacional** | Evaluar el grado de asociación o covarianza entre dos o más variables. | Variables interrelacionadas sin manipulación deliberada. | Control estadístico | Hernández-Sampieri et al. (2014) |
| **Explicativo** | Establecer relaciones causa–efecto y mecanismos subyacentes. | Variables independientes (causa) y dependientes (efecto). | Alto (Experimental / Cuasiexperimental) | Bunge (2004); Hernández-Sampieri & Mendoza (2018) |
| **Proyectivo / Tecnológico** | Diseñar, desarrollar y validar prototipos, modelos o sistemas que resuelvan un problema práctico. | Diagnóstico del estado actual → diseño y validación del artefacto. | Aplicado / Controlado en pruebas | Hurtado (2000); Hevner et al. (2004); Ulrich & Eppinger (2016) |

**Distinción crítica (Error frecuente de jurado):**
- **Tipo según finalidad:** *Básica* (generar teoría) vs. *Aplicada / Tecnológica* (resolver un problema concreto mediante conocimiento científico/ingenieril).
- **No confundir alcance con técnica o instrumento:** *"Descriptivo"* es el alcance; *"encuesta"* o *"benchmarking"* es la técnica; *"cuestionario"* o *"script de carga"* es el instrumento.

---

## 3. Diseños de Investigación (Incluyendo Ingeniería de Software Empírica)

### 3.1 Diseños Cuantitativos Tradicionales (Hernández-Sampieri et al., 2014; Arias, 2012)
- **Experimentales (manipulación intencional de VI para medir efecto en VD):**
  - *Experimento puro (RCT):* Manipulación de VI + grupo control/comparación + asignación aleatoria + control de variables extrañas.
  - *Cuasiexperimento:* Manipulación de VI en grupos intactos o condiciones parcialmente controladas sin aleatorización completa (muy común en entornos organizacionales o pruebas con sistemas reales).
  - *Preexperimento:* Grado mínimo de control (ej. un solo grupo con preprueba-postprueba); requiere declarar explícitamente sus limitaciones de validez interna.
- **No experimentales (observación en contexto natural sin manipulación de VI):**
  - *Transversal (transeccional):* Recolección de datos en un único momento temporal.
  - *Longitudinal (evolutivo):* Recolección a través de múltiples puntos en el tiempo para analizar cambios o tendencias.

### 3.2 Diseños en Ingeniería de Sistemas, Software y Tecnología (Easterbrook et al., 2008; Molléri & Petersen, 2024; Wohlin et al., 2024; Yin, 2018; Runeson & Höst, 2009)
- **Design Science Research (DSR — Hevner et al., 2004):** Paradigma orientado a la creación y evaluación rigurosa de un *artefacto tecnológico* (arquitectura, algoritmo, prototipo, modelo, método) para resolver un problema organizacional o técnico relevante. Ciclo iterativo: *Identificación del problema → Diseño y construcción del artefacto → Demostración → Evaluación empírica → Comunicación*.
- **Estudio de Caso en Ingeniería de Software (Yin, 2018; Runeson & Höst, 2009; Wohlin & Rainer, 2022):** Investigación empírica de un fenómeno contemporáneo en su contexto real cuando los límites entre fenómeno y contexto no son nítidos. Debe declarar explícitamente uno de cuatro propósitos:
  1. *Exploratorio* (generar hipótesis/insights iniciales),
  2. *Descriptivo* (documentar cómo ocurre un fenómeno o arquitectura),
  3. *Explicativo* (explicar relaciones causales en contexto),
  4. *Mejorativo* (evaluar el efecto de una intervención tecnológica).
  *Requisito:* Triangulación de múltiples fuentes de datos y declaración explícita del contexto.
- **Simulación:** Evaluación de sistemas o algoritmos en un entorno virtual controlado cuando la experimentación física a gran escala es inviable o riesgosa.

### 3.3 Mapeo Pregunta de Investigación → Diseño Metodológico (Easterbrook et al., 2008; Molléri & Petersen, 2024)

| Tipo de Pregunta (Cap. I) | Método / Diseño Pertinente | Justificación Metodológica |
| :--- | :--- | :--- |
| **Existencia / Descripción** | Encuesta, Observación, Análisis documental, Estudio de caso | Caracteriza atributos y prevalencia en contexto real. |
| **Descriptiva–Comparativa** | Encuesta comparativa, Estudio de caso múltiple, Benchmark | Contrasta propiedades entre configuraciones o grupos. |
| **Relación / Asociación** | Estudio correlacional (Encuesta + métricas) | Cuantifica covarianza entre variables sin intervención. |
| **Causalidad / Comparativa Causal** | Experimento controlado, Cuasiexperimento, Minería de datos | Controla factores confusores para aislar efecto de la VI. |
| **Diseño / Solución Tecnológica** | Design Science Research (DSR), Investigación-Acción, Prototipado + Evaluación Experimental | Construye un artefacto y verifica empíricamente si cumple requisitos y objetivos. |

---

## 4. Metodologías de Desarrollo Técnico, Estándar ISO/IEC/IEEE 12207 y Prototipado (Para 3.3)

En tesis de ingeniería de sistemas, software o tecnología, **3.3 Metodología** debe articular el método de investigación con la **metodología de desarrollo/construcción técnica**:

1. **Marco normativo de ciclo de vida — ISO/IEC/IEEE 12207:2017:**
   Permite auditar y estructurar los procesos técnicos independientemente del ciclo elegido (ágil, incremental, evolutivo o secuencial):
   - Análisis de negocio o misión.
   - Definición de necesidades y requerimientos de las partes interesadas.
   - Definición de requerimientos del sistema/software.
   - Definición de la arquitectura y definición del diseño.
   - Análisis del sistema, implementación e integración.
   - **Verificación** (*¿construimos el sistema correctamente?*) y **Validación** (*¿construimos el sistema correcto frente a los objetivos?*).
   - Transición, operación y mantenimiento.
2. **Tipología de Prototipos e Innovación Tecnológica (Ulrich & Eppinger, 2016; Baxter, 2015):**
   - *Prototipo conceptual:* Valida arquitectura e idea general.
   - *Prototipo virtual:* Modelos CAD o simulaciones en software (MATLAB, COMSOL, simulación de red/software).
   - *Prototipo funcional:* Integra componentes reales (hardware/software) para pruebas técnicas de desempeño.
   - *Prototipo de alta fidelidad / MVP:* Versión operativa mínima viable para **pruebas piloto** en condiciones reales pero controladas antes del despliegue completo.
3. **Evaluación técnica y económica (cuando aplique a los objetivos):**
   - Pruebas piloto en condiciones reales controladas (duración, criterios de falla, métricas).
   - Evaluación Costo–Beneficio (ECB) con costos de inversión/operación e indicadores (VAN, TIR, B/C, Periodo de Recuperación) solo si el Cap. I incluye viabilidad económica.
