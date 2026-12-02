# Registro de revisiones

## task-05-review.md

# Revisión de la tarea 05

Rango inicial `bcc44f0..d1aae78` y corrección `d1aae78..f83ad31`. Ambos paquetes coinciden con el diff de Git usando diez líneas de contexto. `git diff --check` terminó sin avisos en ambos rangos.

## Cumplimiento del alcance 05

**Aprobado.** El cambio se limita a los dos archivos asignados. La plantilla carga la hoja mediante `{% static %}`. Los paneles nuevos y los existentes comparten una superficie opaca, y la tarjeta de riesgo conserva su borde lateral y su etiqueta. La hoja incorpora los tokens del contrato, las clases `.ui-panel`, `.ui-action`, `.ui-feedback` y `.ui-data`, y la pila local con cifras tabulares. El informe acredita HTTP 200 para el estático en seis rutas, 23 paneles sin blur, los pares de contraste muestreados por encima de 4.5:1 y cero solicitudes de fuentes.

La navegación móvil y el foco general de la cabecera corresponden a 06. Los bloques de plantilla, la carga selectiva, el reloj, la pausa y los scripts compartidos corresponden a 07. Las migraciones de los controles y estados propios de cada pantalla corresponden a sus tareas de página.

## Calidad del diff

**Aprobado en `f83ad31`.**

- **Important · ADDRESSED.** El borde compartido de `web/static/dashboard/dashboard.css:82` prevalecía sobre las utilidades de color de borde en foco. Con `focus:outline-none`, el contorno era transparente en la justificación y las tres ganancias de PID, y en el selector de origen de Visión. La corrección añade los campos al selector `:focus-visible` de `web/static/dashboard/dashboard.css:112`. El informe acredita que Chrome alcanzó los cinco campos con Tab y midió `rgb(242, 206, 126)`, 2 px de ancho y 3 px de separación en todos. Referencias de los campos en `web/dashboard/templates/dashboard/control_pid.html:71`, `:100`, `:106`, `:112` y `web/dashboard/templates/dashboard/vision.html:39`.

Sin roturas introducidas por la corrección en el diff revisado. El selector se limita a los tipos de campo ya cubiertos por el estilo compartido en el estado `:focus-visible`. La revisión se apoya en la prueba de Chrome registrada por el implementador. La suite general se ejecutó antes de la corrección.


## task-06-review.md

# Revisión de la tarea 06

Rango `f83ad31..fbef215`. El paquete coincide con el diff de Git usando diez líneas de contexto. `git diff --check` terminó sin avisos.

## Cumplimiento del alcance 06

**Aprobado.** El cambio se limita a la plantilla base y su hoja compartida. La navegación ofrece los cinco destinos originales como enlaces con texto, una región con nombre y un estado actual visible y programático. El enlace de salto alcanza el contenido principal. Se conservan la marca, el acceso de operador, administración y el aviso de simulación. El trabajo de pausa, carga de bibliotecas y scripts pertenece a 07.

La evidencia de Chrome documenta la ausencia original de enlaces a 360 px y su disponibilidad posterior en las 24 combinaciones de ruta y ancho. El informe acredita navegación sin JavaScript, activación con Enter, tabulación en ambos sentidos y foco sobre el contenido principal después del salto. Los objetivos de cabecera y acceso alcanzaron al menos 55 × 44 px en la matriz. Las seis rutas verificadas al 200 % de zoom nativo cumplieron 44 × 44 px, con cero desbordamiento global.

## Calidad del diff

**Aprobado en `fbef215`.** Sin hallazgos Critical, Important o Minor. Los enlaces usan navegación nativa y `aria-current` en `web/dashboard/templates/dashboard/base.html:43`. El destino del salto es enfocable en `web/dashboard/templates/dashboard/base.html:59`. El foco compartido de `web/static/dashboard/dashboard.css:221` conserva el contorno de los cinco campos de la tarea 05 en la prueba registrada. La posición normal de la cabecera evita que cubra el destino enfocado.

Los resultados de navegador y de la suite general se toman de la ejecución acreditada en el informe de implementación. Las comprobaciones de navegación corresponden a Chrome con un visitante anónimo.


## task-07-review.md

# Revisión de la tarea 07

Rango `fbef215..3d5a8e5`. El paquete coincide con el diff de Git usando diez líneas de contexto. `git diff --check` terminó sin avisos.

## Cumplimiento del alcance 07

**Aprobado.** El cambio se limita a la plantilla base y su hoja compartida. `chart_library` conserva Chart.js por defecto en `base.html:26`. `page_head` y `page_scripts` quedan disponibles, y se conserva `scripts` para las cuatro plantillas que ya lo usan. La pausa de `base.html:89` coincide con el contrato de estado, evento y reloj. La regla del modo de movimiento reducido detiene los pulsos, los giros y las transiciones CSS existentes, y los estados siguen identificados por texto.

La adopción de la pausa en las páginas con sondeo corresponde a 10 y 11. Las animaciones del gráfico se revisan en 11 y la retirada de la descarga global de Chart.js corresponde a 11b.

## Calidad del diff

**Aprobado en `3d5a8e5`.** Sin hallazgos Critical, Important o Minor. El reloj y el envoltorio de Fetch se inicializan antes de Lucide. El respaldo de `base.html:117` también cubre las llamadas posteriores de Visión al bloquear la descarga. El envoltorio conserva la comprobación de origen y método para el encabezado CSRF en `base.html:104`.

El informe de implementación acredita una prueba en Chrome con Lucide bloqueado y movimiento reducido. Verificó el reloj en pausa y reanudado, los eventos `[true, false]`, el estado accesible del botón y el flujo del formulario de Visión. La petición se interceptó antes de llegar al servidor y su cabecera CSRF coincidió con la cookie. Se usó el resultado registrado de la suite general de 53 pruebas.


## task-08-review.md

# Revisión de la tarea 08

Commit inicial `8d3398e`. El paquete coincide con el diff de Git, limitado a `web/dashboard/templates/dashboard/vision.html`. `git diff --check` terminó sin avisos.

## Cumplimiento del alcance 08

El criterio de foco visible queda pendiente para el selector de archivo inválido. El resto del alcance revisado se cumple. Origen, archivo y SAHI tienen etiquetas asociadas, y los tres nombres multipart, sus valores y la cabecera CSRF se conservan. Una región `status` persistente informa del procesamiento y del resultado. Los errores mantienen el archivo. El botón se desactiva antes del primer trabajo asíncrono y se restaura en `finally`. La demostración declara que el resultado no se envía al control automático. Se conservaron las cifras académicas.

La prueba registrada cubrió 401, 403 HTML, 503, 400, fallo de red, éxito simulado y envíos repetidos con Lucide bloqueado. Verificó la región accesible en el DOM. La navegación con lector de pantalla queda sin comprobación. El historial pertenece a 09.

## Calidad del diff inicial

**Requiere una corrección Important.**

- **Important · El estado inválido oculta el indicador de foco.** En `web/dashboard/templates/dashboard/vision.html:75`, el contorno de error gana por orden de declaración al selector compartido `:focus-visible`, de igual especificidad. Tras intentar enviar sin archivo, el contorno tiene el mismo color, ancho y separación cuando Tab o Shift+Tab entra al campo y cuando sale de él. Marcar el error en el borde del botón de selección y reservar el contorno exterior para el foco.

Sin hallazgos Critical o Minor en el diff inicial.

## Corrección de foco

El agente `review_foundations`, autor de la revisión inicial, implementó la corrección acotada en `3252ad8` por indicación del coordinador. En `vision.html:75`, el estado inválido usa el borde del selector nativo de archivos. El contorno exterior vuelve a indicar el foco mediante el estilo compartido. La revisión independiente confirmó la corrección en `task-08-fix-review.md`.

`node /tmp/iot-vision-invalid-focus.EbEzJs/check.cjs` comprobó el foco en Chrome a 360 px tras enviar el formulario vacío y recorrer el campo con Shift+Tab y Tab. Antes falló porque ambos estados mostraban un contorno rosa de 2 px. Tras la corrección, el contorno dorado de 2 px apareció al enfocar el campo y desapareció al salir. El borde rosa y `aria-invalid="true"` permanecieron en ambos estados. La prueba mantiene bloqueado el endpoint de carga y usa un servidor local aislado. `git diff --check` pasó. La suite general corresponde a la ejecución acreditada de la implementación inicial.


## task-08-fix-review.md

# Revisión del ajuste de foco de la tarea 08

**ADDRESSED** (resuelto) · `3252ad8` sobre `8d3398e`.

El cambio mantiene la indicación de archivo inválido en el borde del botón selector y deja que el indicador compartido de foco actúe sobre el campo. No cambia validación, feedback, nombres de campos ni peticiones.

`git diff --check 8d3398e 3252ad8` y `node /tmp/iot-vision-invalid-focus.EbEzJs/check.cjs` pasaron. Al enviar sin archivo, el foco se dirige al campo y tiene un contorno de 2 px en color de foco. Shift+Tab elimina ese contorno, Tab lo devuelve y el borde de error y `aria-invalid` permanecen en los tres estados.


## task-09-review.md

# Revisión de la tarea 09

Commit `d2ca35f` sobre `3252ad8`. **Especificación: CHANGES REQUIRED. Calidad: CHANGES REQUIRED.**

El diff solo cambia la galería de `vision.html`; la carga y sus contratos de 08 permanecen. El servicio de medios mantiene autorización de operador. Las imágenes con ambas rutas usan la anotada que suministra el backend y, en ausencia de anotada, se ofrece la original. La lista muestra clasificación, fecha, procedencia, confianza y «Demostración» cuando corresponde. En la evidencia del autor, el espacio 16:9 se conserva ante 404, la imagen íntegra se ajusta con `object-fit: contain` y las cuatro combinaciones de tamaño aprobadas mantuvieron el ancho de página. `git diff --check 3252ad8 d2ca35f` pasó.

- **P1 · El historial sigue declarando salud sin evidencia.** `vision.html:339,345,364`. El fallback «Sin plaga» afirma ausencia física al no haber clasificación, y «Estado sano» aparece cuando no hay conteo ni severidad positiva. La fixture devolvió ocho «Estado sano». La auditoría marca este caso como U2. Mostrar «Sin clase registrada» cuando corresponda y «Sin insectos ni daño registrados» para los dos valores cero.
- **P2 · El respaldo borra el foco durante la navegación por teclado.** `vision.html:188–192,502–507`. En el último registro de la fixture, el enlace estaba enfocado mientras la imagen diferida seguía pendiente. Chromium pasó el foco a BODY al devolver HTTP 404 y ocultar el enlace. Al retirar un enlace que tiene foco, transferirlo al aviso del mismo registro.
- **P2 · El historial ofrece acciones de archivos a quienes no tienen permiso.** `vision.html:335–341,368–371`. El servidor rechaza el acceso a medios por diseño; en la página anónima Chromium observó tres solicitudes 401 iniciales y HTML con 23 acciones. El fallback «Imagen no disponible» no comunica el permiso que falta. Mantener metadatos públicos y mostrar el requisito de operador, omitiendo enlace y recurso cuando el usuario no satisface el mismo rol activo de la ruta.
- **P2 · El umbral fijo carga con retraso imágenes visibles en pantallas altas.** `vision.html:340`. En el viewport aprobado de 1440 × 900 no hubo imágenes visibles marcadas lazy; con el mismo ancho y altura de 1200 o 1440 px, cuatro imágenes aparecen en el área visible con `loading=lazy`. Ajustar la decisión de carga a la primera vista efectiva y preservar la carga diferida fuera de ella.

Confirmación independiente con `/tmp/iot-design-task11/vision09-check.js` por Playwright CLI contra la instancia aislada del grupo B en 127.0.0.1:8788. No se repitió la suite acreditada por el autor.

## Seguimiento

`4c8b6fe` sobre `d2ca35f` atiende los cuatro hallazgos. El copy separa clasificación ausente de valores cero. La galería usa el mismo criterio de operador activo que la ruta de medios y el visitante tiene un enlace de acceso con retorno explícito. Ante un 404 diferido, el foco permanece en el aviso de la ficha. Las imágenes visibles se cambian a carga inmediata desde la geometría inicial del documento.

Repetí el repro en Chromium. Hubo cero solicitudes de medios con respuesta 401 para visitantes, cero «Estado sano» y foco en el párrafo del registro tras el 404. A 1440 px de ancho y alturas 900/1200/1440, las imágenes en el viewport fueron 3/7/7 y ninguna conservó `loading=lazy`. El diff del fix pasó `git diff --check`.

**Veredicto final `d2ca35f` + `4c8b6fe`: PASS de especificación y PASS de calidad.**


## task-10-review.md

# Revisión de la tarea 10

Commit examinado: `f25fa48` sobre `3d5a8e5`.

**Especificación: CHANGES REQUIRED. Calidad: CHANGES REQUIRED.** El diff se limita a las dos plantillas asignadas y mantiene campos, modos, endpoint y cadencia. La alternativa responsive, el estado de modo, los avisos de simulación y la tabla reciben cobertura en los escenarios del informe. La suite volvió a pasar de forma independiente, 53 pruebas y una advertencia previa de Starlette/httpx. `git diff --check f25fa48^ f25fa48` quedó limpio.

1. **P2 · Se pierden la hora inicial y final de cada ensayo.** En `experimentos.html:119–120`, el filtro `date:'Y-m-d'` reduce valores de `DateTimeField` a solo fecha. El filtro anterior `slice:":10"` devolvía el datetime intacto, porque no se puede indexar ese objeto. Comprobé con el motor de Django que antes se renderizaba, por ejemplo, «25 de noviembre de 2026 a las 09:29» y que la plantilla nueva usa únicamente «2026-11-25». La versión nueva oculta horas ya disponibles para comparar ensayos de un mismo día. Mostrar fecha y hora, por ejemplo `Y-m-d H:i`, y un datetime semántico ISO con `date:'c'`, conservando la rama de fecha de fin ausente.
2. **P2 · Una respuesta pendiente indefinida deja congeladas las lecturas o los controles.** En `gemelo_digital.html:235–241,274–286`, el sondeo y el POST guardan el estado ocupado hasta completar la solicitud y carecen de un plazo propio. El GET tiene un controlador que se aborta por pausa, visibilidad o cambio de escenario, pero sin esas acciones nunca vuelve a intentar. El POST deja todos los escenarios bloqueados y además suspende el GET. El script `/tmp/iot-design-task11/gemelo-stall.js` dejó cada ruta pendiente en Chromium con reloj de prueba. Pasados 30 s, el GET solo se había intentado una vez y no mostraba error. El POST seguía diciendo «Cambiando el escenario…», con botones deshabilitados y sin error. Limitar el tiempo de espera de ambas peticiones y asegurar que el POST vencido conserva el lenguaje de confirmación incierta y restaura los controles.

## Seguimiento

- `8504cbb` frente a `f25fa48` · **ADDRESSED para fechas**. La fixture HTTP devuelve inicio y fin con hora/minuto visibles y atributos ISO con zona `-04:00`. El segundo registro, sin fin, mantiene la indicación explícita. Diff limpio.
- `a00052f` frente a `8504cbb` · **ADDRESSED para peticiones pendientes**. El mismo script en Chromium observó cuatro solicitudes GET en 30 s simulados y el mensaje que conserva la última lectura. El POST pendiente terminó con confirmación incierta y devolvió los botones a `aria-disabled="false"`. El diff limita ambos plazos a 8 s, limpia ambos temporizadores y conserva pausa, ocultación y CSRF.
- **Veredicto final para `f25fa48` + `8504cbb` + `a00052f`: PASS de especificación y PASS de calidad.** Ambos P2 quedaron resueltos; sin hallazgos pendientes en este paquete.


## task-11-review.md

# Revisión de la tarea 11

Rango `998eb6f^..998eb6f`. El diff de Git modifica solo `web/dashboard/templates/dashboard/index.html`. `git diff --check` terminó sin avisos.

## Cumplimiento del alcance

**Aprobado.** El bloque `chart_library` de `index.html:5` carga Chart.js una vez en la portada. Las dos gráficas tienen nombres, unidades, leyendas con trazos distintos y espacio fijo. La tabla de `index.html:280` ofrece las mismas seis series y mantiene las últimas 20 muestras. El sondeo usa los campos del endpoint original, sigue la pausa y la visibilidad, y comunica el estado de la simulación. La retirada de la carga provisional en otras rutas y el bloque de título de la plantilla base corresponden a 11b.

## Calidad del diff

**Aprobado en `998eb6f`.** Sin hallazgos Critical, Important o Minor. Las lecturas y la tabla se actualizan independientemente de Chart.js. El sondeo de `index.html:507` permite una solicitud en curso, limita su espera y descarta una respuesta si en ese momento el documento está oculto o en pausa. En `index.html:416`, el fallo de una gráfica conserva el espacio y remite a la tabla.

La revisión se apoya en la evidencia de Chromium registrada para bloqueo y carga real de Chart.js, errores y recuperación, pausa, 20 muestras, navegación, tamaños y teclado. El informe registra 53 pruebas generales aprobadas. Las comprobaciones de accesibilidad cubren semántica y teclado en Chromium.


## task-11b-review.md

# Revisión de la tarea 11b

**Especificación: PASS. Calidad: PASS.** Revisé `e55be85`, que hace cambios localizados en `base.html`. El bloque de Chart queda disponible para la portada y el bloque de título conserva el valor por defecto en las demás rutas. `git diff --check e55be85^ e55be85` quedó limpio.

Playwright CLI `review11b.js`, contra Django aislado en 127.0.0.1:8811 y Chart.js interceptado, comprobó HTTP 200 en las seis páginas. Contó una solicitud de Chart.js en `/` y cero en `/vision/`, `/control-pid/`, `/gemelo-digital/`, `/experimentos/` y `/accounts/login/`. La navegación y la primera muestra de telemetría siguieron disponibles con Chart.js bloqueado. La portada renderizó «Panel microclimático · AgriControl IoT–IA | Tesis IoT-PID-IA Papa». El título específico de acceso se comprueba tras integrar la plantilla de la tarea 13, todavía ausente en este corte.


## task-12-review.md

# Revisión de la tarea 12

Commit `96ef864` sobre `3d5a8e5`. **Especificación: PASS. Calidad: CHANGES REQUIRED.**

El diff se limita a `control_pid.html`. El ajuste mantiene límites y cuerpos del servidor. El wrapper compartido añade CSRF. El código bloquea publicaciones concurrentes, conserva borradores, requiere `publicado_mqtt=true` para confirmar la publicación y deja pendiente la instalación en el nodo. Se conservan 4.2 % y 285 s como referencia aparte de la respuesta de autotune. Las lecturas del navegador son 15.934, 0.1359 y 1.571. La evidencia de la suite y de los estados 401/403/503 está en el informe del autor. No se repitió la suite.

- **P2 · Se vuelve brusco el ajuste de ganancias por teclado.** `control_pid.html:91,97,103` establece `step="any"` para aceptar la precisión del API, pero Chromium usa un incremento nativo de 1 al pulsar la flecha. En Ki, un solo ArrowUp pasó de 0.1359 a 1.1359, muy lejos del 0.1360 obtenido con el paso anterior 0.0001 en el mismo control. El incremento queda dentro de los límites y puede publicarse. Conservar el paso fino original de cada control sin recortar la precisión o los límites de los valores escritos y aceptados por el API. Reproducción en `/tmp/iot-design-task11/review-control.js` a 360 px contra la instancia aislada de QA.

## Seguimiento

`c99483c` sobre `f8a2b03` · **ADDRESSED**. Recupera los tres pasos originales y excluye el desajuste de paso del bloqueo de envío, preservando el rango, la validación y la precisión aceptada por el API. El repro independiente volvió a medir Ki de 0.1359 a 0.1360 con una flecha. Se repitieron en el mismo recorrido título de acceso, autocompletado, foco en error y redirección `next` de 13, sin regresiones. Diff limpio.

**Veredicto final para `96ef864` + `c99483c`: PASS de especificación y PASS de calidad.**


## task-13-review.md

# Revisión de la tarea 13

Commit `f8a2b03` sobre `96ef864`. **Especificación: PASS. Calidad: PASS.**

El diff se limita a `login.html`. Conserva los widgets vinculados de Django, CSRF y el campo oculto `next`. Usa etiquetas asociadas, mensajes de Django y los estilos compartidos. El bloque de título se renderiza con la base de 11b. Confirmé en Chromium a 360 px con Lucide bloqueado que los campos tienen autocompletado `username`/`current-password`, credenciales incorrectas enfocan el resumen de error y las correctas redirigen a `/experimentos/` indicado en `next`. El informe del autor cubre además el zoom nativo 200 %, el rechazo de destinos externos y la regresión de permisos. No se repitió la suite acreditada.


## final-qa.md

# Revisión integrada de accesibilidad, rendimiento y pulido

Modo revisión, una ronda agrupada, HEAD `fbb2039`. Se inspeccionaron las capturas de la rama raíz y se verificó la interacción en Chromium 159.0.8154.6, DPR 1, con una instancia Django que usa SQLite temporal y un publicador local simulado. Se reutilizaron las mediciones y capturas raíz. Sin cambios de producto ni nueva ejecución del detector.

## Accesibilidad y pulido

| Vista | 360×800 | 768×1024 | 1024×768 | 1440×900 |
|---|---:|---:|---:|---:|
| Panel | 0 px | 0 px | 0 px | 0 px |
| Visión | 0 px | 0 px | 0 px | 0 px |
| Control PID | 0 px | 0 px | 0 px | 0 px |
| Gemelo | 0 px | 0 px | 0 px | 0 px |
| Ensayos | 0 px | 0 px | 0 px | 0 px |
| Acceso | 0 px | 0 px | 0 px | 0 px |

La matriz mide `scrollWidth - clientWidth` global; el desplazamiento contenido en tablas sigue disponible. Las 24 combinaciones mostraron un encabezado principal y cinco enlaces de navegación. La comprobación estructural no encontró controles visibles sin nombre, ni botones o enlaces inspeccionados por debajo de 24 px de altura. No se detectaron animaciones infinitas con movimiento reducido ni elementos con `backdrop-filter` dentro del contenido principal.

- Navegación a 360 px desde Panel → Visión → Control PID → Ensayos → Acceso con foco visible y Enter. Enter abrió la tabla de muestras del Panel. Espacio en Pausa de datos actualizó `aria-pressed` y el aviso. El sondeo había poblado la tabla aun al bloquear Chart.js.
- Un usuario autenticado sin permiso de personal recibió 403 en Gemelo. El aviso apareció y el escenario anterior conservó `aria-pressed=true`. Se comprobó el estado deshabilitado de publicar una recomendación sin cálculo. Los casos de cambio de escenario, CSV, credenciales inválidas, zoom real de acceso y publicación simulada tienen evidencia específica en los informes 10, 12 y 13.
- Contraste efectivo de muestras. Acción normal 11.151:1, acción al pasar el cursor 14.793:1, campo de acceso 17.062:1, foco frente a superficie 11.372:1, error frente a superficie 9.083:1 y acción deshabilitada 7.121:1. El foco mostró contorno de 2 px. Son muestras de estados y controles representativos, sin certificación ni prueba con lector de pantalla.
- Las capturas raíz a 360 y 1440 px muestran jerarquía explícita, grupos separados y acciones de lectura accesibles en las áreas representadas. No encontré un bloqueo P0/P1 en los flujos comprobados.

## Rendimiento de laboratorio

Chart.js realizó una solicitud por carga de Panel y ninguna en las otras cinco rutas. Se observaron cero recursos de fuentes web. Con bloqueo de los tres CDN, la navegación, los encabezados y los controles inspeccionados seguían presentes a 360 px. El estilo basado en utilidades de Tailwind pierde parte de su presentación en esa condición.

Se reutilizó el protocolo comparativo raíz, Chrome 158.0.8127.36, DPR 1, tres cargas por escenario y observación de 2.2 s tras DOMContentLoaded. Las seis medianas LCP subieron y siguieron por debajo de 2.5 s. Una carga de Panel móvil alcanzó 2700 ms. El CLS máximo de Panel móvil pasó de 0.000086 a 0.026270; los otros cinco máximos después fueron cero. No hay base para atribuir las diferencias a un recurso individual ni para afirmar una mejora de LCP con estas muestras y CDN sin control de latencia.

| Ruta | Ancho CSS | LCP mediana antes → después | CLS máximo antes → después |
|---|---:|---:|---:|
| Panel | 360 | 784 → 1132 ms | 0.000086 → 0.026270 |
| Visión | 360 | 724 → 880 ms | 0 → 0 |
| Ensayos | 360 | 768 → 800 ms | 0 → 0 |
| Panel | 1440 | 860 → 952 ms | 0.000030 → 0 |
| Visión | 1440 | 952 → 1740 ms | 0 → 0 |
| Ensayos | 1440 | 768 → 864 ms | 0 → 0 |

Sin medición adicional de LCP/CLS con historial poblado, sin tráfico de campo, sin cobertura JS ni desglose comparable de bytes CDN. La comprobación de animación y blur fue de estado renderizado, sin perfilar CPU.

## Hallazgos

| Prioridad | Ubicación | Evidencia y efecto |
|---|---|---|
| P2 | `base.html:11` | Al bloquear Tailwind CDN, la asignación incondicional a `tailwind.config` provoca `ReferenceError` en las seis rutas. Continúan el HTML, la navegación familiar y los scripts posteriores. Una comprobación de la presencia del global evitaría la excepción. |
| P2 | `vision.html:484` | Con POST interceptado sin error ni respuesta, después de 30 s virtuales siguen «Procesando la imagen…», `aria-busy=true` y botón deshabilitado. El camino retoma al recibir la respuesta. Un plazo de espera o acción de cancelación permitiría recuperación cuando la comunicación queda abierta. |

## Revisión del detector existente

- Falsos positivos `gemelo-linea`, `telemetry-measure` y `telemetry-factors`. A 360 y 1440 px el navegador aplicó 16 px de separación en el lado del borde. Los separadores de medidas cambian de borde superior a borde en línea al ampliar. El texto del primer hijo queda a 17 px del origen donde el borde es superior.
- `telemetry-history` aplica 10 px de padding al propio `summary` y 44 px de altura mínima. La caja de `summary` toca el separador; su texto queda separado.
- `vision-result-media` reserva el espacio de imagen y centra su aviso. Una respuesta simulada sin imagen anotada dio separación de 72.75 px vertical y 45.30 px lateral a 360. El `img` sin `src` se mantiene oculto antes de un resultado y al faltar la imagen. Son falsos positivos en los estados medidos. El visor usa una caja de imagen sin margen interior por diseño.

Evidencia reproducible en `/tmp/iot-control-qa.nTqzKo/final-review.cjs` (ejecutado contra `http://127.0.0.1:8795`), `final-review.json` y `vision-final-state.cjs`. Capturas y datos base en `/home/rodrigo/.codex/artifacts/iot-design-2026-11-24/{before,after}/`, con detector raíz en `final-detector.json`.

## Seguimiento

El commit raíz `763cbe3` añadió la comprobación del global Tailwind. La revisión dirigida de ese cambio se realiza por separado. La evidencia de bloqueo anterior corresponde a `fbb2039`; no se duplicaron capturas, mediciones ni detector.


## final-review.md

# Revisión integrada de la interfaz

**Especificación y calidad: PASS.** Paquete `75285d2..fbb2039`, incluida la tanda final de correcciones `763cbe3`, `d45ea21`, `eb89259` y `183acdd`. Quedaron resueltos los hallazgos de la tanda, sin P0/P1 pendientes en el rango revisado.

- El diff de producto está dentro del alcance aprobado: siete plantillas y la hoja CSS compartida. Se conservan rutas, campos, permisos, CSRF, datos académicos marcados como referencia, aviso de simulación y evidencia de publicación MQTT separada de la aplicación en el nodo. La pausa y el evento del shell coinciden con sus dos consumidores. `git diff --check 75285d2 183acdd` pasó.
- En Chromium, se completaron 36 navegaciones HTTP 200 con Chart.js y Lucide bloqueados. La matriz incluyó las seis páginas a 360×800, 768×1024, 1024×768, 1440×900, 512×384 y 720×450. Cada navegación conservó los cinco destinos y el ancho global. Chart.js se solicitó una vez en la portada y cero en el resto. 512 y 720 px corresponden a comprobaciones de reflujo CSS. Las tareas 06 y 13 conservan su evidencia de zoom nativo.
- A 360 px, Tab y Enter llevaron el foco al contenido principal. El flujo comprobó el 403 real de la carga anónima, credenciales inválidas y `next` permitido para el operador, historial de 24 registros, conservación de archivo tras fallo de red, PID con recuperación y confirmación de publicación interceptada, CSRF presente, ocho registros de ensayo con fecha y hora y CSV HTTP 200. Las peticiones de publicación se interceptaron y el MQTT de la instancia de QA quedó desactivado.
- Al bloquear los tres CDN tras `763cbe3`, se mantuvieron la navegación por teclado, el reloj y la primera lectura de telemetría sin excepciones JavaScript. Las utilidades de Tailwind siguen sujetas a su CDN.
- Tras `183acdd`, se probaron por separado los vencimientos de imagen sin cabeceras y tras recibir HTTP 200 con un cuerpo JSON pendiente. A los 120.5 s virtuales, ambos devolvieron el foco y la acción, conservaron el archivo y retiraron `aria-busy`. El mensaje indicó que el resultado no se pudo confirmar e indicó consultar el historial antes de volver a enviar. La lectura de un cuerpo cancelado puede rechazar con `TypeError`; el estado del controlador identifica el vencimiento en ambas fases.

QA de esta revisión usó la misma rama raíz en la instancia aislada 127.0.0.1:8811, con SQLite y archivos sintéticos propios para autenticar al operador y enlazar los flujos. Scripts y salidas en `/home/rodrigo/.codex/artifacts/iot-design-2026-11-24/integration-review`. Las comprobaciones de proyecto y la ronda de métricas se registran en las tareas 15 y 16. La evidencia de esta revisión cubre Chromium, teclado y semántica. Lector de pantalla físico y otros motores quedan fuera de la medición.


## Cierre de hallazgos finales

Los dos P2 de final-qa.md se corrigieron en la misma tanda final: guard Tailwind y recuperación de Visión. final-review.md confirma ambos casos de vencimiento y el veredicto integrado hasta183acdd.
