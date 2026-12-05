# Auditoría consolidada y mapa de ejecución

Cinco agentes independientes de solo lectura: design, a11y, responsive, perf y copy. Informes individuales en audits/. Se unificaron hallazgos por causa, no sumando duplicados. Antes visual guardado antes de editar UI.

|ID|Prioridad|Causa / impacto|Archivos|Tareas|Esfuerzo|
|---|---|---|---|---|---|
|N1|P0|Navegación desaparece en móvil/zoom|base|06|Bajo|
|G1|P0|Consumidor de gemelo usa campos inexistentes; detiene actualizaciones|gemelo|10|Bajo|
|C1|P0 condicionado|Chart.js indisponible aborta sondeo|index|11|Bajo|
|A1|P1|Controles sin etiqueta/foco/contraste; login1.095:1|base/CSS,PID,visión,login|05–08,12–13|Medio|
|A2|P1|Canvas sin alternativa temporal|index|11|Medio|
|A3|P1|Sin pausa de actualizaciones, pulso ignora reduce|base,index,gemelo|07,10–11|Medio|
|U1|P1|Rechazo401 y resultados/carga sin feedback persistente|visión,PID,gemelo|08,10,12|Medio|
|U2|P1|Etiquetas aparentan hardware en vivo o SHAP real; campos nota ausentes|index,PID,visión,gemelo|08,10–12|Medio|
|D1|P1|Estado visual de riesgo/explicación queda antiguo y recomendación truncada|index|11|Medio|
|D2|P1|% y °C comparten eje sin escala adecuada|index|11|Bajo|
|R1|P1|Métricas del esquema se superponen|gemelo|10|Medio|
|I1|P1|Imágenes recortadas/original disponible oculto; demo sin marca visible|visión|09|Medio|
|P1|P2|Chart.js se descarga sin uso en5 rutas|base,index|07,11,11b|Bajo|
|P2|P2|Historial eager; coste sin medir en BD vacía|visión|09,16|Bajo|
|V1|P2|Exceso de blur/marcos, texto pequeño, TeX literal, controles pequeños|CSS y páginas|05–13|Medio|
|T1|P2|Tabla con scroll difícil por teclado y JSON diminuto|ensayos,PID|10,12|Bajo|
|F1|P1|Localización española vacía ganancias number y altera valores range|PID|12|Bajo|
|E1|Pendiente de fuente|Cifras académicas fijas difieren de agregado QA|ensayos|10:solo distinguir bloque fijo|Sin alterar cifras|

## Normalización propuesta (tokens-normalize)

Impeccable4.3.1 no publica normalize; se usan criterios de extract. Centralizar en web/static/dashboard/dashboard.css, ubicación aprobada.

|Rol actual|Token|Consumidores / excepción|
|---|---|---|
|Fondos slate, glass-panel|--ui-bg;--ui-surface|Shell y paneles opacos; no duplicar marcos interiores.|
|Textos secundarios slate400/500|--ui-muted|Metadatos y pie; estados de riesgo conservan su semántica.|
|Verde de marca/acción|--ui-accent|Acciones con texto oscuro; no mezclar con riesgo solo por color.|
|Bordes/foco|--ui-border;--ui-focus|Campos, navegación y controles.|
|p4/p5/p6,gap repetidos|--ui-space-*|Patrones compartidos; excepciones locales del esquema justificadas.|
|rounded y sombras repetidos|--ui-radius-*|Paneles/grupos; sin sombra decorativa repetida.|
|transition-all/pulse|--ui-motion-*|Transiciones específicas; reduce conserva feedback.|

Pares candidatos calculados antes de render: texto#edf5ef/superficie#111e18=15.464:1; secundario#b3c7bb/superficie=9.654:1; texto#0b2416/acción#91e7af=11.151:1. Confirmar colores efectivos y todos los estados al integrar.

## Decisiones de ejecución

- Añadir pausa compartida en A07: dataset updatesPaused y evento agricontrol:updates documentados en contrato; C/E consumen. Requerida por auditoría, sin cambiar servidor ni sensores.
- Corregir nombres/campos de consumidores y etiquetar reglas demostrativas según API; no inventar SHAP, humedad exterior o estados activos.
- Mantener cifras académicas sin recalcular: identificar bloque estático y registrar fuente pendiente.
- Aliasing temporal de glass-panel a ui-panel mantiene páginas funcionando durante migración gradual; no reescribir todas las utilidades Tailwind.
- Un propietario por archivo; A integrado antes de B–E. Revisión tras cada tarea y revisión final de rama.

Hallazgo adicional del coordinador, antes de tarea12: atributos de ganancias15,934/0,1359/1,571 generan value vacío y valueAsNumber=NaN en Chrome. La corrección se limita a serializar valores numéricos HTML sin localización, manteniendo idioma y API.
