# perf-check

Método: Chrome local 1280×720 DPR1, anónimo; mediciones diagnósticas, no benchmark antes/después. Agente audit_perf.

|P|archivo:línea|Evidencia|Corrección|
|---|---|---|---|
|P0|gemelo_digital.html:257|Cinco GET200 a 2s, cinco errores toFixed; interior/actuadores quedan --.|Consumir calefactor_pct, extractor_pct y bomba_riego; no inventar humedad exterior.|
|P0 condicionado|index.html:171|Con Chart.js503: ReferenceError y cero sondeos tras10.5s.|Independizar gráficas opcionales de actualización numérica.|
|P2|base.html:26|Ensayos descarga Chart.js sin canvas:62,499B transferidos;212,619B decodificados.|Solo cargar en portada.|
|P2|vision.html:129|Hasta24 imágenes eager; h-32 ya reserva altura; BD vacía, impacto no medido.|Lazy solo bajo primer viewport.|
|P2|gemelo_digital.html:292; index.html:256|Posible solapamiento con latencia; blur coste no medido.|Guardia de sondeo y limitar trabajo oculto.|

Gemelo: cuerpo959–960B y4.3–6.0ms en local; no representa red real. Cero fuentes web observadas. Tailwind/Lucide redirigen302→200; sus bytes de Resource Timing=0 no equivalen a cero transferencia por opacidad entre orígenes. LCP/CLS y coverage fuera de esta comprobación puntual.
