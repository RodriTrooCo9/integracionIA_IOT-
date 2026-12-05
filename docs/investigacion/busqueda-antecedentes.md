# Registro de búsqueda estructurada y cómputo bibliográfico — 2.1

Fecha de ejecución y corte: 4 de diciembre de 2026. Ventana estricta: 04/12/2021–04/12/2026. Este registro corresponde al bloque 2.1; no es una revisión sistemática exhaustiva ni acredita acceso directo a Scopus, IEEE Xplore o ACM DL.

## Preguntas orientadoras

- ¿Qué evidencia permite caracterizar continuidad y calidad del seguimiento ambiental?
- ¿Qué comparaciones publicadas ayudan a diferenciar actuación por umbrales, control térmico y transporte de datos?
- ¿Qué prueba visual respalda reconocimiento y cuáles son sus límites ante cambio de dominio y evaluación temporal?

PICOC de orientación: población, sistemas de seguimiento/control e imágenes de papa; intervención, adquisición IoT/control y visión; comparación, condiciones de red y modelos base cuando el artículo las ofrece; resultados, pérdidas, retardos y métricas visuales; contexto, simulación, prototipo, datos públicos y cultivo observado por cada fuente. No se declara protocolo Kitchenham completado.

## Accesos y consultas efectivamente ejecutados

Se partió de los DOI y autores observados en el borrador. Se usaron buscador web y acceso directo a editores y repositorios. La consulta por título/DOI fue preferida a cadenas amplias cuando la fuente ya estaba identificada. Se probaron estas consultas:

- `"Single neuron PID" "2024" greenhouse RT-Thread Huang` — sin recuperación primaria suficiente; no incluido.
- `"Jurnal Nasional Teknik Elektro" Scopus indexed` — recuperó otra revista de Andalas. No se usa como evidencia de indización de Wardihani: título e ISSN difieren.
- `"Journal of Agricultural Engineering" indexing Scopus` — se distinguió Pavia/PAGEPress, ISSN 2239-6268, de la publicación India.
- `"s41598-024-82272-3" "73.29" "76.51"` — búsqueda auxiliar sin sustitución de tablas.
- `"1587" "YOLOv5s" "90.3" "Table"` — recuperación auxiliar; cotejo final en PDF editorial.
- `"8564" "greenhouse" "10.6%"` — resultados irrelevantes; descartados. Cotejo final por descarga directa del artículo UGM.
- `site:repositorio.unap.edu.pe "Hallasi" "2000"` — recuperación de registro y metadatos institucionales.

Accesos directos: artículo y Tablas 3–4 de Li/Wu en Nature; PDF de Li/Chen en PAGEPress; PDF de Wardihani en UGM; PDF de Wilches en Siembra; registros UNSAAC y UNAP; artículo Mohanty/PMC y registro autoral arXiv. El navegador de búsqueda produjo errores puntuales/reCAPTCHA para PMC/Nature y algunos enlaces. Se recuperaron los textos Li/Wu y sus tablas, Li/Chen y Wardihani mediante descarga directa y extracción. No se usaron ResearchGate ni resúmenes de terceros como respaldo final cuando se obtuvo el original.

## Selección y deduplicación

Siete estudios únicos incluidos, identificados por DOI o identificador del repositorio. La disponibilidad del mismo artículo en DOI, PMC y página editorial no aumenta el denominador. No se presenta un flujo PRISMA con conteos de hits porque la búsqueda fue dirigida y no se conservaron conjuntos completos de resultados exportados.

Criterios de inclusión: relación con alguna pregunta de evaluación; fuente primaria o registro institucional accesible; tarea/entorno identificables; hallazgo y limitación que permitan una decisión. Calidad de acceso: cuatro artículos con texto/tablas originales recuperados (Li/Wu, Li/Chen, Wardihani y Wilches); Mohanty con artículo/registro autoral; dos tesis con metadatos institucionales, sin fingir lectura íntegra. Estas últimas se usan con alcance de ficha y sin cuantificar métricas no definidas por el resumen.

Exclusiones del corpus cuantitativo: porcentajes hídricos y ViT del borrador no cotejados, estudios nacionales con texto completo no verificado, fuentes de fabricante, estándares y documentos metodológicos. La no inclusión de una ficha no demuestra que su resultado sea falso. Se evita completar atributos del ensayo con la afiliación de autores o el país editor.

## Antigüedad e indización/repositorio admitido

| Estudio único | Año | Reciente | Vía comprobada admitida | Numerador |
|---|---|---|---|---|
| Mohanty et al. | 2016 | No | Artículo científico conservado como antecedente histórico de cambio de dominio | No |
| Wardihani et al. | 2024 | Sí | Medio UGM verificado; índice admitido no comprobado para ISSN 2301-4156/2460-5719 | No |
| Li, Wu et al. | 2024 | Sí | Nature Portfolio / Springer Nature; artículo y tablas oficiales, registro PubMed 39730754 | Sí |
| Li, Chen et al. | 2024 | Sí | Registro ISSN 2239-6268 indica Scopus para Journal of Agricultural Engineering (Pavia) | Sí |
| Wilches Ortiz et al. | 2022 | Sí | Registro y texto del artículo en SciELO Ecuador | Sí |
| Arredondo Huarac | 2023 | Sí | Repositorio universitario UNSAAC, expresamente admitido por AGENTS.md | Sí |
| Hallasi Ambrocio | 2024 | Sí | Repositorio universitario UNAP, expresamente admitido por AGENTS.md | Sí |

Cómputo: **5 / 7 × 100 = 71,43 %**. Denominador: todos los estudios únicos citados en 2.1, incluido el histórico y el reciente sin indización admitida confirmada. No se ocultan excepciones ni se cuenta Wardihani en numerador por semejanza de nombre de revista. Se alcanza el umbral del repositorio para este corpus dirigido, con la salvedad de que AGENTS admite Springer y repositorios universitarios como vías: no se afirma que todas las fuentes estén en Scopus ni que todas sean artículos arbitrados. La selección no se amplió para inflar el porcentaje.

Evidencias de medio: https://publishers.issn.org/resource/ISSN/2239-6268 ; https://scielo.senescyt.gob.ec/scielo.php?pid=S2477-88502022000200009&script=sci_arttext ; https://www.nature.com/articles/s41598-024-82272-3 ; registros institucionales en las fichas JSON. El contenido íntegro de estas fichas permite rehacer el cálculo.

## Correcciones numéricas y territoriales comprobadas

- Wilches: Mosquera, Cundinamarca, Colombia; campo diciembre 2015–mayo 2016; publicación 2022. Ecuador corresponde al editor y no al ensayo.
- Li/Wu, Tabla 4: AP@0,5 (%) de 74,43 (YOLOv5 S) a 77,65 (propuesta S); diferencia **3,22 puntos porcentuales**; variación relativa 3,22/74,43 ×100 ≈4,33 %, no utilizada en el capítulo. Tabla 3: ablación 72,87→77,65, diferencia4,78pp, con otra base. La referencia correcta es Scientific Reports14:31046.
- Li/Chen, Tabla 5: precisión.817→.903, sensibilidad.791→.880, F1.804→.891, velocidad51→42 imágenes/s; aumentos de precisión/sensibilidad de8,6/8,9pp. Tabla3 mAP.835→.875:4pp. No intercambiar precisión90,3% con mAP87,5%.
- Wardihani: pérdida10,6%, retardo de monitoreo1,9s y de control7,1s corresponden a sus tramos y ensayos; no son especificaciones del protocolo.

## Pendientes

No se dispone de estudio USB reciente con texto completo y resultados verificables para un contraste local equivalente. Se registra como límite de acceso, sin afirmar inexistencia de investigación boliviana. Las tesis institucionales requieren lectura completa antes de reutilizar resultados más detallados. La selección actual no fundamenta todavía un comparador PID local: esa decisión corresponde al protocolo y a los fundamentos del bloque2.2.
