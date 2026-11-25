# Registro de verificación

Base:75285d2; rama codex/design-improvement, worktree enlazado existente. Aprobación explícita recibida el24/11/2026.

## Antes

- Intérprete existente: /home/rodrigo/Desktop/IOTtesis/.venv/bin/python3; Python3.14 y Django6.1.2 (el manifiesto fija Django5.2; no se instalaron/cambiaron dependencias).
- `python -m pytest tests/ -q`:53 passed,1 warning en0.84s. Advertencia previa Starlette/httpx; no se añade httpx2.
- `python web/manage.py check`:código0, advertencia staticfiles.W004 porque web/static aún no existe.
- flake8 crítico configurado:0 errores,código0.
- QA:http://127.0.0.1:8765/, launcher /tmp/iot-design-qa/serve.py; SQLite/uploads temporales, Telegram vacío, MQTT127.0.0.1:9. Sesión exec15012; detener ese PID/servidor al terminar.
- Navegador/harness de captura:Playwright ya instalado en cache de npm y Chrome del equipo. No se instala ninguna dependencia.

## Después

Verificación de la rama integrada (25 de noviembre de 2026):

- Django check: 0 incidencias; desaparece staticfiles.W004 al existir el directorio de estáticos.
- Flake8 crítico: 0 errores.
- Pytest: 53 passed, 1 warning preexistente de Starlette/httpx; se repitió tras la tanda final de corrección.
- findstatic: encontró dashboard/dashboard.css del worktree integrado.
- collectstatic --dry-run --noinput: código 0. No hay build frontend independiente.
- docker compose --env-file .env.example config --quiet: código 0; no se levantaron servicios.
- Capturas y métricas comparables de laboratorio guardadas en artifacts/iot-design-2026-11-24/after; medianas LCP mayores, declaradas sin atribuir mejora global.
- QA agrupada: seis rutas, cuatro anchos, cinco destinos, sin overflow global y sin controles sin nombre detectados. Contrastes representativos normal/hover/focus/error/disabled registrados en after.md.
- Detector: escaneo final sobre las plantillas con 10 avisos, clasificados en QA renderizada. Hubo también un escaneo preliminar no planificado del implementador05; no se repitió el final para aparentar limpieza.
- Tanda final: guard de Tailwind y recuperación ante vencimiento de petición de imagen. El mensaje conserva la incertidumbre del resultado y el archivo; no se cancela la inferencia en el servidor ni se reenvía automáticamente.

Los detalles de revisión y límites están en review-record.md y after.md. Las pruebas no enviaron órdenes a hardware.
