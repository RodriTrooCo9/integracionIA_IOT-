# Nota de trabajo para revisión del Capítulo III

Fecha de revisión: 12 de noviembre de 2026. La referencia académica es el borrador de tesis indicado por el autor. Se consultaron sus párrafos, ocho tablas y figuras, junto con la [bitácora de hardware](bitacora_hardware.md) y sus enlaces. No se encontró un archivo identificado como perfil de tesis en el directorio de tesis disponible. La copia editable se encuentra en [tesis_con_capitulo_III.docx](../capitulos/tesis_con_capitulo_III.docx).

## Ampliación y verificación de extensión

La versión ampliada desarrolla las secciones 3.1 a 3.7 con dos figuras y cuatro tablas incorporadas. En la renderización de control, el Capítulo III ocupa 35 páginas, de la 99 a la 133, y la bibliografía comienza en la página siguiente. La paginación puede variar al actualizar los índices o abrir el documento en otra versión de Word. Se conservaron los márgenes y las dimensiones de página del borrador y se verificó que los elementos originales del cuerpo permanecieran en su orden. Las indicaciones para imágenes aún no producidas se mantienen como notas de trabajo en los lugares propuestos.

## Discrepancias que requieren decisión

| Asunto | Formulación del borrador | Estado del repositorio y evidencia | Dato o decisión pendiente |
|---|---|---|---|
| Arquitectura de visión | El tercer objetivo menciona YOLO26; la matriz de operacionalización menciona YOLOv8. | El entrenamiento previsto y la ruta del servidor apuntan a YOLO11n. No se han encontrado pesos propios en `data/models/`. | Autor y asesor deben acordar la arquitectura, la versión del modelo y la procedencia de sus pesos y evaluación. |
| Clases visuales | Se destacan tizón tardío y mosca blanca. | El [dataset configurado](../../data/data.yaml) contiene tizón tardío, tizón temprano, hoja sana, mosca minadora, pulgón y polilla de papa; no contiene mosca blanca. | Decidir taxonomía y reunir imágenes y anotaciones expertas para cada clase incluida. |
| Regulación de humedad | El borrador propone un segundo PID de HR. | El [firmware](../../firmware/esp32_control/src/main.cpp) implementa histéresis del humidificador y extracción adicional. | Decidir con el asesor la estrategia que se implementará y evaluará. |
| Humedad del sustrato | La matriz pide contenido volumétrico % VWC respaldado por gravimetría. | Se publican ADC y porcentaje relativo con extremos provisionales. | Obtener muestras del sustrato, masas húmedas y secas, volumen, curva y validación independiente. |
| Bomba y calefacción | La introducción contempla riego y el alcance destaca extracción y nebulización. | La bomba permanece apagada y existe un canal de calefacción. | Definir alcance final, actuadores, tipo de carga y protecciones. |
| Estado de control y alerta | El estudio plantea el sistema integrado en operación. | Hay compilación y pruebas con servicios y muestras sintéticas. El backend no correlaciona el acuse del nodo, no se ha comprobado la visualización gráfica ni la inferencia y alerta con pesos propios. | Completar y registrar los recorridos con nodo, instrumentos y modelo disponibles antes de afirmar aplicación o desempeño. |
| Lugar y periodo | La portada sitúa la tesis en La Paz, Bolivia, en 2026; el alcance indica laboratorio. | La revisión informática se ejecutó en el worktree el 12-11-2026. No existe ficha del montaje físico. | Confirmar recinto, dirección, dimensiones, fecha de montaje, periodo de ensayos y número de plantas. |
| Diseño cuasiexperimental | Se propone comparar manejo manual y automatizado mediante periodos apareados. | Los periodos y resultados físicos aún no están registrados. La simulación On/Off–PID examina un aspecto técnico separado. | Definir unidad, duración, número de parejas, orden, criterios de comparabilidad, perturbaciones, referencias y banda de tolerancia. |
| Muestreo y referencia | La matriz establece disponibilidad ≥ 98 %, latencia ≤ 5 s, F1 ≥ 0,85, mAP@0,5 ≥ 0,80 y alerta ≤ 30 min. | Son metas propuestas; las pruebas registradas no establecen su cumplimiento en el invernadero. | Confirmar instrumentos, sincronización, denominadores y medición de severidad ≤ 5 % mediante referencia válida. |

## Figuras incorporadas

- **Figura 2. Arquitectura preliminar del sistema integrado.** Se reprodujo la Figura 1 del borrador en la sección 3.3 para describir los flujos previstos. La leyenda y el texto identifican que riego, captura automática y alerta integrada requieren comprobación.
- **Figura 3. Comparación ilustrativa de control On/Off y PID en simulación.** Procede de `thesis/figuras/fig_comparativa_onoff_vs_pid.png`, con implementación de simulación en `scripts/ejecutar_fase2_identificacion_pid.py`. Se utiliza para explicar variables del ensayo técnico. Las curvas no constituyen resultados físicos y faltan los datos crudos de entrada correspondientes en el worktree.

## Figuras propuestas y datos necesarios

Las siguientes indicaciones aparecen en los lugares correspondientes del capítulo. Se numerarán al incorporarse y se añadirán fuente, fecha y referencia en el texto.

1. **Sección 3.1.** Croquis o fotografía de la ubicación y entorno del módulo. Requiere dirección autorizada, orientación, dimensiones, fecha y autor.
2. **Sección 3.2.** Fotografía del invernadero y distribución de sensores, actuadores y cámara. Requiere montaje y modelos confirmados, escala, identificación de componentes y fecha.
3. **Sección 3.3.** Esquema eléctrico definitivo y diagrama de fases del modelo en V con vínculos entre requisito y prueba. Requieren selección de cargas y alimentaciones y verificación del cableado respecto a la [tabla de conexiones](../../diagramas/diagrama_conexiones_hardware.md).
4. **Sección 3.4.1.** Diagrama de periodos apareados y secuencia del ensayo técnico On/Off–PID. Requiere duración, número de repeticiones, orden y condiciones iniciales acordadas.
5. **Sección 3.4.5.** Fotografía de los instrumentos y la geometría de captura. Requiere equipos reales identificados, ubicación, calibración y fecha de cada instrumento.
6. **Sección 3.6.** Diagrama de procesamiento de telemetría e imágenes. Debe mostrar identificadores, validaciones, tratamiento de pérdidas, particiones y archivos de salida conforme al protocolo final.

## Apartados incluidos y razones

- **3.4.4 Población y muestra** distingue el periodo de control como unidad experimental y la imagen como unidad de evaluación visual, agrupada por planta o trampa. Los tamaños no se inventan.
- **3.6 Procesamiento y análisis de datos** documenta procedencia, integridad, exclusiones, faltantes, alineación y particiones sin fuga entre unidades.
- **3.7 Análisis estadístico y diseño experimental** plantea las comparaciones por parejas y el análisis por unidad independiente, sujetos al número real de repeticiones y la calidad de los datos.

Las actividades pendientes se presentan como propuestas. La compilación, las pruebas de software y los mensajes sintéticos se identifican por separado de los ensayos físicos en la bitácora.

El índice y el índice de tablas y figuras que figuran antes del Capítulo I se conservaron como aparecen en el borrador. Deben actualizarse al cerrar el documento completo para incorporar los títulos, figuras y tablas nuevos y sus páginas definitivas.
