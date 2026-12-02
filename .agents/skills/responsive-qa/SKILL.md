---
name: responsive-qa
description: Use when a web layout needs review at mobile, tablet, and desktop widths, or shows overflow, cramped controls, hidden navigation, or unstable media.
---

# Responsive QA

Revisa adaptación de una misma tarea entre tamaños, sin editar archivos. No confundas un breakpoint en CSS con una prueba renderizada.

## Pasos

1. Identifica rutas, contenido realista y estados de la tarea. Lee contexto y criterios de `adapt`/`audit` de `impeccable:impeccable` si están disponibles.
2. Inspecciona layout, anchos mínimos/fijos, grids, encabezados, tablas, controles e imágenes. La navegación oculta debe conservar una alternativa accesible.
3. Si hay navegador, prueba **360, 768, 1024 y 1440 CSS px**; registra también altura, zoom, DPR y ruta. Comprueba `scrollWidth` frente a `clientWidth` y localiza el elemento que desborda. Distingue scroll global de scroll intencional dentro de una tabla.
4. Repite con zoom al 200 %, títulos largos, registros vacíos y datos abundantes. Revisa que las imágenes mantengan proporción y que la tipografía fluida no exceda sus límites.
5. Comprueba que botones y enlaces sean utilizables por teclado y tacto: objetivo 44 × 44 px; registra por separado el mínimo AA de 24 × 24 px y sus excepciones. No ocultes información o acciones para hacer caber el diseño.
6. Cita archivo:línea, evidencia/captura y corrección mínima. Sin navegador, entrega hipótesis y deja la matriz de viewports pendiente; no marques tamaños como aprobados.

## Checklist

- [ ] Los cuatro anchos tienen navegación, contenido y acciones disponibles.
- [ ] No hay overflow global; el scroll contenido es descubrible y operable.
- [ ] Tablas, formularios, gráficas e imágenes conservan lectura y proporción.
- [ ] Tipografía, títulos largos y zoom no recortan información.
- [ ] Controles táctiles y foco no quedan tapados por cabeceras fijas.

## Salida

Matriz: `Ruta/estado | Ancho × alto | Zoom/DPR | Overflow global | Navegación | Controles | Evidencia/pendiente`.

Hallazgos: `P0/P1/P2 | archivo:línea | Ancho afectado | Evidencia o hipótesis | Impacto | Corrección`.

P0: tarea esencial inaccesible; P1: desbordamiento o navegación que impide uso normal; P2: ajuste local o riesgo no comprobado. Cierra con límites y pruebas pendientes. Las capturas solo se citan si existen y corresponden al estado revisado.
