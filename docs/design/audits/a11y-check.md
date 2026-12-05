# a11y-check

Método: código y Chrome local; árbol de accesibilidad, Tab/Shift+Tab/Espacio/Enter y respuestas interceptadas. Agente audit_a11y. Ubicaciones relativas a web/dashboard/templates/dashboard/.

|P|archivo:línea|Evidencia|Corrección|
|---|---|---|---|
|P0|base.html:51|Navegación ausente a 320/360 CSS px; pérdida de funcionalidad (1.4.10).|Navegación adaptable.|
|P1|control_pid.html:40; vision.html:38|Controles sin nombre o nombre diferente de etiqueta visible.|Asociar nueve etiquetas y ayudas.|
|P1|vision.html:50|SAHI tiene foco pero capturas antes/después idénticas.|Foco visible en interruptor.|
|P1|index.html:84,97|Canvas sin nombre ni alternativa temporal.|Nombres y alternativa con series/unidades/tiempos.|
|P1|vision.html:188|Progreso y resultado sin región de estado; foco termina en BODY.|Feedback persistente y gestión de foco.|
|P1|gemelo_digital.html:222|401 de visitante sin rechazo visible; sin aria-pressed.|Error accesible y selección semántica.|
|P1|base.html:6; login.html:4|Login muestra título vacío antes del separador.|Título descriptivo.|
|P1|base.html:70; index.html:264; gemelo_digital.html:292|Pulso infinito con reduce; actualizaciones sin pausa.|Reducir movimiento y permitir pausa visible.|
|P1|login.html:6; base.html:91; control_pid.html:78; vision.html:61; experimentos.html:17|Contraste medido: campos login 1.095:1; pie 4.239:1; setpoints/exportar 3.768:1; ganancias 3.185:1; CTA visión 3.768–2.489:1.|Pares explícitos con ≥4.5:1.|

Pendiente: lector de pantalla completo, contraste de todos los estados y fondos translúcidos, objetivos táctiles con excepciones. No es certificación WCAG.
