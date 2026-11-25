---
name: a11y-check
description: Use when web pages or changed controls need an accessibility review for WCAG AA, keyboard access, focus, semantics, labels, visual alternatives, or reduced motion.
---

# Accessibility check

Audita accesibilidad en solo lectura. Una comprobación de código o una herramienta automática no certifica conformidad WCAG.

## Pasos

1. Delimita páginas, roles y estados. Lee el contexto del proyecto y los criterios de accesibilidad de `audit` en `impeccable:impeccable` si está disponible.
2. Inspecciona landmarks, títulos, enlaces/botones nativos, tablas con encabezados, etiquetas asociadas, nombres accesibles, `alt` y alternativas de canvas/SVG. Identifica información comunicada solo por color.
3. En navegador recorre con Tab, Shift+Tab, Enter, Espacio y Escape cuando proceda. Verifica orden, foco visible y no oculto, ausencia de trampas y gestión de foco al abrir/cerrar controles. Sin navegador, marca estas pruebas como pendientes.
4. Calcula contraste con colores efectivos renderizados, incluida transparencia: 4.5:1 para texto normal; 3:1 para texto grande (18 pt o 14 pt en negrita) y componentes/gráficos relevantes. No redondees un valor inferior para aprobar. Sin estilos efectivos, separa el cálculo del par conocido de la validación del estado real.
5. Revisa errores y estados asíncronos, nombres coincidentes con etiquetas visibles y `prefers-reduced-motion`. Conserva feedback de estado sin movimiento no esencial ni anuncios constantes de telemetría.
6. Cita archivos y líneas verificadas; sugiere la corrección mínima, sin editar ni instalar herramientas.

## Checklist

- [ ] Teclado, foco, landmarks, orden de encabezados y nombres accesibles.
- [ ] Contraste en normal, hover, focus, error y selección; estado no solo por color.
- [ ] Formularios con etiquetas persistentes y errores vinculados/anunciados.
- [ ] Imágenes, gráficas y tablas comprensibles sin depender de la visión.
- [ ] Zoom al 200 %, movimiento reducido y mensajes de estado comprobados o pendientes.
- [ ] Área táctil: mínimo AA de 24 × 24 CSS px con excepciones aplicables; objetivo de diseño 44 × 44 px.

## Salida

`Prioridad | archivo:línea | Criterio WCAG | Evidencia y método | Impacto | Corrección`

P0: bloquea una tarea esencial; P1: barrera importante o incumplimiento AA confirmado; P2: mejora local o riesgo pendiente de confirmar. Incluye estado `comprobado` o `hipótesis`; no declares un incumplimiento solo porque un fragmento no muestra el contexto. Cierra con pruebas realizadas, pendientes y número de hallazgos confirmados por prioridad. Usa «no medido» donde corresponda.
