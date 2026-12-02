# Resultado de la mejora de diseño

Implementación en la rama `codex/design-improvement`. Sin cambios de backend, API, firmware, dependencias o cifras académicas. Capturas en el directorio de artefactos enlazado al final.

## Comparación medible

| Medida | Antes | Después |
|---|---|---|
| Enlaces principales visibles a 360 px | 0 | 5 |
| Rutas sin gráficas que cargan Chart.js | 5 | 0 |
| Elementos con backdrop-filter en portada | 9 | 0 |
| Contraste de campos de acceso | 1.095:1 | 17.062:1 |
| Contraste de acción primaria | 2.489–3.768:1 según CTA | 11.151:1 normal; 14.793:1 hover |
| Valores numéricos PID iniciales válidos | 0/3 ganancias | 3/3 |

## LCP y CLS de laboratorio

Tres cargas por ruta/ancho, Chrome local sin throttling, contexto nuevo por carga, observación durante 2200 ms tras DOMContentLoaded. Mismo protocolo que la línea base; las dos sesiones se ejecutaron en momentos distintos con CDN/red sin control. No son datos de campo ni permiten atribución causal.

| Ancho | Ruta | LCP antes (ms, mediana) | LCP después (ms, mediana) | CLS antes (máximo) | CLS después (máximo) |
|---|---|---|---|---|---|
|360|/|784|1132|0.000086|0.026270|
|360|/vision/|724|880|0.000000|0.000000|
|360|/experimentos/|768|800|0.000000|0.000000|
|1440|/|860|952|0.000030|0.000000|
|1440|/vision/|952|1740|0.000000|0.000000|
|1440|/experimentos/|768|864|0.000000|0.000000|

Las seis medianas LCP aumentaron: no se afirma mejora global de velocidad. Todos los valores observados permanecen por debajo de 2.5 s de LCP y 0.1 de CLS. La oportunidad pendiente es controlar CDN/caché y repetir bajo red/CPU reproducibles antes de decidir una migración del compilador Tailwind. Chart.js sí dejó de solicitarse en las cinco rutas sin canvas. La auditoría midió una transferencia diagnóstica de 62,499 B para ese recurso; no se toma como peso fijo de todas las cargas.

## Verificación y alcance

- Suite completa: 53 pruebas; advertencia previa de Starlette/httpx.
- Django check, flake8 crítico, findstatic, collectstatic dry-run y Docker Compose con .env.example: verificados sin instalar dependencias. No existe build frontend separado.
- Revisión por tarea, corrección y re-review; ronda agrupada final de seis rutas/cuatro anchos, teclado, roles, foco, estados, movimiento reducido y carga selectiva.
- Se conservaron las cifras fijas y se identificaron como referencia cuando corresponde. Publicación MQTT no equivale a aplicación por el nodo.
- Historial completo y medios protegidos se probaron con fixtures sintéticas; no constituyen evidencia agronómica.
- Detector: 10 avisos (9 cramped-padding, 1 broken-image). No resuelve la hoja enlazada mediante static de Django; comprobación renderizada mostró 16 px de separación en los patrones y 10 px en summary. La imagen sin src pertenece al resultado oculto antes de analizar; fallback y caja reservada verificados. No se presenta el escaneo como limpio ni como certificación de accesibilidad.

## Artefactos y siguientes pasos

[Antes: escritorio](/home/rodrigo/.codex/artifacts/iot-design-2026-11-24/before/dashboard-1440.png) · [Después: escritorio](/home/rodrigo/.codex/artifacts/iot-design-2026-11-24/after/dashboard-1440.png) · [Después: móvil](/home/rodrigo/.codex/artifacts/iot-design-2026-11-24/after/dashboard-360.png). Los results.json junto a las capturas conservan valores individuales.

Pendiente de definición: público principal y significado de despliegues. No se creó un gestor de datasets ni una página nueva de despliegues. Validar con datos de campo, lector de pantalla y dispositivos físicos; ninguna prueba aquí certifica conformidad WCAG. El entorno local existente usa Python 3.14/Django 6.1.2, diferente del manifiesto Django 5.2; no se sustituyeron dependencias.
