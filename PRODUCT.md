# Producto

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

El repositorio contempla visitantes del panel de demostración y operadores autenticados con permiso de personal para enviar órdenes. El usuario solicita mejorar toda la web de la tesis.

Pendiente de confirmar: quién es el público principal y si prima la operación cotidiana, la revisión científica o la defensa ante un tribunal. Orientar la primera propuesta a operar y explicar la tesis es una decisión provisional del agente, no una preferencia confirmada del usuario.

## Product Purpose

Visualizar y manejar el prototipo IoT–PID–IA para regulación microclimática y detección de plagas en papa bajo invernadero, situado en el contexto de La Paz, Bolivia. Permitir interpretar gráficas, revisar imágenes y detecciones, ajustar controles autorizados, explorar el gemelo digital y consultar ensayos E1–E8.

## Operating Context

- Frontend Django con plantillas HTML y JavaScript integrado; FastAPI, MQTT, SQLite, InfluxDB y Grafana forman parte del sistema de tesis.
- Las gráficas del panel Django muestran un gemelo simulado y están identificadas como demostración. No equivalen a la telemetría real de Grafana.
- Publicar una orden en MQTT no confirma que el nodo la recibió o la aplicó.
- Las imágenes subidas y las órdenes requieren autorización; la inferencia demostrativa no debe accionar el supervisor.

## Capabilities and Constraints

- Superficies existentes: `/`, `/control-pid/`, `/vision/`, `/gemelo-digital/`, `/experimentos/`, `/accounts/login/` y acceso al administrador Django.
- `/vision/` incluye carga de imágenes y un historial de hasta 24 detecciones; no es actualmente un gestor general de datasets.
- No existe una ruta de despliegues en `web/dashboard/urls.py`. El significado de «despliegues» queda pendiente; no añadir una sección nueva sin definir su función y datos.
- No añadir dependencias sin preguntar. Conservar las funcionalidades y realizar cambios mínimos, reversibles y con commits pequeños.
- El usuario exige aprobar el plan de `docs/plans/design-improvement.md` antes de implementar la interfaz.
- No cambiar protocolos, autenticación, CSRF, reglas de inferencia, lógica PID, firmware ni contenido legal como parte del rediseño.

## Brand Commitments

Nombre existente: **AgriControl IoT–IA**. Contexto visible: papa, invernadero, La Paz y 3600 m de altitud. El usuario pide minimalismo y rechaza gradientes morados por defecto, tarjetas idénticas anidadas, exceso de glassmorphism y tipografías elegidas sin criterio.

La propuesta preserva el nombre y los acentos verdes existentes. No hay un manual de marca confirmado. Voz propuesta: español claro, preciso y sobrio, con términos científicos conservados y explicaciones breves cuando ayuden a interpretar una acción.

## Evidence on Hand

- `README.md`: propósito y límites de la demostración.
- `agents.md`: arquitectura de control jerárquico.
- `web/dashboard/templates/dashboard/`: siete plantillas, incluida la base común.
- `web/dashboard/views.py`, `services.py` y `models.py`: capacidades, datos y estados existentes.
- `tests/` y `.github/workflows/ci.yml`: verificaciones actuales.

Las mediciones de laboratorio LCP/CLS, contraste y comprobaciones de navegador de esta intervención están en docs/design/after.md, con sus límites. Las cifras académicas presentes en las plantillas no constituyen nuevas mediciones de este trabajo; preservar su contenido y señalar dudas sobre su procedencia sin reemplazarlas por resultados inventados.

## Product Principles

1. Mostrar el origen y los límites de los datos antes de extraer conclusiones.
2. Facilitar la lectura y comparación de imágenes, valores y ensayos.
3. Describir las órdenes según su confirmación real, sin prometer ejecución.
4. Reducir ruido visual sin ocultar funciones ni contexto científico.

## Accessibility & Inclusion

Objetivos solicitados: contraste WCAG AA, foco visible, navegación por teclado, semántica, nombres accesibles, alternativas a contenido visual y respeto a `prefers-reduced-motion`. Revisar anchos de 360, 768, 1024 y 1440 px. No se ha confirmado una necesidad individual de accesibilidad ni se declara conformidad certificada.
