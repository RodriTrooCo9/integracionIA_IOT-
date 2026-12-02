# Verificación bibliográfica para la versión 2.3 corregida

Consulta del 1 de diciembre de 2026. Catálogo histórico base: 24 fuentes pertinentes (selección actual de 24 obras utilizadas, registrada en `referencias_verificadas.json`), sin completar una cuota con obras que el texto no necesita. El límite operativo es 30; cualquier fuente adicional efectivamente citada deberá conservarse aunque se exceda ese número. La cabida en cuatro páginas Arial 11 exige comprobación del documento renderizado; no se certifica desde este catálogo.

## Método y continuidad de la auditoría

Se leyó `/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/verificacion_fuentes.md` y se reutilizó la evidencia de los once registros históricos. No se repitió esa auditoría completa ni se volvió a declarar verificadas sus 93 referencias. Se consultaron páginas editoriales, documentos de fabricantes, originales de autores y repositorios institucionales. Los errores de acceso se registran sin convertirlos en inexistencia de la obra.

Cada objeto JSON contiene identificación estable, cita orientativa, referencia, URLs, evidencia y estado. Las referencias llevan metadatos comprobados o indican explícitamente el límite. Una identidad bibliográfica confirmada no significa lectura de todo el libro ni respaldo de todos los rangos numéricos. No se ejecutaron entrenamientos o experimentos ni se alteraron originales.

## Correcciones bibliográficas indispensables

1. **Li, Wu et al. (2024).** La página editorial de [Nature](https://www.nature.com/articles/s41598-024-82272-3) identifica *Scientific Reports, 14*, artículo **31046**, publicado el 28 de diciembre de 2024. El 30519 heredado es incorrecto. El autor Changyi Wang se abrevia Wang, C., no Wang, C. L. La página fue recuperada mediante resultado de búsqueda del editor; apertura directa encontró redirección de autenticación. Las conclusiones distinguen detectar hojas y medir severidad: el modelo no cuantifica esta última. No presentar 3.22 como mejora local ni confundir AP con accuracy.
2. **Espressif.** La URL oficial actual entrega [datasheet versión 5.3](https://documentation.espressif.com/esp32_datasheet_en.pdf). Portada y p. 70 —historial— indican versión 5.3, julio de 2026; p. 78, copyright 2026. El mismo historial, p. 71, confirma que existió v4.3 en julio de 2023; ello no implica que el archivo actual sea aquella versión. Se propone citar Espressif Systems (2026), versión 5.3. Si se conserva 2023/v4.3, debe aportarse la copia precisa consultada.
3. **Sensirion.** [PDF oficial](https://sensirion.com/media/documents/213E6A3B/63A5A569/Datasheet_SHT3x_DIS.pdf), diciembre de 2022, versión 7. Tablas 1–2, p. 2: SHT31, tolerancia típica ±2 % HR y ±0.2 °C entre 0–90 °C, con condiciones y curvas. Los ±1.5 % HR y ±0.1 °C de portada corresponden a SHT35. La especificación del fabricante no sustituye calibración/contraste del sensor instalado.
4. **UMSA (nuevo).** [Página primaria](https://riiarn.umsa.bo/index.php/RIIARn/article/view/259) consultada: Iber Rolando Vargas Saravia y Luis Fernando Machicao Terrazas; publicado 01/05/2023, volumen 10(1), DOI 10.53287/pqyj8962ae54v. Se recuperaron autoría, DOI y resumen. Después se consultó el registro DOI de Crossref, que confirma páginas **44–54**, volumen 10(1). Se añadió esa paginación como metadato registrado, sin afirmar cotejo del PDF. Crossref fecha 30/04/2023 frente a 01/05/2023 del editor; el año coincide. El intento de descarga local devolvió certificado expirado; otros intentos del visor PDF y DOI tuvieron timeout. No se calculó checksum del original ni se afirma descarga.
5. **INIAF.** [Listado departamental](https://lapaz.iniaf.gob.bo/lista/) recuperado a través de indexación institucional: hay ofertas Huaycha/Marcela, además de otras variedades. Solo respalda existencia de oferta registrada, no ranking «las dos más comunes», adaptación específica, rendimiento, necesidades fisiológicas o cultivar elegido para la tesis. Se usa s. f. y fecha de recuperación para recurso dinámico.
6. **Ley 164.** En un catálogo que ya no cita otra obra del mismo autor corporativo y año, la cita será (Estado Plurinacional de Bolivia, 2011), sin b. Si la versión final también cita Ley 144 u otra obra 2011, reasignar a/b de forma consistente por orden bibliográfico, no heredar el sufijo de una lista distinta.

## Normativa: existencia, contenido y aplicabilidad comprobados

No queda todo el marco legal «por verificar»: se identificaron los textos y artículos siguientes. Se distingue su publicación/contenido del examen de vigencia integral, reformas, reglamentaciones y obligaciones concretas de una instalación todavía no delimitada. El informe no constituye dictamen de cumplimiento legal.

| Norma y fuente oficial | Contenido primario cotejado | Relación defendible con la tesis | Límite de vigencia/aplicación |
|---|---|---|---|
| [CPE, 2009, Gaceta](https://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/154183) | Art. 103.I–III: investigación, TIC e innovación; art. 407.1 y 4: seguridad alimentaria y protección agropecuaria frente a adversidades | Sustenta interés público de investigar tecnología agrícola | No ordena adoptar PID/IA ni acredita aprobación de este ensayo. No se auditó una versión consolidada de todas las reformas |
| [Ley 164, 08/08/2011, texto SEA](https://www.sea.gob.bo/digesto/CompendioII/H/49_L_164.pdf) y [registro Gaceta](https://gacetaoficialdebolivia.gob.bo/normas/view/139394) | Art. 72.III.4, p. 29 del PDF: desarrollo de aplicaciones TIC productivas; art. 56, p. 24: comunicaciones en redes públicas/proveedores | Contextualiza aplicación productiva de TIC y obliga a delimitar usuarios/servicios antes de trasladar obligaciones | LAN o MQTT no convierte por sí solo el prototipo en operador de red pública. No se certificó consolidación de reformas ni obligación de licencia específica |
| [Ley 1333, 27/04/1992, Gaceta](https://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/21921) | Arts. 1, 36–39 y 43: ambiente, agua, vertidos y conservación del suelo | Orienta manejo responsable de agua, residuos y suelo si existe ensayo material | No prueba ahorro de agua y no determina por sí sola el trámite aplicable. La institucionalidad del texto original no debe copiarse como organigrama actual |
| [Ley 830, 06/09/2016, Gaceta](https://gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/153936) | Arts. 1, 3, 8 y 11.I: marco sanitario, ámbito nacional, autoridad SENASAG y sanidad vegetal | Marco directo para prevención de plagas y uso de insumos; distingue alerta técnica y decisión fitosanitaria competente | No convierte clasificación visual en diagnóstico oficial ni acredita autorización para insumos. Consolidación y tasas actuales no auditadas |

SENASAG mantiene [publicación institucional de la Ley 830](https://www.senasag.gob.bo/index.php/normativas-y-resoluciones/ley-830) y documentación administrativa de 2025 la cita como base. Esto apoya presencia institucional de la norma, sin demostrar que cada inciso/tasa del texto de 2016 siga inalterado. No se añaden leyes/normas genéricas para engrosar la tabla. MQTT es especificación técnica OASIS; no se presenta como obligación legal boliviana.

## Búsqueda acotada de antecedentes bolivianos y altitud

Objetivo: examinar la afirmación de ausencia de estudios bolivianos de papa, plagas, altura, invernadero e integración IoT–PID–IA. Alcance: búsquedas web en dominios institucionales UMSS, UMSA, PROINPA y resultados institucionales conexos; consulta del informe previo. No es revisión sistemática exhaustiva de todas las tesis bolivianas y no demuestra ausencia universal.

Consultas ejecutadas:

- `site.proinpa.org papa plagas altura invernadero`
- `site.repositorio.umsa.bo papa invernadero plagas altiplano`
- `site.ddigital.umss.edu.bo papa invernadero IoT PID`
- `site.repositorio.umsa.bo papa invernadero IoT PID inteligencia artificial`
- `site.proinpa.org "papa" "altitud" "plagas"`
- `site.repositorio.umsa.bo "papa" "invernadero" "inteligencia"`
- `site.ddigital.umss.edu.bo "INVERNADERO" "PID"`
- `site.proinpa.org "tizón" "Colomi"`

Resultados relevantes y límites:

| Antecedente | Evidencia y alcance | Consecuencia |
|---|---|---|
| Vargas Saravia y Machicao Terrazas, 2023, UMSA | Página editorial primaria: MIPapa con ArcGIS Survey123 y Web AppBuilder, fotografías/geolocalización, observaciones de campo de gorgojo/polilla y alcance altiplano | Contraejemplo directo a «no hay estudios tecnológicos sobre plagas de papa en altura». No acredita sistema IoT–PID–IA en un invernadero ni rendimiento de diagnóstico de visión |
| [Telemetría de papa en Pairumani, Pucarani, gestión 2025, UPEA](https://repositorio.upea.bo/jspui/handle/123456789/2243) | Resultado institucional indexado describe estudio de telemetría/hardware abierto y validación de prototipo; apertura devolvió 502 | Otro antecedente local relevante. No completar autoría/métricas/altitud/fecha editorial sin recuperar registro íntegro; no incorporado aún al catálogo base |
| Mamani Rivas, registro UMSS 25048, 2021 | Informe previo cotejó resumen de automatización de invernadero de tomate con PID/SIMATIC; PDF restringido | Existe antecedente boliviano de control PID en invernadero. No afirmar costo ni superioridad, no equivale a papa/visión/localización en altura |
| Cruz Huanca, registro UMSS 34974, 2022 | Informe previo cotejó aeroponía vertical y gestión IoT; PDF restringido | Existe antecedente boliviano IoT; falta para atribuir PID/IA, métricas o condiciones altoandinas |
| Donaire Eguívar y Garcia, 2006 | Informe previo cotejó artículo original Acta Nova 3(3), 564–577, tizón de papa en Candelaria/Colomi, afiliación PROINPA | Contraejemplo a ausencia de investigación fitosanitaria de papa en Bolivia; no evaluación del módulo de esta tesis |
| [PROINPA, síntesis de investigaciones de tubérculos andinos 1993–2003](https://www.proinpa.org/web/pdf/Raices%20y%20Tuberculos%20andinos/Tuberculos%20andinos/Conservacion%20y%20uso%20de%20la%20biodiversidad%20de%20raices%20y%20tuberculos%20andinos%20Una%20decada%20de%20investigacion%20para%20el%20desarrollo%201993%202003.pdf) | Texto institucional indexado, p. impresa 40/PDF49 aproximadamente, describe zona alta de Candelaria 3650–4100 m y procesos de semilla/presión sanitaria | Hay documentación agronómica explícita de altura. No usar como ensayo IoT ni como climatología del recinto actual. Paginación exacta por revisar si se cita |

Formulación defendible: «En la búsqueda acotada de repositorios y fuentes institucionales consultados no se identificó una evaluación de la integración IoT–PID–visión, con comparación trazable y unidades independientes, en el módulo/localidad que delimita este estudio. Sí se identificaron antecedentes bolivianos de TIC fitosanitarias, telemetría, control de invernaderos y manejo de papa en altura». El vacío debe precisar componentes, unidad, comparación y contexto; no afirmar primacía nacional.

La existencia de registros GPS en MIPapa se refiere a geolocalización de observaciones: una coordenada no valida por sí misma altitud, presión, recinto de la tesis ni exposición climática.

## Decisiones sobre el catálogo

El catálogo base incluye 24 obras; la selección se ajusta al texto final. No incluye Chen/Guestrin, Lundberg/Lee o Brier para llenar espacio, pues se omitirá el módulo XGBoost/SHAP no indispensable. Tampoco se agregaron automáticamente los dos registros UMSS, Donaire, UPEA o la síntesis PROINPA: se incorporarán si el capítulo los analiza/cita y se preservarán sus límites de acceso.

No incluir los cinco títulos institucionales no identificados del informe anterior: CIPCA 2022, INIAF 2023, MDPyEP 2022, MDRyT 2023 y SENASAG 2022. Un recurso alternativo no confirma retrospectivamente un título inventariado como pendiente. Las estadísticas INE, si vuelven al cuerpo, requieren los dos cuadros identificados y su cita específica, no restaurar un genérico INE2023.

Pendientes de cierre: cotejar todas las citas del borrador I/II con estos IDs, añadir fuentes realmente nuevas, cotejar paginación UMSA del registro DOI con el PDF si se recupera, comprobar que las referencias completas caben en cuatro páginas legibles y revisar orden/sufijos de autores corporativos. Ninguna de estas tareas debe resolverse eliminando citas necesarias o atribuyendo contenido no leído.

## Actualización de metadatos DOI

Consulta directa a [Crossref UMSA](https://api.crossref.org/works/10.53287/pqyj8962ae54v) recuperada: páginas 44–54, volumen 10, número 1, fecha 30/04/2023. También se recuperó [Crossref Li/Wu](https://api.crossref.org/works/10.1038/s41598-024-82272-3): artículo 31046, volumen 14, fecha 28/12/2024. Registro DOI y PDF son niveles distintos de comprobación; no se declara acceso al PDF UMSA.

## Cierre de la selección utilizada en esta copia

La lista final contiene 24 obras efectivamente citadas. Se incorporaron Wardihani et al. (2024) y Hurlbert (1984); Ogata y Kroschel del catálogo inicial no se utilizaron. La revisión conserva los límites de acceso de cada registro; no declara lectura íntegra de libros ni del PDF UMSA. Las cuatro páginas bibliográficas se comprobaron en el documento renderizado, sin reducir Arial 11/interlineado 1,5 de las entradas.

- [Wardihani et al., editorial UGM](https://journal.ugm.ac.id/v3/JNTETI/article/view/8564): volumen 13(1), 38–43; DOI 10.22146/jnteti.v13i1.8564. Los indicadores de red corresponden al estudio publicado, no al invernadero propuesto.
- [Hurlbert, editorial ESA/Wiley](https://esajournals.onlinelibrary.wiley.com/doi/10.2307/1942661): Stuart H. Hurlbert, 1984, *Ecological Monographs, 54*(2), 187–211, DOI 10.2307/1942661. Se utiliza para dependencia y seudorreplicación, no como fuente de resultados del prototipo.
- [Li et al., texto primario PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11681068/): arquitectura y reducción de parámetros/cómputo analizadas en el antecedente; no prueban YOLO26n local ni delimitación de lesiones incipientes.
- [Huang et al., MDPI](https://www.mdpi.com/2079-9292/13/11/2083), [Mohanty et al., Frontiers](https://doi.org/10.3389/fpls.2016.01419) y [Singh et al., original de autores](https://arxiv.org/abs/1911.10317): resultados descritos con tarea, contexto y límites de transferencia; no se confunden accuracy, mAP, desempeño de comunicación y error térmico.

Las cinco identidades institucionales históricas no confirmadas siguen sin restituirse como referencias auténticas. Este cierre de la copia 2.3 no transforma automáticamente los 11 registros de la propuesta histórica ni acredita sus 93 referencias. La trazabilidad histórica permanece en los informes de auditoría.
