# E2. Detección en trampas cromáticas con SAHI

**Estado del comparativo legado**. Demostrativo y fuera de la evaluación foliar principal.

Los valores publicados de recall, mAP, latencia y mejora relativa proceden de constantes del guion de fase 4. El servicio admite SAHI con cortes de 320 × 320 píxeles y solapamiento de 0,20 cuando las dependencias y pesos compatibles están disponibles. El servicio no fija el NMS de 0,45 descrito en la configuración histórica. [Guion de salida](../../scripts/ejecutar_fase4_evaluacion_vision.py) y [servicio de inferencia](../../server/app/services/vision_service.py).

Un comparativo futuro requeriría inferencia estándar y por cortes sobre las mismas imágenes de trampas independientes, con anotaciones expertas, artefactos de predicción y mediciones de latencia trazables.
