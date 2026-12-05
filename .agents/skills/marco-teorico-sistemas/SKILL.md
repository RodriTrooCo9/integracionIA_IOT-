---
name: marco-teorico-sistemas
description: Diseña, estructura, redacta y audita el Marco Teórico (Capítulo II) de una tesis de investigación en Ingeniería de Sistemas con extensión estricta de 26 a 32 hojas. Organiza las bases teóricas de lo general a lo específico, realiza análisis crítico de enfoques, teorías, paradigmas, técnicas y procedimientos, define términos clave, aplica protocolos SLR (Kitchenham) y DSR (Hevner), construye matrices de operacionalización y valida formato APA 7.ª edición. Usar cuando el usuario pida planificar, vertebrar, redactar, ampliar, resumir o revisar el marco teórico, antecedentes, estado del arte, bases teóricas o marco conceptual de una tesis de Ingeniería de Sistemas. No usar para redactar código fuente de producción, manuales de usuario, guías de instalación de herramientas ni otros capítulos completos como implementación o resultados.
---

# Marco Teórico de Tesis en Ingeniería de Sistemas (26–32 Hojas)

## Objetivo Operativo
Construir un **Capítulo II: Marco Teórico** científicamente defendible, con una extensión controlada entre **26 hojas (mínimo) y 32 hojas (máximo)** en formato académico estándar APA 7.ª edición según el manual de la USB. La estimación en Markdown orienta la redacción. Para confirmar el rango, contar las páginas del capítulo en el documento renderizado.

El capítulo debe sustentar teórica y tecnológicamente el problema de investigación mediante:
1. **Bases teóricas relacionadas con la investigación** organizadas estrictamente **de lo general a lo específico** (*suprasistema → sistema → subsistema*).
2. **Análisis crítico** (no descriptivo) de los principales **enfoques, teorías o paradigmas, técnicas o procedimientos** vinculados al objeto de estudio.
3. **Definición precisa de los principales términos utilizados** (conceptual, operacional y glosario afirmativo no redundante).
4. **Trazabilidad exacta** con el planteamiento del problema, los objetivos, las hipótesis (si aplican) y el diseño metodológico.

## Recursos de Referencia y Utilidades (Cargar Según la Fase)
Leer el archivo correspondiente en `references/` antes de ejecutar la fase asociada:
- Presupuesto de hojas, árbol deductivo y 8 operaciones de análisis crítico: `references/estructura-26-32-hojas.md`.
- Protocolo de Revisión Sistemática de Literatura (Kitchenham & Charters), *Design Science Research* (Hevner) y Operacionalización de Variables: `references/protocolos-sistemas-slr-dsr.md`.
- Formato APA 7.ª edición (citas, tablas, figuras e imágenes), prevención de plagio y rúbrica de auditoría: `references/normativa-apa7-calidad.md`.
- Validador automático de extensión (26–32 hojas), secciones y marcadores pendientes: `scripts/validar_marco_teorico.py`.

## Árbol de Decisión de Entrada
Identificar en qué estado llega el usuario:
- **Caso A — Inicio desde cero (solo tiene tema, título o Capítulo I):** Ejecutar en orden desde la **Fase 1** y pausar tras entregar el **Índice Vertebrado** para confirmación antes de redactar texto completo.
- **Caso B — Ya tiene artículos, PDFs o fichas:** Ejecutar desde la **Fase 2** (sistematización SLR + matrices críticas) y continuar hasta la auditoría final.
- **Caso C — Tiene borrador existente fuera de rango (< 26 o > 32 hojas) o con observaciones del asesor/jurado:** Ejecutar primero la **Fase 5** (auditoría + `scripts/validar_marco_teorico.py`) y luego refactorizar por bloques.

## Presupuesto Maestro de Extensión (26 a 32 Hojas)
Respetar esta distribución para equilibrar profundidad teórica, estado del arte y claridad terminológica:

| Sección del Capítulo II | Mínimo | Máximo | Palabras aprox. | Foco obligatorio |
| :--- | :---: | :---: | :---: | :--- |
| **Introducción del Capítulo** | 1.0 hoja | 1.0 hoja | 250–300 | Propósito, hilo deductivo y vínculo con Cap. I. |
| **2.1 Antecedentes / Estado del Arte** | 5.0 hojas | 7.0 hojas | 1,350–2,000 | Protocolo SLR + antecedentes int./nac./loc. + tabla de brechas. |
| **2.2 Bases Teóricas (General → Específico)** | 14.0 hojas | 16.0 hojas | 3,600–4,600 | Análisis crítico de paradigmas, enfoques, teorías, técnicas y procedimientos. |
| **2.3 Operacionalización y Trazabilidad** | 2.5 hojas | 3.5 hojas | 600–900 + tabla | Definición conceptual vs. operacional, dimensiones, indicadores y escalas. |
| **2.4 Marco Conceptual (Términos Clave)** | 2.5 hojas | 3.0 hojas | 650–850 | Definiciones afirmativas precisas + relaciones/mapa conceptual. |
| **2.5 Síntesis y Posicionamiento Teórico** | 1.0 hoja | 1.5 hojas | 300–450 | Modelo teórico adoptado/propuesto y puente al Cap. III. |
| **TOTAL CAPÍTULO II** | **26.0 hojas** | **32.0 hojas** | **~6,750–9,100** | **Rango obligatorio cumplido (ajustado por tablas/figuras).** |

## Flujo de Trabajo Procedimental (5 Fases)

### Fase 1: Diagnóstico de Insumos y Vertebración (Método del Índice)
1. Extraer del usuario (o de los documentos del repositorio):
   - Título de la tesis, planteamiento del problema, pregunta(s) de investigación, objetivo general y específicos, hipótesis (si corresponde) y enfoque (cuantitativo, cualitativo o mixto).
   - Variables o categorías de estudio (independiente/dependiente o artefacto/entorno) y línea de investigación en Ingeniería de Sistemas.
   - Norma institucional (por defecto **APA 7.ª edición**; opcional **IEEE**).
2. Si falta alguno de estos insumos críticos, solicitarlo brevemente antes de redactar texto definitivo.
3. Construir el **Índice Vertebrado** aplicando la arquitectura deductiva (*Suprasistema → Sistema → Subsistema*) y asignar el cupo de hojas/palabras por subtítulo según `references/estructura-26-32-hojas.md`.
4. Verificar que no exista traslape funcional entre **2.1 Antecedentes** (estudios previos), **2.2 Bases Teóricas** (teorías, paradigmas, técnicas y modelos) y **2.4 Marco Conceptual** (definiciones operativas/glosario técnico).

### Fase 2: Sistematización Bibliográfica Crítica (SLR + Fichas)
1. Para el **Estado del Arte (2.1)**, aplicar el protocolo de Revisión Sistemática de Literatura (Kitchenham & Charters) de `references/protocolos-sistemas-slr-dsr.md`: preguntas PICOC, cadena booleana, bibliotecas indizadas (Scopus, IEEE Xplore, ACM DL, SpringerLink, SciELO, Redalyc), criterios de inclusión/exclusión (ventana ≤ 5 años, ≥ 70% de fuentes recientes), prueba piloto y evaluación de calidad.
2. Sintetizar cada fuente relevante en una **ficha de lectura crítica** (tesis del autor, método/técnica, hallazgo, limitación y aporte al estudio).
3. Para las **Bases Teóricas (2.2)**, reunir de **2 a 4 enfoques, teorías, paradigmas o técnicas candidatas** por cada eje problemático y elaborar una **matriz comparativa crítica** (alcance, supuestos, mecanismos, evidencia, fortalezas, limitaciones) antes de redactar la prosa.
4. **Regla estricta de veracidad:** Trabajar exclusivamente con fuentes proporcionadas por el usuario o verificables. Nunca inventar autores, años ni DOIs; cuando falte bibliografía, insertar `[FUENTE PENDIENTE DE VERIFICACIÓN: descriptor + cadena de búsqueda sugerida]`.

### Fase 3: Redacción Analítica de lo General a lo Específico
Redactar por bloques coherentes en prosa expositivo-analítica continua (tercera persona impersonal, voz crítica del investigador):
1. **Introducción del Capítulo (1 hoja):** Función epistémica del marco teórico y mapa deductivo del capítulo.
2. **2.1 Antecedentes / Estado del Arte (5–7 hojas):**
   - Resumen del protocolo de búsqueda y selección (SLR).
   - Subsecciones: **2.1.1 Internacionales**, **2.1.2 Nacionales**, **2.1.3 Locales** (cada estudio ≤ 200 palabras con autor, año, objetivo, metodología, hallazgo y brecha/aporte a la tesis).
   - **Tabla comparativa de síntesis y brechas** que justifique la necesidad científica/tecnológica del estudio.
3. **2.2 Bases Teóricas (14–16 hojas) — Eje Central:**
   - **Nivel 1 — Suprasistema (3–4 hojas):** Análisis crítico de paradigmas y marcos macro (Teoría General de Sistemas, Teoría de Sistemas de Información, *Design Science Research* con los tres ciclos de Hevner, paradigmas de investigación).
   - **Nivel 2 — Sistema (6–7 hojas):** Desarrollo por **Variable 1**, **Variable 2** y sus **Dimensiones**. Contrastar teorías y modelos candidatos, evaluar compatibilidad de supuestos y justificar la **teoría espina dorsal** elegida. Incorporar normas/estándares vigentes (ISO/IEC, IEEE) en su última edición.
   - **Nivel 3 — Subsistema (4–5 hojas):** Análisis crítico de **técnicas, procedimientos, arquitecturas, algoritmos, modelos de datos o metodologías de ingeniería** (Scrum, XP, RUP, análisis estructurado, cliente-servidor, modelos relacionales/NoSQL, técnicas de IA/evaluación) comparando rendimiento, escalabilidad, seguridad y adecuación al problema. **Prohibido incluir manuales de usuario, instalación de IDEs o sintaxis básica de código.**
4. **2.3 Operacionalización de Variables y Trazabilidad (2.5–3.5 hojas):**
   - Explicar la correspondencia entre constructos teóricos y métricas computacionales/empíricas.
   - Incluir la **Tabla de Operacionalización de Variables** (Variable, Definición Conceptual citada, Definición Operacional, Dimensiones [≥ 2 por variable compleja], Indicadores [2–4 por dimensión], Escala de Medición y Niveles/Rangos).
5. **2.4 Marco Conceptual / Definición de Términos Básicos (2.5–3.0 hojas):**
   - Definir de manera precisa, unitaria y **en términos afirmativos** (nunca negativos) los términos técnicos esenciales que no deban repetirse de 2.2.
   - Explicitar las **relaciones entre conceptos** (modelo o mapa conceptual).
6. **2.5 Síntesis y Posicionamiento Teórico (1–1.5 hojas):**
   - Declarar explícitamente la postura teórica final y el modelo teórico adoptado/propuesto ($X
ightarrow Y$, mediadores/moderadores).
   - Cerrar con la transición metodológica hacia el **Capítulo III**.

### Fase 4: Control de Extensión (Calibración 26–32 Hojas)
1. Ejecutar el validador incluido en la skill sobre el archivo o carpeta de borradores:
   ```bash
   python3 .agents/skills/marco-teorico-sistemas/scripts/validar_marco_teorico.py docs/capitulo-2/
   ```
2. Si el entorno no permite ejecutar Python, estimar manualmente:
   `Hojas ≈ (Palabras_de_prosa / 265) + (N_tablas × 0.65) + (N_figuras × 0.55) + (N_encabezados × 0.08)`
3. **Ajuste por desviación:**
   - **Si resulta < 26 hojas:** Profundizar el contraste crítico en 2.2 (supuestos, limitaciones, evidencia empírica y comparación de técnicas/procedimientos) o ampliar la discusión de brechas en 2.1. Nunca añadir relleno descriptivo.
   - **Si resulta > 32 hojas:** Comprimir antecedentes a ≤ 200 palabras, eliminar detalles instrumentales en 2.2.3 y sintetizar comparaciones verbales en tablas analíticas.

### Fase 5: Auditoría Final de Rigor y Formato
Aplicar la rúbrica de `references/normativa-apa7-calidad.md`:
1. Comprobar el test sistémico (*Suprasistema → Sistema → Subsistema*).
2. Verificar formato **APA 7.ª edición** en citas narrativas/parentéticas, bloques ≥ 40 palabras, numeración/notas de tablas y figuras, y lista de referencias.
3. Entregar un **Reporte de Auditoría** con: conteo de palabras y hojas estimadas por sección, verificación de coherencia triádica, balance de antigüedad de fuentes (≥ 70% ≤ 5 años en antecedentes) y relación de marcadores pendientes de verificación (si existen).

## Aplicación al proyecto USB

Consultar `AGENTS.md` y las observaciones del TG-I en `agents.md` antes de proponer el índice. Adaptar el esquema 2.1–2.5 a la estructura aprobada, incluyendo el contexto legal cuando corresponda. Para trabajos puntuales o cuando el usuario ya aprobó el índice, continuar dentro del alcance pedido.

Aplicar SLR y DSR cuando correspondan al diseño. Identificar como búsqueda estructurada cualquier revisión que aún no cumpla el protocolo completo. Verificar cada fuente primaria antes de citarla y registrar vacíos bibliográficos con los marcadores de `AGENTS.md`. Comprobar el 70 % con fuentes únicas en la matriz bibliográfica.

Para una primera estimación, ejecutar `python3 .agents/skills/marco-teorico-sistemas/scripts/validar_marco_teorico.py docs/capitulo-2/`. Los indicadores del script son aproximados. Revisar manualmente las secciones según el índice aprobado y confirmar la extensión en el documento renderizado.
