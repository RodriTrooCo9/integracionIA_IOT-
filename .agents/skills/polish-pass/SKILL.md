---
name: polish-pass
description: Use when an implemented web interface needs a final bounded pass for alignment, spacing, visual states, transitions, and consistency before delivery.
---

# Polish pass

Refina una interfaz implantada dentro del alcance aprobado. Pulido no implica rediseñar ni añadir funciones. Si la petición es de revisión, devuelve observaciones sin editar.

## Pasos

1. Lee contexto, sistema de diseño y diff aprobado. Carga `impeccable:impeccable` y su referencia `polish`; antes de editar UI, lee `craft-floor`. Usa convenciones existentes si no hay `DESIGN.md`.
2. Recorre el flujo completo en móvil y escritorio: llegada, acción, carga, vacío, error y éxito. Revisa datos largos/ausentes, roles y fallos de recursos cuando estén dentro del flujo.
3. En una ronda agrupada, inspecciona alineación, ritmo, texto, iconos y controles. Comprueba estados default/hover/focus/active/disabled/loading, foco visible, contraste y objetivos táctiles. Prioriza defectos funcionales y de accesibilidad sobre detalles cosméticos.
4. Revisa transiciones acotadas a propiedades necesarias y movimiento reducido que conserve feedback. No añadas animación para demostrar actividad ni atribuyas coste medido a un efecto solo por verlo en CSS.
5. En modo aplicación autorizado, agrupa correcciones mínimas en una tanda; confirma con una segunda ronda como máximo. Si otro responsable posee el archivo, devuelve el hallazgo a su tarea antes de editarlo.
6. Verifica diff y checks afectados. Reutiliza evidencia válida del detector; ejecútalo solo si el contexto pide el pase final y no se realizó. Sin navegador, declara pendiente la comprobación visual y de interacción.

## Checklist

- [ ] Alineación, espaciado y jerarquía coherentes en los tamaños revisados.
- [ ] Hover, focus, active, disabled y carga expresan estados comprensibles.
- [ ] Teclado, contraste y movimiento reducido preservan la tarea.
- [ ] No hay cambios de marca, copy factual, legal, lógica ni funciones fuera del alcance.
- [ ] Se eliminaron únicamente residuos causados por el trabajo; diff acotado.
- [ ] Como máximo dos rondas agrupadas, con límites y pendientes documentados.

## Salida

`Modo: revisión | aplicación` y `Ronda: 1 | 2`.

`Prioridad P0/P1/P2 | archivo:línea | Defecto/evidencia o hipótesis | Propuesta o cambio | Verificación/estado`

P0: tarea esencial bloqueada; P1: problema funcional o barrera importante; P2: refinamiento local o riesgo pendiente. Cierra con tamaños y estados probados, checks ejecutados, archivos modificados (ninguno en revisión) y pendientes. No declares «listo» basándote solo en código o un detector limpio.
