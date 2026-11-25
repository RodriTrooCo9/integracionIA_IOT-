# Mejora de diseño de AgriControl IoT–IA

Estado: **propuesta pendiente de aprobación**. Fecha local: 24 de noviembre de 2026, America/La_Paz.

## Intención y contexto

Mejorar la lectura, navegación y respuesta de toda la web existente de la tesis. El usuario prioriza imágenes/datos, despliegues y gráficas, pide minimalismo y establece una aprobación del plan antes de implementar. Tras la primera pregunta sin respuesta específica, indicó «prosigue»: se preparan documentos y skills con las incertidumbres visibles; esto no se trata como aprobación de cambios de interfaz.

El público principal sigue sin confirmar. La propuesta del agente sirve a visitantes de la demostración y operadores ya contemplados por el proyecto, sin añadir roles o permisos. El registro de imágenes se corresponde con `/vision/`; «despliegues» no tiene una superficie existente identificada y queda fuera de cualquier nueva funcionalidad hasta aclararlo.

## Evidencia del repositorio

| Área | Implementación actual | Consecuencia para el trabajo |
| --- | --- | --- |
| Shell compartido | `web/dashboard/templates/dashboard/base.html` | Punto común de navegación, estilos, librerías, marca y aviso de demostración. |
| Gráficas | `index.html`, Chart.js, sondeo cada 3 s | Mantener simulación explícita, lectura numérica y estabilidad del layout. |
| Imágenes | `vision.html`, carga e historial de 24 detecciones | Priorizar inspección, estados de carga/error y dimensiones reservadas. |
| Control | `control_pid.html` y APIs autenticadas | Conservar restricciones y distinguir publicación de aplicación en el nodo. |
| Simulación | `gemelo_digital.html`, sondeo cada 2 s | Mantener perturbaciones y su significado; movimiento reducido sin perder estado. |
| Ensayos | `experimentos.html`, tabla y exportación CSV | Favorecer comparación, lectura de métricas y scroll contenido. |
| Acceso | `login.html`, formularios Django | Conservar errores, CSRF y destino tras autenticación. |
| Sistema visual | Tailwind por CDN, configuración verde inline, `.glass-panel` | No hay tokens CSS compartidos ni hoja de estilos del dashboard. |
| Verificación | Pytest, `manage.py check`, flake8, CI Python | No hay build frontend ni scripts npm; no inventar esos comandos. |

Hallazgos estáticos iniciales: navegación con `hidden md:flex` sin alternativa móvil; campos sin asociación explícita a sus etiquetas; canvas sin alternativa textual; librerías cargadas globalmente; imágenes históricas sin `loading` ni dimensiones HTML; uso repetido de transparencias, sombras y texto de 9–11 px. Son indicios para verificar, no una auditoría de navegador completada.

## Enfoques considerados

1. **Refinar el sistema actual, recomendado por el agente.** Mantener Django, rutas, tema oscuro y verde; simplificar superficies, centralizar valores repetidos y corregir navegación, estados y legibilidad. Reduce el riesgo y permite commits pequeños. Conserva como limitación el compilador Tailwind por CDN durante esta intervención.
2. **Reescribir los estilos y todas las plantillas.** Podría eliminar Tailwind por CDN sin una nueva dependencia, pero amplía mucho el diff y la verificación funcional; se pospone como iniciativa independiente si el coste de CDN resulta prioritario.
3. **Cambiar de framework o librería de componentes.** Aumenta migración y dependencias; no encaja con la restricción ni con la necesidad de preservar el prototipo.

No hubo una elección explícita entre estas alternativas. El enfoque 1 es la propuesta que el usuario revisará junto con el plan.

## Dirección propuesta

- Modo de uso: operar; apoyar la explicación científica mediante estructura y datos legibles.
- Conservar tema oscuro y acento verde de AgriControl. Reservar ámbar, rojo y azul para significados consistentes; no comunicar estados solo por color.
- Usar superficies opacas, bordes discretos y espacio entre secciones. Reservar tarjetas para agrupaciones que realmente lo necesiten; tablas y registros deben permitir comparar.
- Elegir una pila tipográfica local de sistema por familiaridad en controles y ausencia de nuevas descargas. Usar números tabulares para medidas y reloj; definir jerarquía tipográfica legible, sin añadir una fuente remota.
- Centralizar tokens semánticos de superficie, texto, borde, acción, estado, foco, espaciado, radios y movimiento en `web/static/dashboard/dashboard.css`. Migrar patrones repetidos sin intentar convertir cada clase Tailwind en un token.
- Reutilizar las dos gráficas y las imágenes reales del proyecto; no generar imágenes decorativas ni inventar métricas de investigación.
- Mantener todas las rutas disponibles a 360 px. Proponer navegación adaptable con enlaces HTML accesibles aun cuando falle una librería de iconos.
- Sustituir avisos bloqueantes por mensajes contextuales accesibles solo donde pueda conservarse fielmente el resultado del endpoint y la recuperación de errores.

Estos puntos son decisiones propuestas del agente, no hechos de marca confirmados. `PRODUCT.md` distingue hechos, restricciones e incógnitas. No se crea `DESIGN.md` describiendo un sistema como implantado antes de que exista.

## Alcance y límites

**Incluido:** shell, las seis páginas existentes, diseño de datos/imágenes/gráficas, accesibilidad, adaptación, carga de recursos existentes y estados de interfaz. Crear las siete skills solicitadas y ejecutar posteriormente sus auditorías mediante subagentes.

**Fuera de alcance:** un gestor nuevo de datasets o despliegues; diseño de Grafana, administrador Django y servicios externos; cambios de datos científicos, firmware, modelos, permisos o protocolos; dependencias nuevas; publicación externa.

Restricciones globales:

- No añadir dependencias sin autorización explícita.
- Mantener AgriControl IoT–IA y el contexto de papa / La Paz.
- Mantener avisos de simulación y el significado de los resultados y órdenes.
- No cambiar contenido legal, permisos, CSRF, lógica PID ni contratos de API.
- No modificar datos persistentes de operación ni enviar órdenes a hardware durante QA.
- Implementar cambios pequeños y reversibles; un responsable por archivo en cada oleada.

## Criterios de aceptación

1. Todas las rutas actuales siguen disponibles; la navegación funciona mediante teclado y a 360, 768, 1024 y 1440 px.
2. No hay overflow horizontal global; tablas e imágenes conservan contenedores adecuados. Revisar también zoom al 200 %.
3. Texto normal con contraste mínimo 4.5:1; texto grande y controles/gráficos relevantes con 3:1 cuando aplique. Foco visible y no oculto; etiquetas y alternativas textuales verificadas. Objetivo de área táctil: 44 × 44 px, distinguiéndolo del mínimo AA de 24 × 24 px y sus excepciones.
4. `prefers-reduced-motion` reduce animaciones no esenciales y conserva los indicadores de carga y estado. Los cambios de medidas no se anuncian cada segundo a lectores de pantalla.
5. Las imágenes del historial reservan espacio; solo las que estén fuera del primer viewport usan carga diferida. No retrasar la imagen LCP.
6. Chart.js deja de cargarse en páginas que no contienen gráficas. La indisponibilidad de iconos no impide navegar; un fallo de gráficas mantiene disponibles valores y aviso de error.
7. Los mensajes de publicación MQTT siguen indicando que la aplicación por el nodo no está confirmada. Los errores de red/autorización no muestran éxito ni borran entradas del usuario.
8. Se ejecutan la suite existente, flake8, comprobación Django y comprobaciones de estáticos. No se declara un build frontend inexistente.

## Medición y límites

Registrar antes y después bajo el mismo navegador, viewport, perfil de CPU/red, estado de caché, datos y sesión. Para LCP/CLS de laboratorio, usar tres cargas por superficie representativa y reportar mediana de LCP y máximo CLS observado; conservar los valores individuales. Objetivos orientativos: LCP ≤ 2.5 s y CLS ≤ 0.1, sin afirmar que son resultados de campo.

Medir también solicitudes/bytes por recurso, carga de Chart.js por ruta, dimensiones y carga de imágenes, defectos de teclado/etiquetas, pares de contraste y overflow por ancho. No inferir CSS/JS no usado sin coverage. Si faltan navegador, herramientas o datos reproducibles, registrar «no medido» y la limitación, sin instalar dependencias.

Primera inspección visual en una ronda agrupada; corrección agrupada; una confirmación posterior como máximo. El pase final `polish-pass` se integra en esas rondas. El detector de Impeccable se ejecuta una sola vez sobre el markup cambiado al terminar, conforme al contexto cargado.

## Ejecución y revisión

El plan se guarda en `docs/plans/design-improvement.md`. Tras su aprobación: cinco auditorías de solo lectura, una por skill, en oleadas de hasta tres subagentes por el límite de cuatro agentes totales. Consolidar por causa e impacto/esfuerzo. Un implementador por grupo de archivos, con revisores distintos; los implementadores pueden trabajar en paralelo únicamente sobre archivos disjuntos y una base común de tokens ya integrada. Revisión de cumplimiento y de calidad antes de integrar cada tarea.

El checkout actual ya es un worktree enlazado y está en HEAD separado. Usar `using-git-worktrees` antes de implementar; no crear un worktree redundante. Crear una rama `codex/` si el entorno lo permite; cada implementador debe tener rama/worktree aislado para su grupo y la propiedad de archivos debe permanecer explícita. No hacer push ni publicar como efecto lateral.

## Decisiones abiertas

- Público principal y contexto de uso predominante.
- Qué significa «despliegues» y dónde se consulta hoy, si existe fuera de este repo.
- Procedencia verificable de métricas académicas fijas en las pantallas; no cambiarlas durante esta mejora sin evidencia.
- Cualquier cambio de tema, marca o tipografía externa requeriría revisar esta propuesta.
