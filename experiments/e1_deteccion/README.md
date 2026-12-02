# E1. Comparación de detectores de objetos

**Estado del comparativo legado**. Demostrativo, sin evaluación experimental acreditada.

El guion de fase 4 usa valores fijos de mAP, precisión, sensibilidad, F1, latencia, FPS, parámetros y tamaño de archivo. La matriz de confusión también se fija en el código. Los valores de YOLOv8n, YOLO11n y Faster R-CNN ilustran el formato de comparación y carecen de predicciones, anotaciones y mediciones asociadas. La selección de YOLO11n en el guion es una decisión demostrativa. [Guion de salida](../../scripts/ejecutar_fase4_evaluacion_vision.py).

Para evaluar la vigilancia foliar prevista, documentar el conjunto de prueba agrupado e independiente, pesos y versiones, referencia experta, criterios de correspondencia por IoU, umbrales, precisión, sensibilidad, mAP y errores por clase. Registrar equipo CPU, resolución, tamaño de lote, calentamiento y alcance de la medición de latencia. [Protocolo de captura](../../docs/protocolo_captura_y_etiquetado.md).
