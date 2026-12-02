# E3. Clasificación de imágenes foliares con MobileNetV3-Small

**Estado del comparativo legado**. Demostrativo y sin evaluación experimental acreditada.

El guion de fase 4 asigna valores fijos a exactitud, F1, latencia, FPS, parámetros y tamaño de archivo. En el CSV ilustrativo la exactitud de clasificación se guarda bajo el nombre `mAP50`. Para una evaluación futura esa métrica debe registrarse bajo su propio nombre. [Guion de salida](../../scripts/ejecutar_fase4_evaluacion_vision.py).

La clasificación asigna una categoría a la imagen. La evaluación foliar principal propuesta requiere localizar hojas sintomáticas y vincular los avisos con observaciones expertas. [Protocolo de captura](../../docs/protocolo_captura_y_etiquetado.md).
