# Inventario de evidencia real: repositorio y PDF 2.3

Auditoría de solo lectura, 01/12/2026. Raíz inspeccionada: `/home/rodrigo/Desktop/IOTtesis`. Este informe cubre fases 0–1: inventario, límites y preguntas. No redacta capítulos, no cambia software/documentos originales ni ejecuta entrenamiento, simuladores o ensayos físicos. Las consultas SQLite usaron URI `mode=ro`; las verificaciones de pesos calcularon SHA-256 sin cargarlos ni ejecutar inferencia. Se inspeccionaron fuentes, artefactos locales y una hoja de contacto de figuras; no se verificó infraestructura operativa externa.

## Instrucciones y autoridad

Leídos `AGENTS.md` y `agents.md` de la raíz Desktop, instrucciones de la worktree y `/home/rodrigo/.codex/skills/auditar-evidencia-visual/SKILL.md`. La skill de revisión investigativa no está en la raíz Desktop. El `agents.md` Desktop mezcla declaraciones previas de implementación, parámetros «validados» y pruebas exitosas con instrucciones de integridad. Esas declaraciones no se trataron como prueba científica. Su primera sección todavía denomina el trabajo «proyecto de grado»; el encargo exige tesis de investigación y esta auditoría respeta esa modalidad. No se copiaron credenciales ni datos personales al inventario.

## Dictamen del inventario

Existe una implementación de software inspeccionable, protocolos y esquemas de hardware, datos sintéticos explícitos y un piloto de visión sobre conjuntos públicos con tres checkpoints, registros y hashes coherentes. No se encontró en los archivos inspeccionados una cadena documental suficiente para afirmar medición física trazable en un invernadero local: recinto, instalación, calibración, cultivo/plantas, periodo, adquisición cruda, asignación de tratamiento y referencia fitopatológica independientes.

No se deduce de ello que nunca existiera un montaje físico; se concluye que no queda acreditado por esta evidencia. No se equiparan ausencia de respaldo local y falsedad material.

## 1. Sensores, actuadores, control y comunicaciones

Rutas de esta tabla relativas a la raíz Desktop indicada.

| Elemento | Evidencia comprobable | Clasificación y afirmación permitida | Límite |
|---|---|---|---|
| SHT31 temperatura/HR aire | `firmware/esp32_control/src/main.cpp:113–127`, objetos :23; lectura, Hampel y EMA | Código presente de adquisición y filtrado | No es certificado de compra, montaje, exactitud ni comparación metrológica |
| DS18B20 suelo | `main.cpp:129–134`; `include/config_invernadero.h:9` | Código presente, OneWire GPIO4 | Sin registros físicos/calibración trazable |
| Capacitivo suelo | `main.cpp:136–140`; config :44–46, constantes ADC 3100 y 1450 | Conversión configurada a porcentaje acotado | No acredita contenido volumétrico de agua calibrado ni valores reales de suelo |
| BH1750 | `main.cpp:142–143`; config :7–8 | Lectura de lux programada | Lux no acredita radiación PAR medida ni calibración del sensor |
| Flotador | config :11; `main.cpp:361`; `hardware/resultado_pruebas_internas.json:18–22` | Pin declarado e inicializado | No se encontró regla activa de lectura/protección en el bucle inspeccionado |
| Calefactor SSR y extractor | `main.cpp:192–226`, config :13–14 y :22–28 | Asignación split-range, LEDC 25 kHz y ventana SSR 2 s programadas | No prueba cargas conectadas, potencia efectiva, rechazo de heladas ni seguridad física validada |
| Humidificador y bomba | config :15–16; `main.cpp:358–366`, `resultado_pruebas_internas.json:18–22` | Relés definidos e inicializados apagados | No consta regla automática en `loop()`; no afirmar regulación física completa de HR/riego |
| PID térmico | `main.cpp:154–190`: error de temperatura, P/I/D, saturación y antiwindup | Implementación de PID de temperatura inspeccionada | No afirmar dos PID independientes T y HR; recibir `sp_hum` (:258) no acredita actuación de humedad |
| Temporización | config :27–28; `main.cpp:407–418` | Periodos configurados PID 100 ms y publicación 1000 ms | No es medición de jitter ni frecuencia efectiva sostenida en ESP32 |
| Ganancias en firmware | config :34–38: SP T 20 °C, HR 75%, Kp 6.5, Ki 0.08, Kd 1.2; comentario «estimada» | Configuración por defecto | Contrasta con relato de Optuna como seleccionado en operación; no se acredita qué ganancias se cargaron físicamente |
| Stack IoT | `docker-compose.yml`, `config/telegraf/telegraf.conf`, `config/mosquitto/mosquitto.conf`, backend/worker | Archivos de despliegue, ingesta y comunicación presentes | No se comprobó servicio en ejecución, conectividad física ni disponibilidad 24/7 |
| Pruebas internas | `hardware/resultado_pruebas_internas.json:2–50`; `hardware/guia_armado_y_flujo.md:91–100` | Resultado guardado de auditoría estática, simulación PID, puente backend y simulador dry-run | La propia descripción distingue simulación; los valores 0.5752 °C, score 0.6484 y HTTP 200 no son resultados agronómicos ni ensayo de hardware |

Los valores de seguridad y mecanismos locales requieren verificación específica antes de presentar una garantía fail-safe. Esta auditoría documental no certifica tiempo real, autonomía o seguridad física.

## 2. Datos térmicos y agroclimáticos

| Archivo | Metadatos observados | Origen y conclusión permitida |
|---|---|---|
| `data/synthetic/prueba_escalon_fopdt.csv` | 1800 filas; t=0…1799 s; columnas `tiempo_segundos`, `control_u_pct`, `temperatura_medida_c`, `temperatura_ideal_c` | Simulación identificable, no captura SHT31 por el nombre «medida» |
| `data/synthetic/generar_datos_escalon.py` | Semilla 42 (:16), ruido gaussiano y viento senoidal (:57–58), parámetros FOPDT declarados | Generador sintético inspeccionado; no se volvió a ejecutar ni se certificó igualdad bit a bit CSV–ejecución |
| `scripts/ejecutar_fase2_identificacion_pid.py` | Entrada explícita `data/synthetic/prueba_escalon_fopdt.csv` (:20); carga :41–51; simulaciones :146 y :239 | Ajuste e indicadores sobre una planta sintética; R² alto no valida modelo físico de un invernadero local |
| `data/synthetic/metricas_comparativa_pid_onoff.csv` | Cinco filas, sintonías y On/Off, IAE/ITAE/TVu | Resultados guardados compatibles con comparación de simulaciones; no afirmar ahorro, estabilidad o superioridad física comprobados |
| `data/synthetic/dataset_agroclimatico_invernadero.csv` | 2160 filas horarias; 01/11/2026 00:00 a 29/01/2027 23:00; 16 columnas | Serie sintética, incluye fechas futuras respecto del día de auditoría; no es campaña ya medida |
| `scripts/generar_dataset_agroclimatico.py` | «Ubicación simulada» (:4); inicio fijo 01/11/2026 (:49); ruido y funciones periódicas (:62–111) | La Paz/3600 msnm es contexto supuesto del generador, no geolocalización de sensores |
| Mismo generador :160–165 y :172–192 | `riesgo_infeccion_gt=(blight_units_7d>=14)`; daño y conteo incrementados con reglas y ruido | La etiqueta no es diagnóstico externo; severidad y conteo no proceden de imágenes ni insectos reales |

La evaluación de riesgo debe explicitar circularidad potencial: si BlightManager usa el mismo índice/umbral que construye `riesgo_infeccion_gt`, una AUC=1 puede medir identidad de regla. No prueba enfermedad real, brote ni anticipación biológica. `data/synthetic/metricas_experimentos_fase5_riesgo.csv` guarda cinco modelos y BlightManager ROC-AUC=1.0; no cambiar retrospectivamente esa interpretación a validación fitopatológica.

`scripts/ejecutar_fase5_riesgo_fusion.py:637–651` calcula fusión/consignas sobre copia de test. No vuelve a integrar una respuesta física de la planta: la curva de consignas no demuestra lazo cerrado externo ni mejora causal.

## 3. Visión e IA: artefactos reales, alcance externo

### 3.1 Checkpoints y registros

Existen `best.pt`, `best.metadata.json`, `experiment.json`, `dataset.manifest.json`, `args.yaml` y `results.csv` para:

- `data/models/entrenados_colab/yolo26n_plantvillage_classify/`
- `data/models/entrenados_colab/yolo26n_plantdoc_detect/`
- `data/models/entrenados_colab/yolo11n_plantdoc_detect/`

SHA-256 de cada `weights/best.pt` calculado en esta auditoría y coincidente con `weights_sha256` de su metadata:

| Modelo | SHA-256 |
|---|---|
| YOLO26 PlantVillage classify | `d148b59f0a691f144faf6469c082cee36615112908f5f29e1ed33cb908db90ab` |
| YOLO26 PlantDoc detect | `24e18b2f9fd3e3aabf834b409b7bdf0eea763061633e41e2022f71ad8038b57b` |
| YOLO11 PlantDoc detect | `9dff00d5be2e226434ec9ae18683f38efff05ad7cbaeb89324f656d79f8d4508` |

Los metadatos declaran Ultralytics 8.4.201, Torch 2.11.0+cu130, semilla 42 y clases. Son metadatos guardados, no verificación actual de entorno. Las revisiones de datasets declaradas son `7f7ecc7e1eaca78107e3affe7cb5abd9427e139a` (PlantVillage) y `4730a233a555b30ee98e0879c63ad25d82407455` (PlantDoc). Las notas reconocen piloto público, revisión pendiente de casi duplicados/identidad de planta, cajas de hojas completas y exclusión de etiqueta ambigua «Potato leaf».

### 3.2 Muestras, particiones y métricas

| Fuente | Evidencia local | Alcance |
|---|---|---|
| PlantVillage | `data/processed/papa_plantvillage_clasificacion/report.json`: 2152 imágenes; train1506/val323/test323. Recuento local de JPG coincide | Imágenes externas clasificadas hoja sana/tizón tardío/tizón temprano. No 2152 plantas independientes del invernadero |
| PlantDoc | `data/processed/papa_plantdoc_yolo/report.json`: 219 imágenes; train153/val33/test33; cajas test85. Clases dos tizones | Piloto de detección de hojas enteras; mezcla original TRAIN/TEST para nueva partición, no benchmark oficial |
| Recuento físico actual PlantDoc | Train153/val33/test34 JPG. El extra observado es `images/test/anotada_11c98ab2be295c0cfebf03fc.jpg` | Hay salida anotada dentro de carpeta de test. No contar como nueva muestra. Reconciliar manifiesto antes de repetir evaluación; no demuestra que el test histórico incluyera ese extra |
| Test YOLO26 clasificación | `resumen_evaluacion_final.csv:2`, `experiment.json.test`: top1=1.0 | Resultado guardado de piloto público, no exactitud en recinto local |
| Test YOLO26 detector | CSV :3 y `experiment.json.test`: precisión0.4551493, recall0.5985442, mAP50=0.4925604, mAP50–95=0.3216350 | Desempeño guardado sobre test de 33 imágenes/85 cajas públicas. No mAP88.4% |
| Selección detector | `seleccion_por_validacion.json`: YOLO26 mAP50–95=0.4699387; YOLO11 `experiment.json.validation`:0.3981354 | Selección por validación; YOLO11 no tiene test final guardado en su registro inspeccionado |

`docs/verificacion_entrenamiento_2026-11-04.md` documenta épocas finales 25/40/43, parada temprana y verificación previa de carga/inferencia. Esta auditoría comprobó archivos/hashes, no reprodujo inferencia ni evaluación. La nota diferencia benchmark CPU/ONNX omitidos: no presentar latencias de otra tabla como evaluación compatible de estos checkpoints.

### 3.3 Semántica del servicio

`server/app/services/vision_service.py:316–348`: severidad solo disponible si semántica de cajas `lesion`; los modelos actuales son `whole_leaf`. Las clases guardadas no incluyen insectos. :350–386 distingue demo, simulación y disponibilidad de severidad/conteo. El servicio también tiene demostración colorimétrica de trampa marcada simulada (:512–558). Ninguna de esas capacidades acredita conteo de pulgones/mosca minadora ni severidad foliar experimental con los checkpoints presentes.

### 3.4 Imágenes subidas y procedencia

En `data/raw/uploads/` se encontraron 14 archivos `20261021_*_hoja_prueba.jpg`: todos 100×100 px, sin entradas EXIF y SHA256 inicial `63fae60f833187a3` idéntico. Sus nombres no prueban 14 capturas independientes ni fotografías del cultivo. También existen muestras denominadas PlantDoc/PlantVillage y sus anotaciones. No atribuirlas al invernadero por estar bajo `raw/`.

## 4. SQLite y tablero: demostración mezclada con historial

`data/invernadero_relacional.db`, consulta actual de solo lectura:

- `nodos_sensores`:4 filas; definir nodos no demuestra existencia física.
- `detecciones_vision`:5 filas (id12…16), todas `simulado=1`, `motor='desconocido'`; fechas 21/10/2026 y 09/11/2026. No son evidencia experimental de diagnóstico.
- `eventos_alarmas`:11; no se estableció referencia física independiente para ellos.
- `experimentos_ensayos`:8 filas E1…E8. Sus fechas y resúmenes coinciden con constantes `scripts/seed_experiments.py:12–43` (01/03/2026 a 04/04/2026): RMSE0.18 °C, mAP0.884, disponibilidad99.8%, etc. Son registros sembrados a partir de valores fijados; no tienen soporte primario en esta inspección.
- `auditoria_control_pid`:44; un historial de modificaciones no acredita aplicación de la orden ni efecto físico.
- `control_publicado`:0; `seed_fixtures`:0. La tabla de fixtures vacía no convierte los ensayos sembrados históricos en ensayos reales.

`web/dashboard/services.py:103–121` fija indicadores de oscilación, IAE, consumo, ahorro30.6%, disponibilidad99.8%, latencia138 ms y alerta0.4 min. :149 describe simulación del gemelo; :184–185, :250 y :309 incluyen seno/tiempo. Por tanto una captura del tablero no permite atribuir ahorro, disponibilidad o anticipación a mediciones físicas sin trazar su fuente. Distinguir test funcional del software y validación experimental de magnitudes.

## 5. Figuras y diagramas inspeccionados

Se abrió visualmente hoja de contacto con las 12 figuras `thesis/figuras/*.png` y dos diagramas hardware. La vista de contacto basta para detectar rótulos y estructura generales; no certifica todos los detalles pequeños. No se reconstruyeron datos desde píxeles.

| Figura/grupo | Generador o vínculo comprobado | Clasificación/decisión propuesta |
|---|---|---|
| `fig_comparativa_map_modelos.png` | `scripts/ejecutar_fase4_evaluacion_vision.py:27–64,94–113`: listas fijas0.842/0.884/0.891 | Ejemplo con valores fijados. Retirar como resultado de comparación ejecutada o rotular explícitamente ilustración |
| `fig_latencia_vs_map_cpu.png` | mismo script, figura :141; datos fijados en bloque tesis | Ejemplo fijado, no benchmark CPU verificado. No trasladar a modelos Colab |
| `fig_sahi_mejora_objetos_pequenos.png` | mismo script :148–163, recalls fijos | Ejemplo fijado; los porcentajes de mejora no constituyen prueba sobre trampas reales |
| `fig_matriz_confusion_vision.png` | matriz literal mismo script :171–198 | Ejemplo fijado de seis clases. Incompatible con presentar evaluación de checkpoints de dos/tres clases |
| `fig_fopdt_ajuste_escalon.png` | script fase2 entrada sintética :20, ajuste :317–332 | Simulación calculada identificable; leyenda visible «Sensor SHT31 (Experimental)» contradice procedencia. Corregir rótulo si se conserva |
| `fig_comparativa_sintonias_pid.png`, `fig_comparativa_onoff_vs_pid.png`, `fig_optuna_convergencia.png` | fase2 `simular_lazo_cerrado`, `simular_onoff`, cálculo/generación :340–463 | Simulación calculada; no superioridad agronómica medida. Falta manifiesto que enlace cada PNG exacto con ejecución/versión/CSV |
| `fig_blightmanager_vs_ml_roc.png`, `fig_curvas_calibracion_probabilidad.png`, `fig_shap_importancia_bioclimatica.png` | fase5 script con cálculo/modelos y generador agroclimático | Evaluación computacional sobre datos sintéticos identificable, no diagnóstico. Vínculo exacto de cada imagen/versión a registro de ejecución pendiente; no forzar reproducibilidad numérica certificada |
| `fig_simulacion_fusion_lazo_externo.png` | fase5 :637–651 calcula consignas en serie fija | Simulación de decisión, no respuesta física realimentada |
| `hardware/diagrama_bloques.png` | título «Arquitectura física derivada de config_invernadero.h»; `hardware/generar_hardware.py` | Diagrama de especificación de pines/capacidades; no fotografía ni certificación de montaje |
| `hardware/diagrama_flujo_funcionamiento.png` | `hardware/generar_diagrama_flujo.py`; guía :87–100 | Flujo técnico previsto/implementado a cotejar por componente; separar lógica de relés pendiente y lazo térmico programado |
| `diagramas/wokwi_diagram.json`, `firmware/wokwi/diagram.json`, `diagramas/circuito_esp32_invernadero.json` | Archivos de esquema/simulador presentes | Diseño/simulación de conexionado; no montaje ejecutado |
| `thesis/propuesta_cap2/figuras/fig1…fig4*.png` | `thesis/propuesta_cap2/scripts/generar_figuras_cap2.py` presente | Ilustraciones conceptuales de propuesta previa, no medición. No se certifica aquí detalle visual ni inclusión efectiva en PDF2.3 |

El script fase4 ahora tiene dos rutas: `--source tesis` por defecto (:296–329) preserva constantes; `--source colab` lee registros locales y genera salida diferente (:330–332). Invocar el nombre «evaluación» sin declarar la ruta no basta para establecer procedencia.

No se comprobó que todos estos PNG históricos estén incluidos en el PDF2.3; no atribuir al PDF vigente defectos exclusivos de archivos históricos sin cotejo de imagen/página.

## 6. Lugar, cultivo, periodo y unidades realmente respaldados

PDF solicitado `/home/rodrigo/Downloads/TG-I_Tesis_alvaro_rodrigo-delabarra-velasco2.3.pdf`: SHA256 `c93231c3e7b65ea6310183d3ddff2c8c92a1effc5ad0198cd5ef533c51f61f91`; su copia `thesis/documentoREF/…2.3.pdf` es idéntica byte a byte. Extracción consultada en `/tmp/v23_evidencia_texto.txt`; páginas referidas son páginas físicas PDF (coinciden con folio visible en las páginas revisadas). No se editó ni certificó maquetación del documento.

| Delimitación | Declaración encontrada | Estado probatorio / decisión pendiente |
|---|---|---|
| Lugar institucional | PDF p49, §2.3.2: USB Campus La Paz, Achachicala, dirección/coordenadas/altitud | Contexto institucional declarado; no constancia de ubicación exacta del módulo ni permiso/acceso a recinto |
| Lugar agroclimático | Código/docs La Paz~3600 msnm; generador dice ubicación simulada | Supuesto ambiental para diseño/simulación; no medición de altura/presión del ensayo |
| Tipo de recinto | PDF p4 y p23: módulo a escala de laboratorio; p18: módulo experimental | Delimitación declarada. Hardware docs :187 propone~1×1.5×1.5 m y marca dimensiones/material pendientes |
| Cultivo | Papa/Solanum tuberosum en título, docs, PDF | Especie de interés declarada. No inventario/bitácora de plantas vivas inspeccionados |
| Variedad | PDF p36 menciona Waycha y Desirée en fundamento; docs hardware :108 «variedad local; consultar» | Ejemplos teóricos, no variedad experimental seleccionada. `docs/README_hardware_infraestructura.md:188` deja variedad pendiente |
| Etapa fenológica | No bitácora de siembra/desarrollo trazable identificada | No acreditada; no inferir tuberización de consignas o teoría |
| Población y muestra físicas | Docs hardware propone6–12 plantas (:108); infraestructura :188 exige cantidad/distribución/sustrato/semilla | Tamaño orientativo de montaje, no muestra confirmada ni réplicas independientes |
| Unidades de comparación | PDF p18 propone bloques apareados de periodos equivalentes sobre módulo | Diseño futuro declarado; no acredita asignación ejecutada, número de módulos/bloques, orden, lavado ni independencia |
| Fechas físicas | Tablas SQLite marzo–abril2026; uploads octubre2026; metadatos de entrenamiento y PDF2026 | Fechas de valores fijados, archivos/pruebas o registros computacionales; no calendario de cultivo/ensayo acreditado |
| Periodo sintético | CSV 01/11/2026–29/01/2027 | 90 días modelados, no periodo físico observado |
| Muestras digitales | 2152 imágenes PlantVillage,219 PlantDoc; test323 y33/85 cajas | Respaldadas por informes/manifiestos/archivos; imágenes y cajas no equivalen a plantas, módulos o réplicas experimentales |

No se encontró fundamento para afirmar dos módulos físicos, n=72 unidades experimentales, campaña local de90 días, cultivar específico, anticipación30 minutos real o reducción30% de agua como resultados medidos.

## 7. Incertidumbres cruciales antes del mapa y la reescritura

1. Confirmar dónde existe o se instalará el módulo y si habrá cultivo vivo; separar contexto USB del recinto de ensayo.
2. Confirmar variedad, procedencia de semilla, fecha de siembra, etapa, sustrato, número de plantas y distribución; adjuntar bitácora/inventario si existen.
3. Precisar unidad donde se aplica cada tratamiento (módulo/periodo), cantidad real de módulos, número de bloques/ensayos y orden. Lecturas, días e imágenes no son réplicas independientes por sí mismos.
4. Determinar qué hardware está comprado, montado y probado; temperatura vs humedad/riego efectivamente implementados. Los relés definidos no acreditan regulación automática.
5. Obtener registro crudo físico con identidad de sensor, marcas temporales y calibración/referencia. Establecer el periodo observado y denominador de cobertura/completitud.
6. Para visión: confirmar si se conservará piloto público como evaluación computacional separada y si habrá conjunto propio independiente, anotación agronómica y protocolo. Enfermedades foliares ≠ insectos en trampas.
7. Definir referencia independiente de enfermedad/alerta y casos elegibles para anticipación; si faltan, declarar no estimable. Latencia de software no mide adelanto biológico.
8. Identificar cada figura que realmente se mantendrá en PDF vigente, su fuente exacta y notas visibles. Retirar métricas fijadas del campo de resultados; no «corregirlas» inventando datos.
9. Resolver la discrepancia entre configuración PID del firmware y sintonías del tablero/simulación antes de describir una configuración operativa real.
10. Mantener original y propuesta separados. La presente evidencia permite redactar después, previa aprobación, capacidades de software y límites del piloto; todavía no sustenta eficacia física o impacto productivo.

## 8. Alcance y comprobaciones realizadas

Realizadas: lectura de instrucciones y fuentes; búsqueda de archivos incluidos/ignorados, CSV y SQLite; consulta de esquema/conteos y campos no personales; conteo de imágenes por partición; inspección de metadatos y tres hashes de pesos; comparación exacta de copias PDF; extracción de texto PDF; vista de contacto de figuras y esquemas. No se corrieron pytest, PlatformIO, Docker, inferencia, entrenamientos ni experimentos. Ningún resultado guardado se denomina «reproducido hoy».

El inventario local no agota posibles documentos fuera de esta raíz ni fuentes de campo no digitalizadas. Todo faltante expresa ausencia de acreditación en el alcance inspeccionado.
