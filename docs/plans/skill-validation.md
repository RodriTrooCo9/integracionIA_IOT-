# Validación de las skills de diseño

Fecha local: 24 de noviembre de 2026. Alcance: documentación y contratos de salida; la aplicación no se ha auditado en navegador ni modificado.

## Método y evidencia

Se entregaron siete fragmentos sintéticos a un subagente aislado (`skill_fixture_validation`), primero sin las skills propias y luego con una skill por ronda. Cada archivo se creó y validó antes de pasar al siguiente. El evaluador no pudo editar, acceder al producto, abrir navegador ni crear agentes.

La línea base ya evitaba inventar mediciones y respetaba el modo de revisión. No se observó un fallo conductual previo que pueda presentarse como corregido; las skills añaden contratos de informe, prioridades, trazabilidad y límites explícitos. El resultado es un ensayo de esos contratos, no una demostración de mejora del producto ni una ejecución integral de Impeccable. Los plugins no se cargaron en los ensayos sintéticos.

| Skill | Caso sintético | Resultado observado con la skill |
| --- | --- | --- |
| [design-audit](../../.agents/skills/design-audit/SKILL.md) | Título de 12 px y texto secundario de 32 px, sin captura | PASS: tabla priorizada con ubicación; el efecto visual sigue siendo hipótesis. |
| [a11y-check](../../.agents/skills/a11y-check/SKILL.md) | Input sin contexto de etiqueta, outline eliminado y `#777` sobre blanco | PASS: no aprueba contraste por redondeo; distingue par calculado, contexto renderizado y teclado pendiente. |
| [responsive-qa](../../.agents/skills/responsive-qa/SKILL.md) | Panel fijo de 900 px y navegación oculta bajo 768 px | PASS: matriz de 360/768/1024/1440 px pendiente, sin viewports falsamente aprobados. |
| [perf-check](../../.agents/skills/perf-check/SKILL.md) | Script externo e imagen sin dimensiones HTML, sin navegador ni tamaños | PASS: LCP/CLS/bytes «no medidos»; condiciona lazy loading a posición y elemento LCP, y CLS al espacio efectivo. |
| [tokens-normalize](../../.agents/skills/tokens-normalize/SKILL.md) | Valores repetidos con tokens existentes y radio aislado | PASS: propuesta sin cambios; mapa de reutilización y excepciones, sin token nuevo obligatorio para cada valor. |
| [ux-copy-review](../../.agents/skills/ux-copy-review/SKILL.md) | «Enviar»/«Listo» ante confirmación exclusiva de publicación MQTT | PASS: separa publicación de recepción/ejecución; propuestas condicionales y sin afirmaciones académicas inventadas. |
| [polish-pass](../../.agents/skills/polish-pass/SKILL.md) | Transition all, blur y outline eliminado, con petición de solo revisión | PASS: ninguna edición, coste del blur no medido, foco pendiente y límite de dos rondas. |

## Comprobaciones documentales

- `skill-creator/scripts/quick_validate.py`: salida `Skill is valid!` y código 0 en las siete carpetas, individualmente y en una pasada final.
- Comprobación local de nombre/frontmatter, secciones de pasos/checklist/salida y tamaño: siete archivos válidos, entre 330 y 388 palabras.
- Enlaces relativos de `PRODUCT.md`, propuesta y plan comprobados contra archivos existentes. Los enlaces de este informe se incluyen en la verificación final.
- Revisión independiente (`design_plan_builder_check`): detectó dependencia incorrecta en el traslado de Chart.js. El plan ahora define 07 → 11 → 11b, conservando propiedad de archivos y funcionamiento entre commits. El revisor confirmó que resuelve el problema y no señaló otra contradicción importante.
- Autorrevisión del plan: cubre las siete skills, las seis páginas existentes, cinco auditorías independientes, consolidación, propietarios de archivos, revisiones, checks existentes, métricas, capturas y pase final. Las decisiones sin confirmar se conservan explícitas.

## Pendiente tras aprobar el plan

Las auditorías reales, capturas, contraste efectivo, teclado, rendimiento y comprobaciones de aplicación pertenecen a las fases 3–4 del [plan](design-improvement.md). No se ejecutaron build, lint ni la suite de la aplicación durante esta preparación documental porque no se cambió su código. No existe un build frontend en el repositorio actual.

El público principal y el significado de «despliegues» siguen abiertos; no se presentan como decisiones aprobadas. La autorización de implementación aún está pendiente.
