# design-audit

Método: código, sin inspección visual del auditor. Agente audit_design.

|P|archivo:línea|Evidencia/impacto|Propuesta|
|---|---|---|---|
|P0|gemelo_digital.html:257|Campos ausentes abortan actualización; contrato verificado en services.py.|Usar campos existentes; humedad exterior no disponible.|
|P0|base.html:51|Única navegación con hidden md:flex.|Enlaces HTML disponibles a todos los anchos.|
|P1|control_pid.html:19; vision.html:131,206|Online fijo y demostración sin marca persistente visible.|Origen explícito, sin afirmar conexión de hardware.|
|P1|index.html:55,143,232|Riesgo cambia mientras borde/luz/SHAP quedan del render inicial.|Actualizar todas las representaciones desde misma muestra.|
|P1|index.html:198,208|% y °C comparten eje vertical.|Escala propia rotulada de punto de rocío.|
|P1|vision.html:105,129|Resultado pequeño y recorte de imágenes, original disponible no mostrado.|Inspección completa y proporción conservada.|
|P2|base.html:30; experimentos.html:113|Blur repetido, texto minúsculo y TeX literal; impacto visual por confirmar.|Superficies sobrias y notación legible.|

Preservar aviso común de simulación, valores/unidades/consignas y exportación CSV.
