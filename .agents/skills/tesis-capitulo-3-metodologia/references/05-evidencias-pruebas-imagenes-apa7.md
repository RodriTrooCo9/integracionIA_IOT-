# Extracción Forense del Proyecto, Pruebas, Imágenes y Normas APA 7ª Edición

Guía operativa para conectar el Capítulo III con la evidencia real del repositorio y garantizar cumplimiento estricto de las **Normas APA 7ª edición**.

---

## 1. Protocolo Forense de Inspección del Repositorio

El agente debe rastrear y documentar evidencia real antes de redactar:

| Elemento del Capítulo III | Dónde Buscar en el Proyecto Real | Qué Extraer Exactamente |
| :--- | :--- | :--- |
| **3.1 Delimitación** | Cap. I, Perfil de tesis, `README.md`, fechas en logs/commits/datasets | Rango real de fechas, ubicación física/institucional y entorno de despliegue. |
| **3.2 Materiales** | `requirements.txt`, `pyproject.toml`, `package.json`, `Dockerfile`, `platformio.ini`, BOM/esquemáticos, `hardware/`, specs del servidor | Nombres exactos, versiones fijadas, modelos de hardware, sensores, SO y herramientas de prueba. |
| **3.3 Metodología** | `docs/`, historial de sprints/fases, arquitectura, diagramas, README técnico, Cap. II | Fases reales ejecutadas, artefactos generados por fase, validaciones y ciclos iterativos. |
| **3.4.2 – 3.4.4 Criterios y Muestra** | Datasets (`.csv`, `.json`), scripts de filtrado/preprocesamiento, formularios, bitácoras de campo | Reglas reales de filtrado/limpieza, número real de registros/casos/sujetos/ensayos ($N$, $n$). |
| **3.4.5 Técnicas e Instrumentos** | `tests/`, `benchmarks/`, `surveys/`, `instruments/`, scripts de recolección/logging | Nombres de scripts, casos de prueba, formato de logs, cuestionarios, guías y evidencias de validación/calibración. |
| **3.5 Parámetros de Evaluación** | Cap. I (Objetivos), Cap. II (Modelos/Fórmulas), código de métricas (`metrics.py`, `eval/`, JMeter/Pytest config) | Métricas exactas implementadas, fórmulas reales en código, unidades y umbrales objetivo. |
| **3.6 – 3.7 Procesamiento y Estadística** | Notebooks (`.ipynb`), scripts de análisis (`analysis/`, `stats/`), librerías estadísticas usadas | Pasos exactos de limpieza, transformaciones, pruebas de normalidad e inferencia implementadas. |

### Regla de Separación Capítulo III vs. Capítulo IV (Crítica)
- En el **Capítulo III** se describe el **diseño, protocolo, configuración, instrumentos y pruebas ejecutadas** (ej. *"se configuró una suite de 50 escenarios de carga concurrente con Locust v2.x midiendo latencia p95 y tasa de error HTTP"*).
- **NO trasladar** al Capítulo III las tablas de resultados finales, métricas obtenidas ni la discusión/interpretación de hallazgos (eso pertenece exclusivamente al **Capítulo IV: Resultados** y **Capítulo V: Discusión/Conclusiones**).
- Las imágenes incluidas en el Capítulo III deben ser **metodológicas, arquitectónicas o instrumentales** (flujograma de metodología, arquitectura del banco de pruebas, montaje del prototipo/entorno de ensayo, captura del instrumento/protocolo), nunca gráficas de resultados finales.

---

## 2. Normas APA 7ª Edición Obligatorias en el Capítulo III

### 2.1 Citas en el Texto
- **1 autor:** `(Arias, 2012)` o `Arias (2012)`.
- **2 autores:** `(Runeson & Höst, 2009)` en paréntesis / `Runeson y Höst (2009)` en narrativa en español.
- **3 o más autores (desde la primera cita):** `(Hernández-Sampieri et al., 2014)` o `Wohlin et al. (2024)`.
- **Cita textual corta (< 40 palabras):** Entre comillas dobles en el párrafo con número de página `(Arias, 2012, p. 67)`.
- **Cita textual larga (≥ 40 palabras):** Bloque independiente con sangría izquierda de 1.27 cm, sin comillas, con referencia y página.
- **Preferencia académica:** Priorizar el **parafraseo técnico riguroso** con cita de autor y año para mantener bajo índice de similitud antiplagio.

### 2.2 Formato de Tablas (APA 7)
Toda tabla debe ser referida previamente en el texto (ej. *"Como se detalla en la Tabla 3.1..."*).

```markdown
**Tabla 3.1**
*Especificación de materiales de hardware y software empleados en el desarrollo y evaluación*

| Categoría | Recurso / Componente | Especificación / Versión | Función en el Estudio |
| :--- | :--- | :--- | :--- |
| Hardware | ... | ... | ... |
| Software | ... | ... | ... |

*Nota.* Elaboración propia a partir de las especificaciones técnicas registradas en el repositorio del proyecto.
```
- Sin bordes verticales en la versión final de Word/LaTeX (solo línea superior, línea bajo encabezados y línea inferior).

### 2.3 Formato de Figuras e Imágenes del Proyecto (APA 7)
Toda imagen o diagrama debe ser citado explícitamente en el texto antes de mostrarse.

```markdown
**Figura 3.1**
*Flujo metodológico de investigación y desarrollo tecnológico aplicado en el estudio*

![Flujo metodológico del Capítulo III](ruta/real/verificada/figura_3_1.png)

*Nota.* Elaboración propia con base en los procesos técnicos de la norma ISO/IEC/IEEE 12207:2017 y el protocolo de evaluación del proyecto.
```
- Verificar que la ruta de la imagen exista en el repositorio. Si la imagen aún no existe, insertar: `[FIGURA PENDIENTE DE GENERACIÓN/INSERCIÓN: describir contenido exacto y fuente esperada]`.

---

## 3. Banco de referencias metodológicas para cotejar

Consultar estas pistas en fuentes primarias antes de citar. Confirmar metadatos, DOI, edición y correspondencia entre la fuente y la afirmación.

Usar únicamente las referencias **efectivamente citadas** en el texto del Capítulo III:

- Aiken, L. R. (1985). Three coefficients for analyzing the reliability and validity of ratings. *Educational and Psychological Measurement*, *45*(1), 131–142. https://doi.org/10.1177/0013164485451012
- Arias, F. G. (2012). *El proyecto de investigación: Introducción a la metodología científica* (6.ª ed.). Editorial Episteme.
- Ayre, C., & Scally, A. J. (2014). Critical values for Lawshe’s content validity ratio: Revisiting the original methods of calculation. *Measurement and Evaluation in Counseling and Development*, *47*(1), 79–86. https://doi.org/10.1177/0748175613513808
- Baltes, S., & Ralph, P. (2022). Sampling in software engineering research: A critical review and guidelines. *Empirical Software Engineering*, *27*(4), Article 94. https://doi.org/10.1007/s10664-021-10072-8
- Braun, V., & Clarke, V. (2006). Using thematic analysis in psychology. *Qualitative Research in Psychology*, *3*(2), 77–101. https://doi.org/10.1191/1478088706qp063oa
- Cochran, W. G. (1977). *Sampling techniques* (3rd ed.). John Wiley & Sons.
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Creswell, J. W. (2014). *Research design: Qualitative, quantitative, and mixed methods approaches* (4th ed.). SAGE Publications.
- Denzin, N. K. (1978). *The research act: A theoretical introduction to sociological methods* (2nd ed.). McGraw-Hill.
- Easterbrook, S., Singer, J., Storey, M.-A., & Damian, D. (2008). Selecting empirical methods for software engineering research. En F. Shull, J. Singer, & D. I. K. Sjøberg (Eds.), *Guide to advanced empirical software engineering* (pp. 285–311). Springer. https://doi.org/10.1007/978-1-84800-044-5_11
- Eisenhardt, K. M. (1989). Building theories from case study research. *Academy of Management Review*, *14*(4), 532–550. https://doi.org/10.2307/258557
- Hernández-Sampieri, R., Fernández-Collado, C., & Baptista-Lucio, P. (2014). *Metodología de la investigación* (6.ª ed.). McGraw-Hill Education.
- Hernández-Sampieri, R., & Mendoza, C. P. (2018). *Metodología de la investigación: Las rutas cuantitativa, cualitativa y mixta*. McGraw-Hill Education.
- Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly*, *28*(1), 75–105. https://doi.org/10.2307/25148625
- Hurtado, J. (2000). *Metodología de la investigación holística* (3.ª ed.). Fundación Sypal.
- ISO/IEC/IEEE. (2017). *Systems and software engineering — Software life cycle processes* (ISO/IEC/IEEE Standard No. 12207:2017). International Organization for Standardization.
- Lawshe, C. H. (1975). A quantitative approach to content validity. *Personnel Psychology*, *28*(4), 563–575. https://doi.org/10.1111/j.1744-6570.1975.tb01393.x
- Lincoln, Y. S., & Guba, E. G. (1985). *Naturalistic inquiry*. SAGE Publications.
- Montgomery, D. C. (2020). *Design and analysis of experiments* (10th ed.). John Wiley & Sons.
- Pérez Rios, L. R. (2026). Población y muestra en estudios de caso en ingeniería de software: Marco y guía práctica. *Boletín Científico Fronteras Tecnológicas*, *1*(39). https://doi.org/10.23670/FT.2026.1.39
- Runeson, P., & Höst, M. (2009). Guidelines for conducting and reporting case study research in software engineering. *Empirical Software Engineering*, *14*(2), 131–164. https://doi.org/10.1007/s10664-008-9102-8
- Ulrich, K. T., & Eppinger, S. D. (2016). *Product design and development* (6th ed.). McGraw-Hill Education.
- Wohlin, C., Runeson, P., Höst, M., Ohlsson, M. C., Regnell, B., & Wesslén, A. (2024). *Experimentation in software engineering* (2nd ed.). Springer.
- Yin, R. K. (2018). *Case study research and applications: Design and methods* (6th ed.). SAGE Publications.
