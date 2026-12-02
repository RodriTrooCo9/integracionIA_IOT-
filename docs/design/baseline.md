# Línea base visual y de rendimiento

Fecha local: 2026-11-24. SHA: 75285d2. Datos QA temporales; sin broker/hardware real.

Chrome 158.0.8127.36, DPR1; 360×800 y1440×900; red/CPU nativas sin throttling; contexto nuevo por carga; observación durante2200ms tras DOMContentLoaded. Tres cargas por escenario. Datos de laboratorio, sin percentiles de campo.

|Ancho|Ruta|LCP mediana(ms)|CLS máximo|
|---|---|---|---|
|360|/|784|0.000086|
|360|/vision/|724|0.000000|
|360|/experimentos/|768|0.000000|
|1440|/|860|0.000030|
|1440|/vision/|952|0.000000|
|1440|/experimentos/|768|0.000000|

Doce capturas y valores individuales: `/home/rodrigo/.codex/artifacts/iot-design-2026-11-24/before/`. `results.json` conserva el protocolo y recursos. Resource Timing no expone todos los bytes CDN; no sumar ceros opacos como transferencia nula. El benchmark usa historial vacío (fixture aislada), no simula peso de24 imágenes. La simulación de medidas continúa durante navegación; fixtures de registros constantes, valores dinámicos.

En las seis páginas: cero overflow global, cero enlaces principales visibles a360px y cinco a1440px; Chart.js aparece en todas. Portada tiene nueve elementos con backdrop-filter, frente a uno en login. Los errores capturados por catch de la aplicación no aparecen como pageerror; los fallos del gemelo fueron confirmados por auditoría independiente.
