# Sistema visual de AgriControl IoT–IA

Implantado en la mejora de noviembre de 2026. Contexto de producto en PRODUCT.md; mediciones y límites en docs/design/.

## Uso e identidad

Panel operativo en español para explicar y manejar la tesis. Tema oscuro verde, superficies opacas y tipografía local de sistema; números tabulares. Mantener marca, contexto de papa/La Paz, avisos de simulación y significado real de confirmación MQTT.

## Fundamentos

Fuente central: web/static/dashboard/dashboard.css. Tokens --ui-bg #0b1210, --ui-surface #111e18, --ui-text #edf5ef, --ui-muted #b3c7bb, --ui-accent #91e7af, --ui-action-text #0b2416, --ui-focus #f2ce7e. Espaciado, radios y movimiento definidos allí. Las páginas usan patrones especializados en page_head sin modificar el contrato común.

Paneles ui-panel (alias temporal glass-panel), acciones ui-action, feedback ui-feedback y datos ui-data. Conservar excepciones semánticas de riesgo y series; no introducir gradientes decorativos, vidrio o tarjetas interiores repetidas.

## Comportamiento

Navegación HTML a todos los anchos y enlace para saltar al contenido. Foco visible, campos con etiquetas y errores vinculados. Pausa compartida mediante dataset updatesPaused y evento agricontrol:updates; los consumidores omiten sondeos ocultos/pausados y limitan concurrencia. Movimiento reducido conserva información de estado.

Chart.js solo en portada; fallo de librería no bloquea datos. Tabla de últimas 20 muestras con series/unidades/tiempos. Humedad% y rocío°C tienen escalas separadas.

Medios de Visión solo para operadores activos; metadatos públicos conservados. Proporción reservada, imagen completa, prioridad inmediata dentro del viewport, lazy fuera y aviso/foco recuperable ante 404.

## Límites

Se conserva Tailwind por CDN; no se añadieron dependencias. No se declara certificación WCAG ni rendimiento de campo. Las cifras científicas fijas son referencias separadas de datos calculados. Público principal y una posible superficie de despliegues quedan por definir.
