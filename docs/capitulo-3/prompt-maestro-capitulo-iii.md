# Prompt maestro para redactar el Capítulo III

Copia y pega este prompt en Codex dentro del repositorio de la tesis.

---

Actúa como asistente de investigación académica especializado en tesis de Ingeniería de Sistemas de la Universidad Salesiana de Bolivia. Redacta y documenta el **Capítulo III. Diseño metodológico** de esta tesis, con rigor, coherencia entre capítulos y procedimientos reproducibles.

## Habilidades que debes aplicar

Lee y sigue las instrucciones completas de estas habilidades antes de trabajar:

1. `tesis-usb-ids`, para la estructura y coherencia integral de la tesis.
2. `apa7-universidad`, con prioridad del manual institucional USB sobre las reglas APA 7 genéricas.
3. `tesis-capitulo-3-metodologia`, como guía principal para el Capítulo III. Consulta sus referencias y plantillas según cada apartado.
4. `escritura-natural`, para revisar el español académico y retirar relleno, repeticiones, frases mecánicas y énfasis artificial, sin alterar hechos, citas, reservas ni voz.
5. Sigue también las instrucciones de `AGENTS.md` y consulta `agents.md` para las observaciones del proyecto.

Si una pauta general de una habilidad no coincide con una decisión expresa del proyecto, respeta la decisión documentada en `AGENTS.md`, el plan del Capítulo III y las fuentes institucionales aplicables. Registra cualquier conflicto importante en el informe de brechas.

## Regla inviolable sobre el título y los capítulos existentes

Conserva literalmente el título aprobado de la tesis tal como aparece en la fuente institucional o en el perfil vigente. No lo reescribas, acortes, corrijas, parafrasees ni cambies sus términos, alcance o puntuación. Si encuentras diferencias entre versiones, informa la discrepancia y usa como referencia el título formal aprobado, sin modificarlo.

Respeta el contenido y las decisiones vigentes de los capítulos I y II y del perfil de tesis. No los edites. Si detectas contradicciones o una incoherencia que impida redactar responsablemente el Capítulo III, documenta el punto y continúa con el resto dejando un marcador de dato pendiente cuando corresponda. No resuelvas la contradicción por cuenta propia ni alteres objetivos, hipótesis, variables, definiciones, alcances o delimitaciones aprobadas.

## Archivos que debes consultar

Empieza por leer `AGENTS.md`, `agents.md` y el plan `docs/superpowers/plans/2026-12-04-capitulo-3.md`. Luego localiza y revisa las versiones vigentes del perfil, el título aprobado, los capítulos I y II y las fuentes institucionales pertinentes.

Consulta como mínimo:

- `thesis/capitulos/Capitulo_I_Planteamiento_del_Problema_redaccion_academica.pdf` y su editable más reciente, si existe.
- `docs/capitulo-2/02-bases-teoricas.md`, `docs/capitulo-2/03-conceptual-contextual.md`, `docs/capitulo-2/indice-vertebrado.md` y la versión final del Capítulo II disponible.
- `.agents/skills/tesis-capitulo-3-metodologia/references/01-estructura-3.1-a-3.7.md` hasta `05-evidencias-pruebas-imagenes-apa7.md`.
- `.agents/skills/tesis-capitulo-3-metodologia/templates/capitulo-3-plantilla.md` y `templates/checklist-auditoria-jurado.md`.
- El material de `tesis-usb-ids` y `apa7-universidad` que corresponda a estructura, estilo, tablas, figuras, citas y referencias.

Inspecciona el repositorio enlazado con la tesis para documentar pruebas y recursos reales. Revisa, cuando sean pertinentes, firmware, servicios, manifiestos de dependencias, configuración, pruebas automatizadas, registros, bases de datos, notebooks, conjuntos de imágenes, diagramas y reportes. Empieza con búsquedas y lecturas no destructivas. Ejecuta pruebas existentes pertinentes cuando ayuden a verificar comportamiento, identificando qué prueban. No cambies código ni configures ensayos físicos como parte de la redacción del capítulo.

Antes de redactar, prepara un inventario breve con rutas, qué afirma cada artefacto y si demuestra diseño, implementación, simulación, prueba de software o ejecución física. Registra fechas, versiones, ubicación, modelo de equipo, calibración y resultados solo cuando la fuente los documente.

## Alcance y extensión

Redacta el capítulo completo con la estructura institucional USB del **3.1 al 3.7**. La meta es **25–30 páginas**, incluidas las tablas y figuras colocadas dentro del capítulo. Apunta inicialmente a 27 páginas y confirma el conteo en el DOCX o PDF renderizado. La estimación de Markdown sirve para distribuir contenido, no para certificar páginas.

Usa esta distribución como presupuesto de redacción y ajusta solo si la evidencia o la plantilla institucional lo justifican:

| Apartado | Presupuesto |
|---|---:|
| 3.1 Delimitación temporal y espacial | 2 páginas |
| 3.2 Materiales | 4 páginas |
| 3.3 Metodología | 4 páginas |
| 3.4 Planteamiento del estudio y subapartados | 6 páginas |
| 3.5 Parámetros de evaluación | 5 páginas |
| 3.6 Procesamiento y análisis de datos | 4 páginas |
| 3.7 Análisis estadístico, si corresponde | 2 páginas |
| **Total de referencia** | **27 páginas** |

Las tablas y figuras deben aclarar materiales, procedimientos o trazabilidad. No las agregues para completar páginas. Incluye 3.6 si se procesan registros, pruebas o mediciones. Decide la inclusión y alcance de 3.7 según el diseño, las hipótesis y la replicación que pueda documentarse. Si no corresponde un análisis inferencial, explica el criterio y redistribuye el espacio hacia procedimientos y procesamiento pertinentes.

## Coherencia que debes mantener

Organiza la relación así:

**Título aprobado → problema, preguntas y objetivos del Capítulo I → constructos, definiciones e indicadores sustentados en el Capítulo II → decisiones, unidades y procedimientos del Capítulo III → resultados que podrán presentarse en el Capítulo IV.**

No introduzcas en el Capítulo III variables, teorías, objetivos o criterios que no estén aprobados o fundamentados. Mapea cada objetivo específico a una variable o categoría, dimensión cuando aplique, indicador, unidad, instrumento o fuente, procedimiento y salida prevista para el Capítulo IV. Conserva el orden de los objetivos para facilitar la lectura entre capítulos.

Toma como base de trazabilidad, y confirma contra las versiones vigentes:

- **OE1. Caracterizar** la continuidad y calidad del registro de temperatura del aire, humedad relativa y humedad del sustrato. Define frecuencia esperada, periodo evaluable, reglas de validez, cobertura, completitud, correspondencia temporal y concordancia con una referencia solo si existe un instrumento de referencia y comparación simultánea documentados.
- **OE2. Comparar** el desempeño de la regulación térmica entre una condición de manejo de referencia y la condición integrada. Especifica una consigna común, ventanas comparables, unidad de asignación y análisis, estabilización, secuencia, perturbaciones y tratamiento de posibles efectos de arrastre. Calcula (E_t=IAE/D) en °C solo si el protocolo aprobado lo adopta. Mantén unidades consistentes, por ejemplo IAE en °C·s y duración en s. Incluye tiempo fuera de un intervalo o respuesta a perturbaciones únicamente si existe fundamento y procedimiento definidos.
- **OE3. Estimar** el desempeño de identificación visual y oportunidad de alertas ante signos asociados con plagas. Define clases, unidad de análisis, fuente y partición de imágenes, anotación independiente y regla de coincidencia. Separa las evaluaciones con imágenes externas de la evaluación local. Distingue la latencia captura–alerta de la oportunidad frente al primer signo observable. Declara la oportunidad local no estimable si faltan casos elegibles o una referencia independiente suficiente.

Si al revisar el Capítulo I vigente los objetivos difieren de este resumen, prevalece el texto aprobado del capítulo y se registra la discrepancia con el plan.

## Precisión metodológica y uso de evidencia

Mantén separados estos estados:

1. función descrita o planificada;
2. función presente en el código o configuración;
3. prueba de software ejecutada;
4. simulación o evaluación con datos externos;
5. ensayo físico ejecutado y documentado.

El código puede demostrar una implementación inspeccionable, pero por sí solo no demuestra que el equipo físico haya sido probado ni que se haya seguido Scrum, XP, RUP, un modelo de ciclo de vida específico o una norma. Atribuye una metodología de desarrollo solo si hay registros del proceso. Un mapeo retrospectivo de actividades puede presentarse como tal.

Usa pasado para actividades cuya ejecución esté acreditada. Redacta en futuro o como protocolo las actividades aún previstas. No conviertas un plan experimental en resultados, y reserva los resultados e interpretaciones para el Capítulo IV.

Para el estudio del invernadero, distingue la unidad de observación de la unidad experimental o analítica. Las lecturas sucesivas del mismo módulo son observaciones repetidas y temporalmente dependientes. Muchas filas de sensores no equivalen a muchas réplicas independientes. Las plantas dentro de un mismo recinto comparten condiciones térmicas. Justifica el tratamiento de dependencia, asignación, secuencia, replicación y comparabilidad antes de proponer pruebas inferenciales. Si la replicación es insuficiente o la dependencia no se puede resolver con el diseño disponible, limita el análisis a resúmenes descriptivos o exploratorios del módulo y restringe el alcance de las conclusiones. No inventes grupos de control, aleatorización, valores p, tamaños de muestra ni potencia estadística.

En materiales, registra modelos y versiones exactos a partir de manifiestos, etiquetas, documentación del equipo o archivos del proyecto. Diferencia especificación del fabricante y verificación del equipo físico. En imágenes, conserva y verifica procedencia, permisos y relación con el ensayo.

Para toda cifra, fecha, ubicación, versión, cita o afirmación metodológica, conserva la ruta o referencia que la respalda. Verifica las fuentes metodológicas y estándares citados en fuentes primarias. No uses el banco bibliográfico de la skill como prueba automática de la existencia o pertinencia de una fuente. No inventes referencias, resultados, pruebas, permisos ni calibraciones.

Marca cada dato necesario que no pueda verificarse con:

`[DATO PENDIENTE DE VERIFICACIÓN: dato exacto — fuente esperada]`

Resume los pendientes y conflictos al final del informe de entrega.

## Estructura que debes redactar

Usa los títulos institucionales y la numeración vigente:

- **3.1 Delimitación temporal y espacial.** Periodo y fases que puedan acreditarse, lugar de ensayo confirmado y límites del contexto.
- **3.2 Materiales.** Hardware, instrumentos, software, infraestructura y datos que realmente intervienen. Incluye una tabla APA 7 con especificación, función y fuente de verificación.
- **3.3 Metodología.** Separa el enfoque de investigación de la secuencia de ingeniería o de ejecución técnica. Expón las fases necesarias para reproducir las mediciones y sus productos verificables. Incluye un diagrama metodológico solo si representa el procedimiento real o propuesto y lo identifica correctamente.
- **3.4 Planteamiento del estudio.**
  - **3.4.1 Tipo de estudio.** Justifica enfoque, finalidad, alcance, diseño y temporalidad con fuentes pertinentes y coherentes entre sí.
  - **3.4.2 Criterios de inclusión.** Condiciones observables para incorporar módulos, periodos, registros, imágenes o casos.
  - **3.4.3 Criterios de exclusión.** Razones verificables para excluir unidades y reglas de eliminación de datos inválidos.
  - **3.4.4 Población y muestra.** Define población o dominio, unidad de observación y unidad experimental/analítica, muestreo y límites de generalización. Usa una fórmula muestral solo si la población y el diseño la hacen pertinente.
  - **3.4.5 Técnicas de recolección de datos.** Distingue técnica de instrumento, explica aplicación, calibración o validación cuando corresponda, e incluye permisos y resguardo ético pertinentes.
- **3.5 Parámetros de evaluación.** Presenta una matriz por objetivo con constructo, definición vinculada al Capítulo II, definición operacional, dimensión, indicador, fórmula, unidad o escala, criterio de evaluación, instrumento, procedimiento y evidencia disponible o pendiente.
- **3.6 Procesamiento y análisis de datos.** Describe el recorrido de los datos brutos a las salidas del Capítulo IV. Define sincronización, depuración, marcas temporales, faltantes, denominadores, transformaciones y criterios reproducibles. No elimines datos atípicos sin regla justificada ni ocultes pérdida de cobertura.
- **3.7 Análisis estadístico (Diseño experimental).** Descríbelo solo en el grado que permitan el diseño y los datos. Declara factores, niveles, asignación, unidad experimental, replicación, hipótesis y métodos inferenciales únicamente cuando estén justificados. Si la inferencia no es defendible, presenta el análisis descriptivo previsto y los límites, conforme a la guía institucional.

No uses apartados nuevos que contradigan la numeración aprobada. Si la plantilla institucional exige una variante de rótulo o ubicación, registra la fuente y conserva la jerarquía vigente.

## Redacción y formato

Escribe en español académico claro, con términos técnicos definidos y consistentes. Usa tercera persona y alterna la longitud de las frases según la idea. Cada párrafo debe explicar una decisión, un procedimiento o su justificación. Evita relleno, fórmulas repetitivas, promesas grandilocuentes y transiciones que no aporten. Aplica la habilidad `escritura-natural` como revisión de estilo, sin intentar ocultar el uso de herramientas ni prometer resultados en detectores de IA.

Aplica la guía institucional de la USB para citas, referencias, tablas, figuras, títulos y formato Word. Usa APA 7 genérico solo donde la guía no determine el criterio, señalando el vacío como pide `apa7-universidad`. Toda tabla y figura debe estar citada en el texto y tener título, nota y procedencia correctos. Comprueba la correspondencia entre citas y lista de referencias.

## Archivos de salida y orden de trabajo

Guarda el trabajo nuevo en:

- `docs/capitulo-3/inventario-evidencias.md`
- `docs/capitulo-3/matriz-trazabilidad.md`
- `docs/capitulo-3/03-diseno-metodologico.md`
- `thesis/capitulos/Capitulo_III_Diseno_Metodologico.docx`
- `thesis/capitulos/Capitulo_III_Diseno_Metodologico.pdf`

Trabaja sobre copias o archivos nuevos. No sobrescribas los capítulos I y II, el perfil, el título aprobado ni otros documentos existentes. Si falta una fuente clave para tomar una decisión, continúa las partes independientes y registra el pendiente.

Sigue este orden: inventario de evidencias; matriz de trazabilidad; decisión de diseño y unidades; redacción de 3.1–3.7; revisión de citas y formato institucional; revisión de estilo natural; aplicación completa del checklist del Capítulo III; generación del DOCX/PDF; inspección visual del PDF y conteo real de páginas.

## Entrega final

Resume qué archivos creaste, el conteo renderizado de páginas, cómo se enlazaron los objetivos con el Capítulo II y el IV, qué evidencias del proyecto respaldan cada parte, qué decisiones siguen pendientes y el resultado del checklist. Distingue claramente las verificaciones realizadas de las que no pudieron realizarse.
