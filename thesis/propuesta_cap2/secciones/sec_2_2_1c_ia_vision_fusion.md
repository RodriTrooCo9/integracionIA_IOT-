### 2.2.1.3 Modelos de inteligencia artificial, visión por computadora y fusión multimodal de riesgo

#### Fundamentos de CNN, aprendizaje por transferencia y granularidad de tarea

Las redes neuronales convolucionales (**CNN**) constituyen la base del análisis visual fitopatológico al extraer jerarquías espaciales mediante filtros convolucionales locales, agrupamiento y activaciones no lineales (LeCun et al., 2015). Sus capas iniciales capturan bordes y contrastes cromáticos —como la transición entre tejido clorótico y sano—, mientras que las capas profundas codifican patrones morfológicos de lesiones o insectos.

Ante la escasez relativa de conjuntos agrícolas anotados, el proyecto emplea **aprendizaje por transferencia** (*transfer learning*), reutilizando pesos preentrenados en dominios visuales amplios para inicializar el extractor de características en el dominio objetivo, reduciendo el costo computacional y el sobreajuste (Pan & Yang, 2010). Además, resulta esencial distinguir entre **clasificación foliar** y **detección de objetos**: la clasificación asigna una etiqueta global única a una hoja aislada, impidiendo localizar múltiples síntomas o estimar severidad; en cambio, la detección predice categorías y cajas delimitadoras (*bounding boxes*), diferenciando entre **semántica de hoja completa** (follaje sintomático frente a fondo complejo) y **semántica de lesión o vector** (cuantificación de área afectada o conteo en trampas).

#### Detectores de una etapa YOLO frente a arquitecturas de dos etapas

Los algoritmos de detección se dividen en arquitecturas de dos etapas y de una etapa. Los detectores de dos etapas, representados por **Faster R-CNN**, generan primero propuestas de regiones mediante una red RPN (*Region Proposal Network*) y luego clasifican y refinan cada región candidata (Ren et al., 2017). Aunque alcanzan alta precisión en escenas complejas, su flujo secuencial introduce una latencia computacional elevada que restringe el despliegue en nodos de borde o servidores basados exclusivamente en CPU. En contraste, la familia **YOLO** (*You Only Look Once*) formula la detección como una regresión espacial y clasificación unificadas en una sola pasada sobre la imagen (Redmon et al., 2016), estructurándose en *backbone* (extracción multiescala), *neck* (fusión piramidal de características) y *head* (predicción). La transición hacia cabezales desacoplados sin anclas (*anchor-free*) elimina cajas predefinidas rígidas y mejora la generalización ante lesiones de morfología irregular.

El proyecto adopta las variantes ligeras **YOLO11n** y **YOLO26n** (Ultralytics, 2026). Específicamente, YOLO26 incorpora inferencia extremo a extremo sin supresión no máxima (*NMS-free*) y suprime la pérdida focal de distribución (*DFL*) para simplificar la exportación y reducir latencia en CPU. Para sostener la convergencia en escalas compactas y objetivos diminutos, integra balanceo progresivo de pérdidas (*ProgLoss*), asignación de etiquetas consciente de objetos pequeños (*STAL*) y el optimizador híbrido *MuSGD* (Ultralytics, 2026).

#### Inferencia particionada SAHI, aumento de datos y prevención de fuga de datos

La detección de insectos vectoriales diminutos en trampas cromáticas y de lesiones tempranas en alta resolución sufre pérdida de detalle al reescalar la entrada estándar (p. ej., $640 \times 640$ píxeles). Para mitigarlo sin incrementar la complejidad del modelo, se integra **SAHI** (*Slicing Aided Hyper Inference*), que divide la imagen en parches superpuestos, ejecuta el detector en cada recorte y fusiona las detecciones en el espacio global (Akyon et al., 2022).

Durante el entrenamiento, la variabilidad de iluminación y orientación se modela con **aumento de datos** (*data augmentation*) geométrico y fotométrico. No obstante, los repositorios agrícolas suelen incluir imágenes redundantes o derivadas de una misma hoja; para prevenir una evaluación artificialmente optimista por **fuga de datos** (*data leakage*), se aplica filtrado previo de duplicados exactos y perceptuales antes de conformar las particiones de entrenamiento, validación y prueba.

#### Métricas de evaluación visual, limitaciones de dominio y despliegue en CPU

El desempeño visual se evalúa mediante la **matriz de confusión**, obteniendo *Precision*, *Recall* y *F1-Score*. En detección, la validez espacial se mide con la intersección sobre unión (**IoU**), y la capacidad global mediante la precisión media promedio **mAP@0.50** (umbral $\text{IoU} = 0.50$) y **mAP@0.50:0.95** (promedio multi-umbral para ajuste fino de cajas) (Padilla et al., 2020).

Entre las limitaciones conocidas figuran el desbalance de clases, el sobreajuste y el **cambio de dominio laboratorio-campo**: modelos entrenados en fondos uniformes como *PlantVillage* (Mohanty et al., 2016) pierden capacidad de generalización frente a escenas reales con oclusiones e iluminación variable como *PlantDoc* (Singh et al., 2020). Para operar sin GPU dedicada, los modelos se exportan a **ONNX** y se ejecutan en **ONNX Runtime**, aprovechando optimizaciones de grafo y vectorización en CPU.

#### Modelado predictivo de riesgo, calibración, explicabilidad y fusión multimodal

Dado que la visión actúa cuando el síntoma ya es visible, el riesgo fitopatológico preventivo se modela sobre variables bioclimáticas causales mediante **XGBoost**, ensamble de árboles potenciados por gradiente con regularización explícita para datos tabulares (Chen & Guestrin, 2016). Sus puntuaciones se ajustan mediante **calibración probabilística isotónica** no paramétrica para alinearlas con frecuencias empíricas reales (Zadrozny & Elkan, 2002), evaluándose con **Brier Score** (error cuadrático probabilístico; Brier, 1950), **ROC-AUC** (Fawcett, 2006) y **PR-AUC**, más sensible ante brotes poco frecuentes y desbalanceados (Saito & Rehmsmeier, 2015).

La contribución marginal de cada variable microclimática en una predicción individual se explica mediante valores **SHAP** (*SHapley Additive exPlanations*), fundamentados en la teoría de juegos cooperativos para garantizar atribución aditiva local y consistencia global (Lundberg & Lee, 2017). Finalmente, la **fusión multimodal ponderada** integra la probabilidad climática calibrada, la evidencia visual normalizada proveniente de YOLO+SAHI (confianza y severidad o conteo) y la tendencia temporal reciente, reduciendo falsas alarmas aisladas y anticipando intervenciones fitosanitarias.

En conjunto, estos fundamentos sustentan la arquitectura de inteligencia artificial del proyecto: YOLO26n/YOLO11n y SAHI en ONNX Runtime permiten detectar lesiones y vectores en borde con baja latencia, mientras XGBoost calibrado isotónicamente y explicado con SHAP fusiona microclima y visión para emitir alertas tempranas trazables en *Solanum tuberosum*.

---

## Referencias verificadas de la sección (APA 7)

Akyon, F. C., Altinuc, S. O., & Temizel, A. (2022). Slicing aided hyper inference and fine-tuning for small object detection. *2022 IEEE International Conference on Image Processing (ICIP)*, 966–970. https://doi.org/10.1109/ICIP46576.2022.9897990

Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review*, *78*(1), 1–3. https://doi.org/10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2

Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD '16)*, 785–794. https://doi.org/10.1145/2939672.2939785

Fawcett, T. (2006). An introduction to ROC analysis. *Pattern Recognition Letters*, *27*(8), 861–874. https://doi.org/10.1016/j.patrec.2005.10.010

LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. *Nature*, *521*(7553), 436–444. https://doi.org/10.1038/nature14539

Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems 30 (NIPS 2017)*, 4766–4777.

Mohanty, S. P., Hughes, D. P., & Salathé, M. (2016). Using deep learning for image-based plant disease detection. *Frontiers in Plant Science*, *7*, Article 1419. https://doi.org/10.3389/fpls.2016.01419

Padilla, R., Netto, S. L., & da Silva, E. A. B. (2020). A survey on performance metrics for object-detection algorithms. *2020 International Conference on Systems, Signals and Image Processing (IWSSIP)*, 237–242. https://doi.org/10.1109/IWSSIP48289.2020.9145130

Pan, S. J., & Yang, Q. (2010). A survey on transfer learning. *IEEE Transactions on Knowledge and Data Engineering*, *22*(10), 1345–1359. https://doi.org/10.1109/TKDE.2009.191

Redmon, J., Divvala, S., Girshick, R., & Farhadi, A. (2016). You Only Look Once: Unified, real-time object detection. *2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 779–788. https://doi.org/10.1109/CVPR.2016.91

Ren, S., He, K., Girshick, R., & Sun, J. (2017). Faster R-CNN: Towards real-time object detection with region proposal networks. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, *39*(6), 1137–1149. https://doi.org/10.1109/TPAMI.2016.2577031

Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLOS ONE*, *10*(3), Article e0118432. https://doi.org/10.1371/journal.pone.0118432

Singh, D., Jain, N., Jain, P., Kayal, P., Kumawat, S., & Batra, N. (2020). PlantDoc: A dataset for visual plant disease detection. *Proceedings of the 7th ACM IKDD CoDS and 25th COMAD*, 249–253. https://doi.org/10.1145/3371158.3371196

Ultralytics. (2026). *Ultralytics YOLO26: End-to-end NMS-free object detection documentation*. https://docs.ultralytics.com/models/yolo26/

Zadrozny, B., & Elkan, C. (2002). Transforming classifier scores into accurate multiclass probability estimates. *Proceedings of the Eighth ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD '02)*, 694–699. https://doi.org/10.1145/775047.775151
