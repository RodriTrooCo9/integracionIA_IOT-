---
name: perf-check
description: Use when web pages need a performance review for LCP, CLS, image or font weight, unnecessary CSS or JavaScript, resource loading, or costly rendering.
---

# Performance check

Audita rendimiento en solo lectura. Separa riesgos estáticos, mediciones de laboratorio y datos de campo; no atribuyas una mejora a un cambio sin comparación reproducible.

## Pasos

1. Lee rutas, recursos y forma de servir la web. Consulta `optimize`/`audit` de `impeccable:impeccable` si está disponible. Usa herramientas existentes; no instales Lighthouse, paquetes ni dependencias.
2. Revisa imágenes, fuentes, scripts y CSS: dimensiones/proporción reservadas, formatos/tamaño real, bloqueo del parser, orden de dependencias y recursos cargados en rutas que no los usan. Comprueba blur, transiciones y actualizaciones periódicas costosas.
3. Con navegador, fija ruta, datos, sesión, viewport, DPR, navegador, CPU/red y caché. Registra tres cargas por escenario: LCP y su elemento, CLS y sus fuentes, solicitudes y bytes transferidos/decodificados. Reporta mediana LCP, máximo CLS y valores individuales; objetivos orientativos LCP ≤ 2.5 s, CLS ≤ 0.1.
4. Recomienda lazy loading solo para imágenes fuera del primer viewport; no para el elemento LCP. Mide fuentes realmente descargadas y distingue compresión de transferencia de tamaño en disco.
5. Para CSS/JS no usado, aporta coverage y recorrido utilizado. Sin coverage, informa solo recursos posiblemente innecesarios; sin navegador, LCP/CLS/bytes son «no medidos». Un `img` sin dimensiones HTML podría tener espacio reservado por CSS: compruébalo antes de afirmar CLS.
6. Prioriza cambios pequeños con hipótesis de impacto. No editar ni atribuir a CDN valores de peso/latencia desconocidos.

## Checklist

- [ ] LCP, CLS, método, repeticiones y condiciones documentados o pendientes.
- [ ] Imágenes y fuentes tienen peso comprobado y carga apropiada.
- [ ] Orden de scripts y carga por ruta preservan funcionalidad.
- [ ] CSS/JS no usado se demuestra con coverage o queda como hipótesis.
- [ ] Sondeo, animación y efectos tienen un coste observado o riesgo etiquetado.

## Salida

Métricas: `Ruta/escenario | Métrica/unidad | Antes | Después | Método/condiciones | Límite`.

Hallazgos: `P0/P1/P2 | archivo:línea | Evidencia o hipótesis | Impacto | Recomendación | Verificación`.

P0: bloqueo de una tarea; P1: degradación grave medida; P2: optimización local o riesgo por verificar. Usa «no medido» para datos ausentes. Cierra con recursos y herramientas utilizados y pendientes; ninguna puntuación de Lighthouse inventada.
