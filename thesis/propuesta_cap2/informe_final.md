# Actualización documental del capítulo II

**Fecha:** 1 de diciembre de 2026. Se revisaron los once registros inicialmente marcados POR CONFIRMAR y sus pendientes relacionados. Este informe sustituye el cierre anterior del 16/11/2026: no ratifica sus declaraciones generales de aprobación, originalidad, vigencia normativa o verificación íntegra de todas las fuentes.

## Resultado bibliográfico

- Se identificaron cinco trabajos académicos: Aguilar Polit, Cruz Huanca, Mamani Rivas, Donaire Eguívar y Garcia, y Perez Rojas y Cortes. El acceso es parcial en UISEK y restringido para los dos PDF UMSS; esos límites permanecen visibles junto a las afirmaciones.
- El registro estadístico genérico INE (2023) se sustituyó explícitamente por dos cuadros oficiales de producción y superficie. Los datos conservan año agrícola, marca preliminar, unidad, hoja, celda, enlace y hash; no se mezclan intervalos de diferentes publicaciones.
- Cinco títulos exactos siguen **POR CONFIRMAR**: CIPCA (2022), INIAF (2023), Ministerio de Desarrollo Productivo y Economía Plural (2022), MDRyT/OAP (2023) y SENASAG (2022). Sus entradas heredadas permanecen señaladas y no respaldan el cuerpo.
- La bibliografía actual tiene **93 entradas**, por desdoblar una referencia INE en dos. No significa 93 fuentes verificadas. Los registros ajenos al alcance conservan su estado histórico sin nueva certificación.

La evidencia, búsquedas, enlaces y metadatos comprobables se encuentran en [verificacion_fuentes.md](verificacion_fuentes.md). Los abiertos se reúnen en [pendientes.md](pendientes.md).

## Cambios en la propuesta

- UISEK: corregido el handle 5412, que correspondía a otro tema, por el 5442 de Aguilar Polit. El ahorro de 32,7 % se identifica como declaración del resumen disponible; no se recalcula ni se interpreta como producción de tubérculos.
- UMSS: incorporados los registros específicos 34974 y 25048; se suprimen costos, métricas y ausencias de IA/PID que el resumen institucional no demuestra. Se distingue fecha del registro de año de portada no comprobado.
- La Salle: corregido 2018 a 2007 y autoría conforme al registro/portada; el antecedente se limita a simulación P/PI/PID y no a validación física o superioridad numérica no reportada.
- Acta Nova: paginación corregida a 564–577, con artículo y PDF primarios identificados.
- INE: sustituidos los intervalos incompatibles de producción y superficie por valores de los mismos cuadros y periodos; sin atribuir causas locales no comprobadas.
- SENASAG: retirados los umbrales de polilla sin documento recuperado. El criterio del 5 % no se certifica como UDE universal; se ajusta también la Figura 1 y su generador para eliminar ese rótulo.
- Correcciones relacionadas: autores y número 23887 de Mac; Precision de Li, Chen según tabla 5 del PDF; Boeckl et al. (2019) como autores de NISTIR 8228; año 2025 de Arias Barragán; páginas de Wardihani; título e iniciales de Wilches Ortiz. El enlace primario ROHM y el cotejo primario de Ziegler/Nichols quedan abiertos.

Se sincronizaron capítulo principal, bibliografía y borradores de secciones; las auditorías iniciales se conservan identificadas como históricas.

## Archivos y comprobación

| Soporte | Resultado de esta actualización |
| --- | --- |
| [Propuesta Markdown](capitulo_02_marco_teorico_PROPUESTA.md) | Texto y referencias actualizados; bibliografía idéntica a [referencias_cap2.md](referencias_cap2.md). |
| [Propuesta Word del capítulo II](capitulo_02_marco_teorico_PROPUESTA.docx) | Recompilada desde el Markdown; render de comprobación: 35 páginas. |
| [Propuesta Word unificada](TG-I_Tesis_alvaro_rodrigo_PROPUESTA_UNIFICADA.docx) | Reensamblada con el capítulo actualizado; render de comprobación: 65 páginas. |
| [Evidencia conservada](evidencia_fuentes/manifest.json) | Descargas institucionales, extracción de celdas y SHA-256; los enlaces originales constan en el manifiesto. |
| Borrador original | Comprobado con `_baseline_borrador.sha256`; no modificado. |

La comprobación visual incluye vista general de las páginas y detalle de pasajes modificados. Se conservó el formato previo de la propuesta; **no se certifica cumplimiento integral de APA/USB**. Los índices/preliminares de la copia unificada y la conversión de algunas fórmulas por el compilador siguen necesitando revisión de maquetación. No se resolvieron en este encargo ni se confunden con evidencia bibliográfica.

Una revisión independiente comprobó las 93 entradas, la sincronización de bibliografía y las ocho celdas INE; detectó tres frases residuales en secciones parciales, corregidas en esta actualización. La revisión no reaudita todas las fuentes ni los experimentos.

## Instrucciones APA para usos posteriores

Se creó la skill local `aplicar-apa7-usb`, vinculada desde `agents.md` y excluida de Git. Su referencia mantenida es [guia_apa7_usb.md](../revision/guia_apa7_usb.md), derivada de la lectura de las 37 páginas de la guía institucional Canva. Distingue parámetros USB, APA oficial, reglas no especificadas y doce discrepancias. La skill y la referencia también se incorporaron al worktree de este chat para mantener disponibles estas instrucciones.

La creación de la skill no cambia automáticamente los estilos de los Word existentes ni resuelve decisiones académicas pendientes. El trabajo conserva la modalidad de tesis de investigación indicada por el autor. No se crearon commits ni se publicaron documentos.
