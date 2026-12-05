---
name: design-audit
description: Use when a web interface needs a visual design review for hierarchy, typography, color, spacing, or consistency before prioritizing improvements.
---

# Design audit

Produce una revisión visual priorizada, en modo solo lectura. Evalúa si la interfaz ayuda a realizar su tarea; distingue evidencia de código de juicio visual.

## Pasos

1. Lee `PRODUCT.md`, `DESIGN.md` y el brief del área si existen. Resuelve las rutas, el flujo y el público; marca lo desconocido.
2. Carga `impeccable:impeccable` y consulta los criterios de `audit` y `critique`. Esta skill usa sus criterios, sin ejecutar automáticamente ambos comandos completos ni lanzar subagentes adicionales.
3. Inspecciona componentes compartidos y páginas representativas. Si hay navegador, examina móvil y escritorio, estados normales y vacíos. Sin captura, etiqueta las conclusiones visuales como hipótesis.
4. Revisa jerarquía de títulos y acciones, legibilidad, longitud de líneas, color semántico, agrupación, espaciado y consistencia. Contrasta la identidad con el brief; evita imponer una estética propia.
5. Consolida causas repetidas en un hallazgo con ubicaciones verificadas mediante `nl -ba` o `rg -n`. Prioriza por impacto en la tarea y esfuerzo estimado; propone cambios, no los apliques.

## Checklist

- [ ] La acción principal y la información importante se reconocen primero.
- [ ] Tipografía, color y espaciado expresan una jerarquía coherente.
- [ ] Tablas, imágenes, formularios y gráficas tienen el peso adecuado.
- [ ] Estados vacíos, errores y contenido largo conservan la jerarquía.
- [ ] Se respetan marca, contenido factual y avisos de simulación.
- [ ] Cada hallazgo tiene evidencia y ubicación; lo no comprobado está separado.

## Salida

Abre con alcance y método (`código`, `navegador` o ambos). Usa una tabla:

`Prioridad | archivo:línea | Evidencia | Impacto en la tarea | Recomendación | Esfuerzo`

P0: bloquea una tarea esencial; P1: dificulta una tarea o comprensión principal; P2: inconsistencia local o refinamiento. No eleves una preferencia estética a P0. Cierra con hasta tres fortalezas que preservar y verificaciones pendientes. No inventes puntuaciones ni capturas.
