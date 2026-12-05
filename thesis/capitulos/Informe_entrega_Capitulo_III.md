# Informe de entrega — Capítulo III

Fecha: 4 de diciembre de 2026. Versión para revisión académica: protocolo con brechas declaradas.

## Documento y extensión real

El PDF tiene **27 páginas de contenido**, desde el título del Capítulo III hasta el cierre de 3.7, y **1 página de referencias**: **28 páginas físicas**. Cumple 25–30 sin portada, preliminares ni relleno. Contiene 10 tablas (9–18), 3 diagramas propios (6–8), 2 objetos matemáticos nativos y 6 fuentes metodológicas/técnicas únicas. Word editable y PDF comparten contenido. Las imágenes del render se inspeccionaron página por página; ecuaciones y bibliografía tuvieron revisión específica. La validación se conserva en docs/capitulo-3/validacion-render-capitulo-3.json.

## Continuidad y alcance

Se conservaron los tres objetivos del Capítulo I en la matriz de trazabilidad y se desarrollaron 10 dimensiones operativas. Se mantiene el orden OE1–OE3. La cobertura 100% es documental, no evidencia de objetivos empíricamente logrados. El título oficial se conserva sin modificación:

PROTOTIPO DE SISTEMA INTEGRADO IOT–PID–INTELIGENCIA ARTIFICIAL PARA LA REGULACIÓN MICROCLIMÁTICA Y DETECCIÓN TEMPRANA DE PLAGAS EN EL CULTIVO DE PAPA BAJO INVERNADERO

No se encontró perfil aprobado y el usuario confirmó que ninguna versión del Capítulo I tiene aprobación documentada. La referencia utilizada es provisional. Los siete archivos de capítulos I/II protegidos conservan sus hashes SHA-256; no se alteraron. No se modificó código ni se ejecutaron ensayos físicos.

## Evidencia comprobada

La implementación y configuración se describen como tales. Las pruebas aisladas seleccionadas registraron 32 aprobadas, 1 omitida por ausencia de g++ y 1162 advertencias. El inventario documenta comando, entorno y alcance: sustitutos de servicios, sin broker real ni prueba física. El entorno instalado difiere de los manifiestos. La base local contiene 8 ensayos de demostración y no aporta series locales de sensores, control, detecciones o alertas. No hay pesos entrenados ni conjunto accesible acreditado. Los resultados de simulación se conservaron separados de la evaluación local propuesta.

## Decisiones metodológicas

3.6 se incluye porque se procesarán series, imágenes y eventos. 3.7 se adapta al análisis descriptivo/exploratorio del módulo: las lecturas consecutivas no son réplicas independientes. No se inventan hipótesis, alfa, tamaño de muestra o pruebas inferenciales. Eₜ se normaliza por los mismos intervalos válidos utilizados para integrar el error; los huecos se conservan. Completitud y cobertura tienen denominadores previstos explícitos. Se separan identificación, latencia y oportunidad local; esta última es no estimable sin casos y referencia independiente.

La aclaración del denominador de completitud frente al término «tiempo evaluable» del Capítulo II queda pendiente de confirmación académica, sin editarlo. Consigna, intervalo agronómico, comparador, ventanas, perturbación y calibraciones siguen pendientes. No se han atribuido al cultivo mejoras de productividad, ahorro o prevención de plagas.

## Formato institucional y provisionales

Manual USB prioritario: márgenes de 2,54 cm y 1 cm de encuadernación, Arial 12/11, interlineado de 1,5, folio arriba a la derecha y tablas sobrias de 14,92 cm con encabezados repetidos. A4 y 6 pt de espaciado posterior se conservan de la referencia editable por vacío del manual. Numeración decimal por esquema y decisión expresa del usuario. Tablas y figuras propias sin Fuente ni Nota rutinaria, según §§2.6–2.7, pese al checklist genérico. El documento marca [APA 7 genérico, pendiente de confirmar con el manual] en las referencias: plantillas, orden alfabético intragrupo, énfasis bibliográfico y sangría francesa 1,25 cm.

## Archivos de control y pendientes

- docs/capitulo-3/inventario-evidencias.md: inventario, versiones, prueba y límites.
- docs/capitulo-3/matriz-trazabilidad.md y .csv: objetivos, 10 dimensiones e instrumentos.
- docs/capitulo-3/trazabilidad-evidencia-proyecto.md: soporte de 3.1–3.7 con rutas.
- docs/capitulo-3/informe-brechas.md: 15 marcadores literales y decisiones adicionales.
- docs/capitulo-3/auditoria-checklist-jurado.md: los 25 controles con estados reales; perfil, sitio/fechas y criterios empíricos permanecen abiertos.
- docs/capitulo-3/revision-independiente.md: revisión textual y visual complementaria.
- docs/capitulo-3/fuentes-diseno.json y fuentes-metricas.json: fuentes primarias y alcance de verificación.

## Integración

El capítulo independiente empieza en 1. Al insertarlo en la tesis, continuar folios, fusionar referencias sin duplicarlas y actualizar índices generales y especiales. La numeración 9–18 y 6–8 continúa el Capítulo II revisado; deberá cotejarse con la versión definitiva del Capítulo I, cuya numeración de tablas difiere entre borradores. Los campos SEQ/TC conservan los rótulos y permiten regenerar índices. Tras integrar, volver a renderizar para verificar el total de hojas y el índice. No copiar al cuerpo las rutas de los informes de auditoría.

El paquete no equivale a aprobación del tutor ni a demostración física. Permite revisar un diseño completo y reconocer qué evidencia falta antes de ejecutarlo.
