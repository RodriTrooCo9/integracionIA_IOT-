# responsive-qa

Método: Chrome; 24 cargas HTTP 200 a 360×800, 768×1024, 1024×768 y 1440×900 CSS px, DPR1. Zoom Chrome nativo 200%: seis rutas a 720×450 y 512×384 CSS px, DPR2. Agente audit_responsive.

|Ancho|Overflow global|Navegación|Hallazgo|
|---|---|---|---|
|360|0|0/5 enlaces|Métricas gemelo +72px dentro del esquema; tablas con scroll contenido.|
|768|0|5/5|Enlaces exceden 6px arriba y 5px abajo de cabecera.|
|1024|0|5/5|Tabla ensayos 910→913px.|
|1440|0|5/5|Tablas caben.|
|720/512 al 200%|0|0/5|Gemelo +21px a 512 CSS px.|

P1: base.html:51 navegación perdida; gemelo_digital.html:107 métricas superpuestas; index.html:67 recomendación truncada en los cuatro anchos (183–307px disponibles, 435px requeridos).

P2: base.html:40 cabecera apretada; experimentos.html:76 scroll sin foco/nombre; control_pid.html:43,174, vision.html:50, base.html:74 y login.html:6 controles inferiores al objetivo 44px. Aplicar 84×28px, SAHI 44×24px, Admin 32×32px, campos login 231×24px. No concluir AA sin excepciones aplicables.

Títulos largos y archivo sintético de 126 caracteres no causaron overflow global. Pendientes estados autenticados/poblados, selector móvil real y otros navegadores.
