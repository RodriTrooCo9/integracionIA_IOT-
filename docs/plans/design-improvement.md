# Plan de implementación: mejora de diseño de AgriControl IoT–IA

> **Para agentes:** usar `superpowers:subagent-driven-development` y `superpowers:dispatching-parallel-agents` al ejecutar, con seguimiento mediante casillas. Usar `superpowers:using-git-worktrees` antes de implementar y `superpowers:requesting-code-review` para cada tarea. **No iniciar la fase 3 sin aprobación explícita de este plan.**

**Objetivo:** mejorar UI, UX, accesibilidad y rendimiento de las páginas existentes de la tesis mediante cambios mínimos y verificables.

**Arquitectura:** conservar Django, rutas, contratos de API y tema oscuro con verde. Introducir una hoja CSS local de tokens y patrones compartidos; corregir plantillas y JavaScript existente sin migrar de framework. La base común se integra antes de los grupos independientes.

**Stack:** Django 5.2, HTML, CSS y JavaScript; Tailwind, Chart.js y Lucide ya presentes por CDN; Pytest y flake8 existentes.

**Especificación:** [propuesta de diseño](../superpowers/specs/2026-11-24-design-improvement-design.md). **Contexto:** [PRODUCT.md](../../PRODUCT.md).

**Estado:** aprobado explícitamente por el usuario el 24 de noviembre de 2026. Implementación y verificaciones completadas; evidencia y límites en docs/design/after.md. Fecha local: 24 de noviembre de 2026.

## Restricciones globales

- No añadir dependencias sin autorización explícita.
- Mantener AgriControl IoT–IA y el contexto de papa / La Paz.
- Mantener avisos de simulación y el significado de los resultados y órdenes.
- No cambiar contenido legal, permisos, CSRF, lógica PID ni contratos de API.
- No modificar datos persistentes de operación ni enviar órdenes a hardware durante QA.
- Implementar cambios pequeños y reversibles; un responsable por archivo en cada oleada.
- No crear secciones de datasets/despliegues nuevas sin aclarar su función y datos; revisar el historial de imágenes ya existente.
- No publicar, hacer push ni actualizar plugins como efecto lateral. No cambiar cifras académicas fijas sin evidencia y autorización.
- No añadir una fuente remota: pila local de sistema, números tabulares y jerarquía explícita para lectura de datos.
- Mantener Tailwind por CDN en esta intervención; registrar su coste residual y no prometer eliminar todo CSS/JS no usado.

## Riesgos de uso que guían la revisión

| Condición | Resultado esperado | Tarea que verifica |
| --- | --- | --- |
| 360 px, 200 % de zoom o encabezado largo | Navegación y acciones disponibles; sin scroll global | 05, 08–10, 14 |
| Fallan Chart.js o Lucide | Valores y navegación siguen utilizables; no se rompe el resto del JS | 06–07, 11–11b, 14 |
| Sesión ausente, 401/403 o fallo de red | No hay falso éxito, doble envío ni pérdida de entradas | 08, 12–13, 14 |
| Imagen ausente, historial vacío o respuesta lenta | Espacio estable, recuperación y aviso comprensible | 08–09, 14 |
| Movimiento reducido y actualización periódica | Estado comprensible, foco estable, sin anuncios continuos | 04, 07, 10–11, 14 |

## Archivos, propiedad e interfaces

Todas las rutas son relativas a la raíz del repositorio.

| Grupo | Archivos autorizados | Interfaz para otros grupos |
| --- | --- | --- |
| A: fundamentos y shell | `web/static/dashboard/dashboard.css` (nuevo), `web/dashboard/templates/dashboard/base.html` | Tokens CSS `--ui-bg`, `--ui-surface`, `--ui-text`, `--ui-muted`, `--ui-border`, `--ui-accent`, `--ui-danger`, `--ui-focus`, `--ui-space-*`, `--ui-radius-*`, `--ui-motion-*`; clases `.ui-panel`, `.ui-action`, `.ui-feedback`, `.ui-data`; bloques Django `page_head`, `page_scripts` y `chart_library` |
| B: imágenes | `web/dashboard/templates/dashboard/vision.html` | Conserva IDs, endpoints, campos de `FormData` y significado de `simulado` |
| C: gráficas | `web/dashboard/templates/dashboard/index.html` | Conserva IDs existentes, esquema de telemetría y cadencia de 3 s |
| D: control y acceso | `web/dashboard/templates/dashboard/control_pid.html`, `login.html` | Conserva endpoints, CSRF, formularios, `next` y significado de confirmación MQTT |
| E: gemelo y ensayos | `web/dashboard/templates/dashboard/gemelo_digital.html`, `experimentos.html` | Conserva modos, IDs actualizados por JS, cadencia de 2 s y exportación CSV |
| Coordinación y evidencia | `docs/design/` (nuevo), `DESIGN.md` (solo tras implantar), `docs/plans/` | Informes consolidados, métricas y registro de verificaciones; sin secretos ni datos de operación |

Los grupos B–E consumen los tokens y bloques de A y no modifican su CSS ni `base.html`. Si necesitan un cambio compartido, lo comunican al responsable de A; se integra en una tarea separada antes de continuar. No crear helpers o interfaces JS globales que otro grupo no tenga definidos.

Los tiempos siguientes son estimaciones de trabajo activo por tarea (2–10 min); ejecuciones de herramientas y revisión pueden ampliar el tiempo transcurrido.

## Fase 3: auditoría y preparación

### 01. Aislar ejecución y registrar la línea base técnica — 5–10 min

**Archivos:** leer `.git`, `Makefile`, `.github/workflows/ci.yml`, `tests/conftest.py`; crear `docs/design/verification.md`.

- [x] Aplicar `using-git-worktrees`: confirmar worktree enlazado y HEAD separado; no duplicarlo. Crear rama `codex/design-improvement` si el entorno lo permite y registrar SHA inicial.
- [x] Localizar el intérprete existente: no hay `.venv` en este worktree; se encontró `/home/rodrigo/Desktop/IOTtesis/.venv/bin/python3`. Comprobar disponibilidad antes de usarlo; no instalar nada si falta un módulo.
- [x] Ejecutar una vez las comprobaciones de proyecto indicadas en la fase 4; guardar salida/estado de cualquier fallo previo. Usar el aislamiento de `tests/conftest.py` para Pytest.
- [x] Preparar una instancia local de QA con SQLite y uploads temporales, `VISION_DEMO_MODE=true`, Telegram vacío, clave Django de QA y MQTT apuntando a `127.0.0.1:9`; registrar PID y método de parada. Nunca usar el broker real ni ejecutar `make run` o túneles.

**Verificación:** el registro contiene SHA, comandos, resultados y aislamiento; ninguna base de operación fue escrita. No se bloquea el resto del análisis por un check previo fallido, pero su fallo se conserva explícito.

### 02. Cinco auditorías independientes de solo lectura — 5–10 min por agente

**Archivos leídos:** páginas de B–E, `base.html`, contexto y skill correspondiente. **Salida:** cinco informes breves en `docs/design/audits/`, guardados por el coordinador a partir de las respuestas.

- [x] Crear un subagente por `design-audit`, `a11y-check`, `responsive-qa`, `perf-check` y `ux-copy-review`; solo lectura, sin commits, instalaciones ni ediciones. Dar rutas, objetivo y formato de salida, sin anticipar hallazgos.
- [x] Ejecutar en oleadas de tres y dos: hay cuatro plazas totales contando el coordinador. Cada auditor tiene un contexto limpio y su propia pestaña cuando necesite navegador.
- [x] Recoger archivo:línea, evidencia, prioridad, impacto/esfuerzo y límites. Estas skills emplean criterios de Impeccable; no invocar cinco auditorías completas adicionales ni duplicar el detector.

**Verificación:** cinco informes distintos; los viewports y métricas no probados figuran como pendientes; `git diff` confirma ausencia de cambios de producto durante las auditorías.

### 03. Capturas y mediciones antes de cambiar UI — 5–10 min

**Archivos:** crear `docs/design/baseline.md`; capturas/logs en un directorio de artefactos local, enlazado desde el informe.

- [x] Usar navegador disponible sin instalar dependencias. Capturar las seis páginas a 360 × 800 y 1440 × 900; revisar también 768 × 1024 y 1024 × 768 para overflow y navegación.
- [x] Preparar datos temporales representativos: historial con imágenes y vacío, ensayos, títulos largos, acceso sin sesión; conservar las mismas fixtures para el después.
- [x] Registrar tres cargas de `/`, `/vision/` y `/experimentos/` en móvil y escritorio: LCP, CLS, solicitudes/bytes, estado de caché, red, CPU, DPR y versiones. Usar Lighthouse solo si ya está instalado; de lo contrario APIs Performance disponibles o «no medido».

**Verificación:** mediana LCP, máximo CLS y valores individuales asociados al mismo protocolo. Sin cifras de campo, coverage o conformidad inventadas; la captura no se confunde con una medición.

### 04. Consolidar hallazgos y cerrar el contrato compartido — 5–10 min

**Archivos:** crear `docs/design/audit-summary.md`; precisar tareas de este plan si hace falta.

- [x] Unificar por causa raíz, conservando referencias a los cinco informes. Ordenar P0/P1/P2 por impacto y esfuerzo; separar riesgos de fallos comprobados.
- [x] Aplicar `tokens-normalize` en modo propuesta: mapa de valores repetidos → tokens y consumidores. Confirmar colores efectivos y contraste antes de fijar valores.
- [x] Marcar qué tareas resuelven cada hallazgo. Si los datos requieren una migración, una función nueva o dependencias, presentar esa ampliación al usuario antes de implementarla.

**Verificación:** backlog sin duplicados; cada P0/P1 tiene responsable, archivos y criterio observable. El contrato de tokens/bloques queda cerrado antes de repartir ediciones.

## Fase 3: implementación por tareas pequeñas

Cada tarea tiene implementador y revisor distintos. Cargar `reference/craft-floor.md` de Impeccable inmediatamente antes de la primera edición UI. Reproducir fallos de comportamiento antes de corregirlos; para estilos, verificar la experiencia renderizada, sin tests que solo repitan declaraciones CSS.

### 05. Tokens, superficies y tipografía — 5–10 min · grupo A

**Archivos:** crear `web/static/dashboard/dashboard.css`; modificar `base.html` para cargarla mediante `{% static %}`.

- [x] Aplicar el mapa de 04; definir los tokens y clases del contrato. Mantener el significado de colores de riesgo.
- [x] Sustituir el estilo `.glass-panel` por el patrón opaco compartido; dar jerarquía legible a títulos, texto, medidas y acciones. No cambiar el contenido factual.
- [x] Verificar carga de CSS, contraste de pares efectivos y ausencia de nuevos recursos de fuente.

**Verificación:** stylesheet responde, paneles sin blur repetido, números tabulares, texto normal ≥ 4.5:1 cuando aplique; ninguna ruta pierde estilos por un error de carga de estáticos.

### 06. Navegación y foco compartidos — 5–10 min · grupo A

**Archivos:** `base.html`, `dashboard.css`.

- [x] Reproducir la ausencia de enlaces a 360 px. Añadir navegación adaptable basada en enlaces nativos, con nombres, estado actual y acceso al contenido principal.
- [x] Ajustar cabecera y acciones para los cuatro anchos, foco visible/no oculto y objetivo táctil de 44 × 44 px.
- [x] Conservar marca, acceso de operador, administrador y aviso de demostración; no depender de iconos para identificar destinos.

**Verificación:** Tab/Shift+Tab y Enter alcanzan los cinco destinos y acceso; navegación utilizable sin iconos; no hay overflow global a los cuatro anchos ni a 200 % de zoom.

### 07. Carga selectiva y comportamiento compartido — 5–10 min · grupo A

**Archivos:** `base.html`, `dashboard.css`.

- [x] Introducir `page_head` y `page_scripts`; conservar el bloque `scripts` existente mientras migran páginas. Envolver la carga actual de Chart.js en el bloque `chart_library`, manteniéndola como contenido por defecto hasta 11b; así ningún commit intermedio rompe las gráficas.
- [x] Proteger la inicialización de Lucide para que un fallo de CDN no interrumpa reloj, CSRF o scripts de página. Preservar la incorporación de `X-CSRFToken`.
- [x] Reducir pulsos/transiciones no esenciales con `prefers-reduced-motion`; mantener estado legible. No introducir nuevas animaciones.

**Verificación:** bloquear Lucide en QA y comprobar enlaces/formularios; probar movimiento reducido; los POST conservan cabecera CSRF y las APIs de prueba mantienen su contrato.

Integrar A y sus revisiones antes de empezar B–E. Crear worktrees/ramas por grupo desde ese SHA común; no compartir un directorio de trabajo mutable entre implementadores.

### 08. Carga de imágenes y feedback — 5–10 min · grupo B

**Archivo:** `vision.html`.

- [x] Asociar etiquetas a origen, archivo y SAHI; dar foco y estado accesible al selector. Mantener los mismos nombres enviados al backend.
- [x] Sustituir `alert` por feedback contextual: archivo ausente, procesando, error/autorización, resultado y demostración. Restaurar el botón en toda salida y conservar el archivo ante error.
- [x] Reproducir con respuestas de QA sin hardware: 401, 403, 503, red fallida y éxito simulado. Evitar doble envío y anunciar una vez cada resultado.

**Verificación:** teclado completo; ningún fallo muestra éxito o deja el botón bloqueado; el resultado simulado sigue avisando que no se envía al control automático.

### 09. Historial de imágenes estable y legible — 5–10 min · grupo B

**Archivo:** `vision.html`.

- [x] Simplificar contenedores anidados, ordenar imagen/clase/fecha/confianza y conservar procedencia y estado simulado.
- [x] Reservar proporción/dimensiones; diferir solo imágenes bajo el primer viewport y usar decodificación asíncrona donde convenga. Dar alternativa y fallback ante imagen ausente.
- [x] Revisar vacío, 24 detecciones, nombres largos y errores de imagen en los cuatro anchos.

**Verificación:** sin recorte de acciones ni saltos atribuibles a imágenes sin espacio; la imagen LCP no tiene lazy loading; estados vacíos permiten entender el siguiente paso sin inventar permisos.

### 10. Ensayos y gemelo adaptables — 5–10 min · grupo E

**Archivos:** `experimentos.html`, `gemelo_digital.html`.

- [x] Reducir texto diminuto y contenedores anidados en ensayos; mantener valores y CSV. Añadir encabezados de tabla semánticos y scroll contenido descubrible.
- [x] Reordenar esquema y escenarios del gemelo para 360 px, manteniendo todos los modos y valores disponibles. Etiquetar el modo seleccionado sin depender solo de color.
- [x] Comprobar títulos largos, tabla vacía, perturbaciones y movimiento reducido sin modificar las fórmulas ni el sondeo de 2 s.

**Verificación:** tabla operable por teclado, exportación intacta, esquema sin overflow global y todas las perturbaciones disponibles; simulación explícita.

### 11. Gráficas con alternativa y carga acotada — 5–10 min · grupo C

**Archivo:** `index.html`; A ya habrá preparado los bloques compartidos.

- [x] Sobrescribir `chart_library` en `index.html` con la carga de Chart.js, inicializarlo antes de su uso y tolerar indisponibilidad. La sobrescritura evita duplicar la carga global provisional de A. Mantener valores numéricos aunque falte la librería.
- [x] Proporcionar nombres/descripciones y resumen textual de medidas/series, conservar leyendas distinguibles, unidades y espacio de canvas reservado.
- [x] Hacer estable la actualización de 3 s, limitar trabajo cuando la página esté oculta sin cambiar contratos y reducir animación bajo movimiento reducido. Mostrar estado de conexión sin falso «en vivo».

**Verificación:** bloquear Chart.js no interrumpe valores ni navegación; se carga exactamente una vez en `/`. Las gráficas mantienen altura y comprensión por teclado/lector. La descarga exclusiva por ruta se comprueba tras 11b.

### 11b. Retirar el fallback global de Chart.js — 2–5 min · grupo A

**Archivo:** `base.html`. **Dependencia:** 11 integrada y revisada; ningún otro grupo edita este archivo.

- [x] Retirar únicamente el contenido por defecto de `chart_library` en la base; mantener el bloque vacío para que `index.html` siga proporcionando su script.
- [x] Revisar el orden real de scripts y comprobar todas las rutas. Este cambio tiene un commit propio posterior al de C, sin pasos intermedios que rompan el dashboard.

**Verificación:** `/` mantiene una carga de Chart.js; `/vision/`, `/control-pid/`, `/gemelo-digital/`, `/experimentos/` y login hacen cero solicitudes a Chart.js. Los seis flujos siguen funcionando.

### 12. Formularios PID y confirmación honesta — 5–10 min · grupo D

**Archivo:** `control_pid.html`.

- [x] Asociar etiquetas, unidades y valores a sliders y ganancias; conservar límites y payloads del backend.
- [x] Dar estados de envío/resultado/error y evitar envíos repetidos. Conservar los valores cuando falle la petición.
- [x] Mantener la distinción «orden publicada al broker; aplicación en el nodo pendiente de confirmación»; no tratar una recomendación de autotune como orden aplicada.

**Verificación:** teclado y actualizaciones comprensibles; QA con publicación exitosa, fallo de red y 401/403/503 no produce falso éxito. Suite existente de setpoints, PID y seguridad sin regresiones.

### 13. Acceso y continuidad de sesión — 2–5 min · grupo D

**Archivo:** `login.html`.

- [x] Aplicar patrones compartidos a etiquetas, campos, botón y errores renderizados por Django. Conservar `{% csrf_token %}` y `next`.
- [x] Revisar foco, autocompletado y mensajes para credenciales incorrectas/sesión ausente; no introducir flujo nuevo de autenticación.

**Verificación:** login correcto vuelve al destino permitido por Django; login incorrecto muestra error accesible sin cambiar permisos. La página es utilizable a 360 px y 200 % de zoom.

### 14. Revisión de integración y recuperación — 5–10 min

**Archivos:** todos los modificados; informe en `docs/design/verification.md`.

- [x] Cada revisor distinto usa `requesting-code-review`, lee esta especificación y compara el diff/commits de su tarea: primero cumplimiento, después calidad y riesgos.
- [x] Integrar grupos aprobados con cherry-pick secuencial, resolver conflictos de forma central y volver a verificar cualquier resolución. Un fallo se devuelve al mismo implementador.
- [x] Recorrer el flujo navegación → imágenes → control → ensayos → acceso con roles anónimo/operador, datos largos/vacíos, CDN fallido y red interrumpida. Verificar los cinco riesgos de la tabla inicial.

**Verificación:** no quedan P0/P1 de las tareas entregadas; ninguno de los grupos editó archivos ajenos ni eliminó avisos, IDs o contratos requeridos. Los cambios solo de estilo se comprueban en navegador; un fallo funcional persistente recibe una regresión automatizada significativa con herramientas ya existentes.

## Fase 4: verificación y cierre

### 15. Checks existentes y estáticos — 5–10 min

**Archivos:** sin cambios de producto previstos; actualizar `docs/design/verification.md`.

- [x] Aplicar `verification-before-completion` y ejecutar con el intérprete existente, desde la raíz y con entorno local de QA:

```bash
python web/manage.py check
python -m flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics --exclude=.venv,backups,data,fases
python -m pytest tests/ -v
python web/manage.py findstatic dashboard/dashboard.css --verbosity 2
python web/manage.py collectstatic --noinput --dry-run
```

- [x] Usar el dry-run de `collectstatic` para comprobar la recolección de estáticos sin escribir volúmenes de operación. No existe un build frontend; registrarlo como «no aplica», no como aprobado.
- [x] Validar `docker compose config --quiet` si el CLI existente está disponible; reportar ausencia en vez de instalar. No levantar servicios ni compilar firmware ajeno al cambio.

**Verificación:** comandos, código de salida y fallos por nombre guardados; comparación con fallos previos de 01. No ocultar una suite roja por haber pasado una prueba puntual.

### 16. Una ronda visual agrupada y pase final — 5–10 min

**Archivos:** evidencia en `docs/design/after.md`; fixes solo por sus responsables.

- [x] Repetir `a11y-check`, `responsive-qa` y `perf-check` con el protocolo y fixtures de 03, obteniendo capturas de las seis páginas a móvil/escritorio y matriz de los cuatro anchos.
- [x] Ejecutar `polish-pass` dentro de la misma ronda: alineación, jerarquía, hover/focus/active, disabled y movimiento reducido. Agrupar los defectos reales en una sola tanda de correcciones.
- [x] Si se corrigió algo, hacer una confirmación agrupada como máximo; repetir checks afectados solo por cambios o fallos concretos. No abrir un ciclo ilimitado de pulido.
- [x] Ejecutar una sola vez el detector de Impeccable sobre las plantillas modificadas al terminar. Usar la ruta real del launcher descubierta en la sesión; registrar reglas, ubicaciones y falsos positivos, sin repetir escaneos ya válidos.

**Verificación:** antes/después comparable; contraste medido, teclado y viewport acreditados; LCP/CLS reportados con límites de laboratorio. Si una medición no está disponible, figura «no medido» con motivo y no se comunica como mejora.

### 17. Documentar el sistema implantado y entregar — 2–5 min

**Archivos:** crear `DESIGN.md` a partir del resultado real; cerrar `docs/design/after.md`, `verification.md` y este plan.

- [x] Registrar tokens, patrones, tipografía local y excepciones verificadas; actualizar contexto solo con decisiones realmente confirmadas o implantadas.
- [x] Comprobar diff final, parar servidores/retirar fixtures y temporales de QA; preservar capturas en su directorio de artefactos. No borrar trabajos del usuario ni tocar bases de operación.
- [x] Entregar commits por tarea/grupo con mensajes concretos (`style(ui): ...`, `fix(a11y): ...`, `perf(web): ...`), tabla antes/después, pendientes y limitaciones de CDN. No hacer push.

**Verificación:** solo cambios autorizados; tareas cerradas con evidencia y revisión; entrega incluye mejoras medibles disponibles y próximos pasos para público/despliegues si siguen sin definir.

## Aprobación requerida

La aprobación solicitada cubre el enfoque 1, las superficies existentes y la ejecución anterior con subagentes. No cubre nuevas dependencias, nuevas páginas de despliegues/datasets, una migración visual completa ni cambios de investigación. Esta pausa responde a la instrucción explícita del usuario en la fase 2: «Pídeme aprobación antes de ejecutar».
