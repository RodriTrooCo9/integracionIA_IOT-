# Protocolo propuesto de captura y etiquetado foliar

La evaluación visual prevista se realizará en papa Waycha en el campus Achachicala. Las dos clases propuestas son **tizón tardío** y **tizón temprano** como categorías de compatibilidad visual. La identificación constituye una señal para inspección y requiere una referencia fitopatológica independiente. La adquisición, las anotaciones, el tamaño del conjunto y la evaluación de campo quedan pendientes. [Estado de la investigación](estado_investigacion_y_evidencia.md).

## Unidad de anotación y clases

| ID propuesto | Clase | Unidad anotada |
| --- | --- | --- |
| `0` | `tizon_tardio` | Caja ceñida a la hoja sintomática visible, si la referencia experta indica compatibilidad. |
| `1` | `tizon_temprano` | Caja ceñida a la hoja sintomática visible, si la referencia experta indica compatibilidad. |

Se propone una caja por hoja sintomática visible y evaluable. Las imágenes sanas se incorporan como negativos sin cajas de las clases de interés. El equipo anotador registra por separado la incertidumbre, las oclusiones y las imágenes no evaluables. Los casos ambiguos requieren revisión experta antes de ingresar como referencia. La unidad del análisis temporal se propone como planta–clase, con hora documentada de captura, aviso e inspección. Una misma hoja o planta fotografiada repetidamente puede aportar mediciones longitudinales.

La implementación histórica incluye seis clases, en orden `tizon_tardio`, `tizon_temprano`, `hoja_sana`, `mosca_minadora`, `pulgon` y `polilla_papa`. El cargador actual valida esa lista exacta y requiere pesos compatibles. La propuesta de dos clases requerirá ajustar el modelo y su integración antes de evaluar la configuración de campo. Las trampas y sus insectos corresponden al alcance legado. [Configuración YOLO](../data/data.yaml) y [servicio de visión](../server/app/services/vision_service.py).

## Captura y trazabilidad

- Asigna identificadores persistentes a módulo, planta, sesión, cámara e imagen. Conserva la imagen original, la fecha y hora de origen, el operador, la configuración de captura y el origen de la imagen.
- Procura distancia y ángulo consistentes, iluminación difusa y enfoque verificable. Registra cambios de posición, escala y exposición. Conserva diversidad de condiciones representativas, con anotación de reflejos, oclusiones y desenfoque.
- En cada revisión de referencia registra clase, unidad delimitada, certeza y fecha de inspección. Conserva al experto ciego a la salida del detector durante la preparación de la referencia. Resuelve discrepancias y archiva la versión de etiquetas.
- Congela pesos, versión, umbral y configuración de inferencia al iniciar la prueba final. Conserva alertas, falsos avisos, omisiones y casos sin referencia confirmable. Calcula oportunidad de aviso solo cuando ambas marcas temporales sean trazables y se refieran al mismo caso.

El formato YOLO usa una fila `<class_id> <x_center> <y_center> <width> <height>` por caja, con coordenadas normalizadas entre 0 y 1. Una imagen negativa tendrá un archivo de anotación vacío. La cobertura de la unión de cajas sobre la imagen es un indicador geométrico. Estimar severidad foliar exige delimitar el área lesionada y el área foliar o contar con una escala agronómica independiente.

## Separación de entrenamiento, validación y prueba

1. Deduplica imágenes antes de partir el conjunto. Preserva el origen y la filiación de cada imagen y cada derivado.
2. Asigna grupos completos a una sola partición según procedencia, planta y sesión. Agrupa también hojas, secuencias consecutivas, exposiciones repetidas y capturas de un mismo evento que puedan compartir información. Mantén recortes, mosaicos y aumentos en la partición de sus originales. Aplica aumentos únicamente en entrenamiento.
3. Las proporciones 70/15/15 son una referencia sujeta al número y a la composición de grupos independientes. Documenta el reparto efectivo y sus limitaciones. Separa la prueba local antes del ajuste del modelo y evita reutilizarla para elegir pesos o umbrales.
4. Si se usan datos abiertos, registra origen, licencia y finalidad. El material de laboratorio puede servir para entrenamiento auxiliar. Evalúa transferencia al recinto con capturas locales trazables separadas. El script de preparación genera ejemplos sintéticos y no acredita esta partición para imágenes reales. [Preparación de imágenes sintéticas](../scripts/preparar_dataset_vision.py).
