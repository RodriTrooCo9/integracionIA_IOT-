# Revisión independiente del Capítulo III

Fecha: 4 de diciembre de 2026. Objeto: `docs/capitulo-3/03-diseno-metodologico.md`, cotejado con el plan, AGENTS, el inventario de evidencias, las definiciones del Capítulo II y el checklist de la habilidad. Esta revisión no modifica el documento maestro y no repite pruebas. La maquetación DOCX/PDF estaba en proceso; los controles visuales y el conteo de páginas quedan pendientes de inspección del renderizado.

## Dictamen de texto

El borrador es coherente como **protocolo condicionado**, con tres objetivos cubiertos y una separación consistente entre implementación, demostración y ensayo local. No acredita una investigación física concluida y lo declara. La principal limitación sustantiva es la falta de perfil/aprobación, sitio, campaña, comparador y referencia visual local; no puede resolverse mediante redacción ni simularse como evidencia. Los puntos siguientes requieren ajuste editorial o comprobación de integración antes de la entrega.

## Hallazgos accionables

| Prioridad | Ubicación | Hallazgo | Acción concreta |
| --- | --- | --- | --- |
| Alta: integración | Tablas 15 y apartado 3.7, líneas 249–251 y 352 | Skogestad (2003) y NIST (s. f.) están citados, pero no figuran en el inventario de fuentes verificadas disponible al revisar. El maestro tampoco incluye un listado de referencias. | Incorporar sus registros y comprobación primaria al inventario y confirmar que el DOCX/PDF incluya las seis entradas citadas. Si se reutiliza la bibliografía de Capítulo II, verificar la transferencia y no dar por comprobada una referencia solo porque ya aparecía allí. |
| Alta: integración | Figuras 6, 7 y 8; líneas 124–125, 262–263, 343–344 | En el maestro hay títulos y llamadas, pero no vínculo ni imagen incrustada. Los tres archivos de figuras existen en el directorio de activos. | Comprobar que el generador inserte las imágenes correctas bajo cada título, con resolución y legibilidad suficientes. Si el Markdown se entregará como documento autónomo, incorporar sus vínculos; no dejar figuras vacías. |
| Media: coherencia | 3.5.1 y definición de completitud del Capítulo II | El Capítulo II menciona frecuencia y «tiempo evaluable» para el denominador; el Capítulo III utiliza ventana prevista y prohíbe reducirla por interrupciones. La definición del Capítulo III evita ocultar fallos, pero no es literalmente idéntica a esa formulación anterior. | Registrar una aclaración de continuidad: «tiempo previsto elegible, fijado antes del ensayo», distinto de duración efectivamente observada. Anotar la dependencia de armonización del Capítulo II sin modificarlo en esta tarea. Mantener Nₑ inalterado ante pérdidas. |
| Media: cálculo | Tabla 14 (C, K) y Tabla 15 (Eₜ) | La regla de denominador nulo está explícita para visión; no lo está con igual precisión para Nₑ, Dₚ y Dᵥ. Una ventana sin intervalos válidos no debe producir Eₜ = 0. | Añadir una regla común: si Nₑ, Dₚ o Dᵥ es cero, el indicador correspondiente será no estimable y se mostrará su denominador y motivo. La ausencia de lecturas dentro de una ventana programada con Nₑ positivo sí produce completitud cero; no confundir ambas situaciones. |
| Media: estilo | 3.2 y tablas 9–10 | SSR, PWM, CPU y MQTT aparecen sin desarrollo al primer uso; AP y mAP también necesitan desarrollo antes de su interpretación. | Definir las siglas científicas y técnicas al primer uso; conservar nombres comerciales y códigos de modelo. Desarrollar AP/mAP como precisión promedio/media de precisiones promedio, distinguiendo la métrica de precisión puntual. |
| Baja: precisión | 3.6.2, línea 318 | «Todas las variantes… permanecerán en el conjunto de entrenamiento al que pertenezca su original» puede leerse como si todo original perteneciera a entrenamiento. | Precisar: aumentar solo entrenamiento; las variantes conservarán el grupo de su original y no pasarán a validación/prueba. Si se evalúa aumento en inferencia, definirlo por separado. |
| Media: formato | Líneas 254 y 280 | Permanecen marcadores `[ECUACIÓN: …]`, no ecuaciones finales. | Confirmar conversión a ecuaciones legibles en DOCX/PDF y eliminación del marcador. Las variables están definidas en el texto; conservar esas definiciones. |

Las tablas propias carecen de nota/fuente en el maestro. **No se considera incumplimiento:** el manual institucional §2.6 dispone que una tabla de elaboración propia no lleva nota ni fuente; su regla prevalece sobre el checklist APA genérico de la habilidad. Las figuras originales tampoco requieren aclaración de fuente según §2.7. Esta excepción debe constar en el informe de auditoría.

## Parámetros, unidades y denominadores

- **Completitud:** fórmula y unidad correctas. Cada oportunidad admite como máximo una lectura válida; no se cuentan duplicados ni se reduce el calendario por fallos. Falta únicamente explicitar el caso Nₑ = 0 y cerrar calendario/tolerancia con evidencia futura.
- **Cobertura:** Dᵥ/Dₚ es distinto del conteo de registros; la unión de intervalos evita solapamientos. Se deja correctamente pendiente la separación máxima admisible. No se debe utilizar el último dato para cubrir todo un vacío.
- **Error térmico:** IAEᵥ tiene unidad °C·s y Eₜ = IAEᵥ/Dᵥ queda en °C. Numerador y denominador consideran los mismos intervalos; es coherente. La aproximación trapezoidal del error absoluto se describe como aproximación, no como integral exacta de una trayectoria desconocida. La cobertura debe acompañar cada comparación.
- **Permanencia y recuperación:** los límites, la reconstrucción entre lecturas y la banda de recuperación se dejan pendientes; no se sustituyen por consignas por defecto. Son indicadores condicionales, no criterios ya aprobados.
- **Visión:** precisión y sensibilidad utilizan denominadores correctos; reglas de duplicación y coincidencia evitan inflar verdaderos positivos. Se exige separar clasificación/detección. No se propone mAP sin protocolo. La regla de denominador nulo es correcta.
- **Oportunidad:** A−O+ y A−O− delimitan el desfase frente a una aparición intervalada. La latencia captura–alerta se mantiene separada. Falta de observación negativa o casos elegibles limita la estimabilidad, como corresponde.
- **Replicación:** las lecturas no se tratan como réplicas. El nivel módulo-periodo y la dependencia entre plantas quedan bien descritos. No se inventan tamaños muestrales ni pruebas inferenciales.

## Vacíos correctamente señalados

Se localizaron marcadores específicos para sitio y autorización, croquis y fotografías, fechas, inventario físico y seguridad, entorno definitivo, conjunto visual y patrones instrumentales, responsables, manejo de referencia y ventanas, contexto medible, población/plantas, referencia metrológica, calendario/tolerancias, consigna/intervalo térmico y anotadores. Los siguientes puntos también están expresados como pendientes o condiciones: clases definitivas, tarea visual, pesos, particiones, umbrales, criterio de utilidad temprana, replicación y futura ampliación inferencial.

La inexistencia de aprobación documentada y la falta de perfil separado se expresan como limitaciones. La búsqueda local no permite afirmar que nunca existió perfil fuera del repositorio; conviene mantener esa distinción. La base con ocho registros demostrativos no se utiliza como campaña real. La auditoría de pruebas acredita únicamente software con sustitutos, sin convertirlo en funcionamiento físico.

## Afirmaciones y fuentes

Las afirmaciones sobre hardware, periodos configurados, dependencias y disponibilidad de datos corresponden al cotejo documentado en el inventario. No se presentan como resultados publicados ni se inventa un autor bibliográfico para el código. Las asignaciones operativas nuevas se declaran propuestas del protocolo. Las citas a Hevner, Runeson y Höst, JCGM y Padilla cuentan con registros de fuente primaria en el inventario. Skogestad y NIST requieren cerrar su registro y su inclusión bibliográfica final.

La propuesta de enfoque cuantitativo, finalidad aplicada y alcance descriptivo/exploratorio se justifica mediante la naturaleza de las observaciones. No se atribuyen esas decisiones a una aprobación ausente. No aparecen cifras productivas, valores p, precisión del modelo o resultados físicos sin evidencia. No se identificaron resultados concluyentes anticipados del Capítulo IV.

## Checklist completo

| Control de la habilidad | Estado en esta revisión |
| --- | --- |
| Extensión renderizada 25–30 páginas | Pendiente: requiere PDF final; no se infiere a partir de palabras. |
| A: estructura 3.1–3.7 y 3.4.1–3.4.5 | Conforme. |
| A: expansión del perfil sin contradecir aprobación | No verificable; perfil/aprobación no disponibles y limitación declarada. |
| A: tiempos verbales según evidencia | Conforme: ejecución de revisión frente a protocolo futuro. |
| B: todos los objetivos con parámetros | Conforme provisionalmente: OE1–OE3 cubiertos en 3.5 y Tabla 17. |
| B: variables/hipótesis/definiciones coincidentes | Conforme en alcance provisional; aclarar denominador respecto al Capítulo II. No se inventa hipótesis aprobada. |
| B: ausencia de resultados/discusión anticipados | Conforme. |
| C: versiones, hardware, pruebas y datos verificados | Conforme al inventario; distinguir declaración/instalación y resolver entorno antes de campaña. |
| C: ausencia de cifras inventadas | Conforme. Las cifras de configuración se identifican como tales. |
| C: faltantes explícitos e informe | Marcados en texto; confirmar que informe de brechas final los consolide. |
| C: imágenes existentes o pendientes | Archivos existentes; inserción final pendiente de comprobar. |
| D: fechas y espacio concretos | Pendientes reales, marcados; no puede darse por cumplido el dato. |
| D: clasificación de materiales | Conforme. |
| D: investigación frente a ingeniería y fases | Conforme: DSR propuesta, no atribución histórica; Tabla 11. |
| D: enfoque/finalidad/alcance/diseño | Conforme como propuesta condicionada. |
| D: inclusión/exclusión observables | Conforme; las exclusiones no son mera negación y preservan registros originales. |
| D: población, unidades, muestreo y límites | Conforme como protocolo; N/n futuros no acreditados. Cinco criterios propios declarados, sin atribución falsa. |
| D: técnicas/instrumentos y calidad/ética | Conforme; no aplica psicometría indebidamente a sensores. Calibración pendiente. |
| D: operacionalización | Conforme en Tablas 14–16, con criterios pendientes justificados. Añadir denominadores nulos. |
| D: procesamiento completo | Conforme; conservación, sincronización, depuración, métricas y salidas. |
| D: análisis estadístico | Adaptación justificada y descriptiva; no procede exigir H₀/H₁ ni alfa artificiales sin diseño. |
| E: citas y referencias | Pendiente de integración bibliográfica; resolver Skogestad/NIST. |
| E: tablas | Números, títulos y llamadas presentes; nota dispensada para elaboración propia por manual USB. Filetes y legibilidad pendientes del renderizado. |
| E: figuras | Números, títulos y llamadas presentes; comprobar imagen insertada. Fuente dispensada para elaboración propia por manual USB. |
| E: ecuaciones | Variables y unidades definidas; convertir marcadores en documento final. |

## Comprobación de rutas y código en prosa

Búsqueda del maestro por `.sh`, `docs/`, `server/`, `firmware/`, `scripts/`, extensiones de código y `/home/`: **ninguna coincidencia**. El cuerpo no presenta instrucciones de terminal ni nombres de archivos del desarrollo como sustituto de la explicación académica. Los identificadores de modelos y paquetes son materiales pertinentes, no rutas de trabajo.

La revisión textual queda completada. La aceptación de la entrega exige todavía verificar el PDF/DOCX, el listado bibliográfico, las ecuaciones y las imágenes finales; la factibilidad del ensayo sigue condicionada por las brechas expresamente declaradas.

## Cierre definitivo y revisión visual de páginas 1–13

Se inspeccionó el renderizado definitivo en `/tmp/cap3-qa/`, abriendo individualmente las trece imágenes nativas `p-01.png` a `p-13.png` mediante el visor. Este registro sustituye el cierre visual previo. El documento final tiene **27 páginas de contenido del capítulo y 1 página de referencias**, según el conteo y revisión de cierre del agente principal: **28 páginas totales**. Las páginas 14–28 fueron inspeccionadas por el agente principal; esta revisión independiente no afirma haber abierto esas páginas.

| Páginas | Elementos inspeccionados | Resultado visual definitivo |
| --- | --- | --- |
| 1–2 | Título, prosa, delimitación e inicio de materiales | Texto legible, títulos acompañados de contenido, sin superposiciones ni cortes. |
| 3 | Tabla 9 | Tabla completa; ancho ajustado a la caja de texto, número íntegramente en negrita y filas legibles. |
| 4–5 | Tabla 10 y continuación | Ancho ajustado, número completo en negrita; encabezados repetidos en la continuación. Sin filas cortadas ni colisiones. |
| 6–7 | Metodología y Tabla 11 | Tabla íntegra, alineada con la caja de prosa y con encabezados legibles. |
| 8–9 | Protocolo y llamada a Figura 6 | Texto continuo y legible. En página 9 queda espacio inferior amplio por el traslado del bloque gráfico; observación de composición menor, sin pérdida de contenido. |
| 10 | Figura 6 e inicio 3.4 | Figura insertada, seis nodos y flechas legibles; número y título unidos al gráfico. Sin cortes ni superposiciones. |
| 11–13 | Tipo de estudio, criterios y población/muestra | Jerarquía tipográfica legible y prosa continua. La Tabla 12 queda después de este tramo y pertenece a la revisión del agente principal. |

No se identificaron defectos visuales bloqueantes en estas trece páginas. La corrección del ancho de tabla a 14,92 cm evita la extensión lateral observada en las versiones preliminares. Los números de tabla y figura se presentan completos en negrita. Las tablas mantienen filetes horizontales sin sombreado y un tamaño de texto legible. Los marcadores de evidencia pendiente permanecen visibles como parte del protocolo.

El cotejo adicional del maestro y el inventario confirmó incorporación de Skogestad/NIST (seis registros bibliográficos), enlaces de las tres figuras, regla general para denominadores o duración evaluable cero y aumentos exclusivos de entrenamiento. El agente principal confirmó en el documento definitivo diez tablas, tres imágenes y dos ecuaciones nativas, y revisó la página final de referencias. La extensión de contenido cumple el rango solicitado de 25–30 páginas.

Los hallazgos iniciales se conservan como historial del borrador. Las observaciones editoriales e integración se cerraron mediante las correcciones y la revisión final descritas; las brechas empíricas sobre sitio, periodo, instrumentos y campaña siguen expresamente abiertas. Su marcado correcto permite entregar un protocolo transparente y no acredita que se haya ejecutado el ensayo físico.


## Revisión complementaria del documento definitivo

El agente principal abrió individualmente las páginas 14–28 del render definitivo. Se comprobó continuidad de tablas 12–18, encabezados repetidos, fórmulas Eₜ y precisión/sensibilidad nativas, Figuras 7–8 y cierre de 3.7. No se observaron textos cortados ni elementos solapados. Se corrigió un marcador de ecuación que había quedado como texto y se aplicó negrita a todos los números de elementos. La bibliografía de la página28 fue revisada otra vez tras ajustar cursivas de revistas/volúmenes; el texto de las páginas 1–27 se mantuvo idéntico, cotejado con extracción del PDF. Resultado: 27 páginas de capítulo y 1 de referencias. Todos los hallazgos editoriales accionables quedaron corregidos; las brechas de evidencia siguen abiertas en el informe correspondiente.
