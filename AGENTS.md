# AGENTS.md — Tesis de Investigación en Ingeniería de Sistemas

## Propósito del Repositorio
Este repositorio reúne el prototipo IoT con IA y la documentación de la tesis de Ingeniería de Sistemas. Estas instrucciones se aplican en toda sesión de trabajo con la tesis. Las reglas específicas del **Marco Teórico (Capítulo II)** y del **Diseño metodológico (Capítulo III)** figuran en sus apartados correspondientes. Todo texto académico generado o editado debe cumplir rigor científico de nivel grado/posgrado y responder a la naturaleza dual de la Ingeniería de Sistemas: investigación de fenómenos socio-técnicos complejos y fundamentación científica del diseño de artefactos computacionales.

## Reglas del Capítulo II. Marco teórico
1. **Extensión estricta del Capítulo II:** El Marco Teórico completo debe mantenerse en el rango de **26 hojas mínimo y 32 hojas máximo** en formato APA 7.ª edición (equivalente aproximado a **6,800 – 9,200 palabras** considerando tablas comparativas, matriz de operacionalización y figuras técnicas). Nunca rellenar con texto vacío ni truncar variables clave.
2. **Organización deductiva (de lo general a lo específico):** Toda la arquitectura del capítulo transita obligatoriamente del **suprasistema** (paradigmas y teorías macro) al **sistema** (teorías y modelos por variable/dimensión) y al **subsistema** (técnicas, procedimientos, estándares y fundamento tecnológico), culminando en la operacionalización y el marco conceptual.
3. **Análisis crítico obligatorio (prohibida la recopilación enciclopédica):** No redactar resúmenes desconectados ni fichas bibliográficas yuxtapuestas. Contrastar explícitamente enfoques, teorías, paradigmas, técnicas y procedimientos; identificar fortalezas, supuestos, limitaciones y vacíos; y declarar una **postura teórica propia fundamentada**.
4. **Definición rigurosa de términos:** Distinguir estrictamente entre **definición conceptual** (abstracta, respaldada por autor) y **definición operacional** (cómo y con qué instrumento/métrica se mide). Toda definición en el marco conceptual debe formularse en términos **afirmativos**, precisos y unitarios, nunca negativos.
5. **Coherencia triádica inquebrantable:** Mantener trazabilidad 1:1 entre *Planteamiento del Problema / Objetivos* ↔ *Bases Teóricas (Variables y Dimensiones)* ↔ *Matriz de Operacionalización e Indicadores*. Ningún constructo o métrica puede aparecer sin sustento teórico previo.
6. **Prohibición de "manual de usuario":** El Marco Teórico jamás debe incluir tutoriales de instalación, capturas de configuración de IDEs, listados de comandos de sistema operativo ni sintaxis básica de lenguajes de programación. La tecnología se fundamenta desde sus principios arquitectónicos, protocolos, modelos matemáticos y estándares (ISO/IEC, IEEE).
7. **Integridad académica y actualidad bibliográfica:**
   - Cero plagio: priorizar el parafraseo analítico y síntesis crítica sobre citas textuales extensas.
   - Al menos el **70%** de los antecedentes y del estado del arte deben ser publicaciones indizadas (Scopus, IEEE Xplore, ACM DL, Springer, SciELO, Redalyc o repositorios universitarios) con una antigüedad máxima de **5 años**.
   - Se admiten fuentes > 5 años únicamente para **teorías clásicas fundacionales** (p. ej., Teoría General de Sistemas, Design Science Research, Ingeniería de Software clásica) o estándares vigentes en su última edición.
   - Prohibida la **literatura gris no arbitrada**, blogs informales y Wikipedia como respaldo científico.
   - Nunca inventar referencias, autores, DOIs ni hallazgos. Si falta una fuente verificada, marcar `[FUENTE PENDIENTE DE VERIFICACIÓN: criterio de búsqueda]`.
8. **Normativa de formato y citación:** Aplicar **Normas APA 7.ª edición** por defecto (citas narrativas y parentéticas, reglas de <40 y ≥40 palabras, tablas y figuras normadas, referencias ordenadas alfabéticamente). Solo cambiar a **IEEE** si el usuario o el reglamento institucional del proyecto lo especifica explícitamente.

## Estilo académico y pautas del proyecto

- Redactar en español académico, en tercera persona y con párrafos que desarrollen una idea. Definir las siglas en su primera aparición y usar los términos técnicos de forma consistente.
- Distinguir los resultados medidos, simulados o publicados de las funciones implementadas y los resultados esperados. Identificar el origen de cada evidencia y limitar las conclusiones a su alcance.
- Consultar [las observaciones de corrección del TG-I](agents.md) para trabajar los capítulos I y II. Para el Capítulo II, aplicar el rango de **26–32 páginas** solicitado para este proyecto. El rango de 15–30 páginas citado en esas observaciones corresponde a la guía orientativa.
- Aplicar el manual de formato de la Universidad Salesiana de Bolivia. Consultar `tesis-usb-ids` para la coherencia de la tesis y `apa7-universidad` para el formato institucional.

## Convenciones de Trabajo y Archivos
- **Archivos de borrador:** Guardar avances por sección en `docs/capitulo-2/` (ej. `01-antecedentes.md`, `02-bases-teoricas.md`, `03-operacionalizacion.md`, `04-marco-conceptual.md`, `05-sintesis-teorica.md`) y mantener un archivo maestro de control `docs/capitulo-2/indice-vertebrado.md`.
- **Fichas y matrices:** Conservar las fichas de lectura crítica y tablas comparativas en `docs/investigacion/` antes de pasar a la prosa final.
- **Invocación de la skill:** Para planificar, estructurar, investigar, redactar, recalibrar páginas o auditar el Capítulo II, activar y seguir estrictamente la skill `marco-teorico-sistemas` ubicada en `.agents/skills/marco-teorico-sistemas/SKILL.md`. Aplicar en conjunto las pautas de coherencia y formato institucional indicadas arriba.

## Verificación Antes de Entregar Cualquier Sección
Antes de dar por concluida una entrega del Marco Teórico, el agente debe comprobar:
- [ ] El presupuesto de hojas/palabras de la sección encaja en el objetivo global de **26–32 hojas**.
- [ ] La progresión va de lo general a lo específico sin saltos lógicos ni temas ajenos al problema.
- [ ] Cada enfoque, teoría, paradigma, técnica o procedimiento incluye análisis crítico comparativo y justificación de elección.
- [ ] Todos los términos clave están definidos en forma afirmativa y sin duplicar contenido entre Antecedentes, Bases Teóricas y Marco Conceptual.
- [ ] Todas las citas en el texto coinciden con la lista de referencias en APA 7.ª ed. (o IEEE si aplica) y las tablas/figuras cumplen el formato normado.


## Capítulo III. Diseño metodológico

- Para planificar, redactar o auditar el Capítulo III, consultar [tesis-capitulo-3-metodologia](.agents/skills/tesis-capitulo-3-metodologia/SKILL.md). Ampliar el perfil de tesis con métodos reproducibles y cotejar los objetivos e hipótesis con el Capítulo I, y los conceptos e indicadores con el Capítulo II.
- Usar la nomenclatura de la guía USB. Incluir 3.1 Delimitación temporal y espacial, 3.2 Materiales, 3.3 Metodología, 3.4 Planteamiento del estudio y 3.5 Parámetros de evaluación (según objetivos). En 3.4 detallar tipo de estudio, inclusión, exclusión, población y muestra cuando aplique, y técnicas de recolección de datos. Justificar la pertinencia de 3.6 Procesamiento y análisis de datos y 3.7 Análisis estadístico (Diseño experimental). Aplicar la meta de **25–30 páginas** para el capítulo completo, incluidas las tablas y figuras insertadas. Verificar el conteo en el documento renderizado.
- Vincular cada objetivo con variable o categoría, indicador, unidad, instrumento, procedimiento, criterio justificado y evidencia. Distinguir método de investigación de proceso de desarrollo, unidad de observación de unidad experimental, y pruebas planificadas de pruebas ejecutadas.
- Para el invernadero, documentar la estructura temporal y el nivel de replicación antes de elegir el análisis. Separar resultados de simulación, datos públicos y evidencia local. Usar pasado para acciones comprobadas, redactar las previstas como protocolo y marcar faltantes con `[DATO PENDIENTE DE VERIFICACIÓN: descripción — fuente esperada]`. Reservar los resultados y su discusión para el Capítulo IV.
- Aplicar el manual de formato USB y el checklist de la habilidad. Informar brechas de evidencia y toda decisión metodológica que requiera confirmación.
