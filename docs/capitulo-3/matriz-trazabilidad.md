# Matriz de trazabilidad del Capítulo III

## Referencia académica provisional

Ninguna versión del Capítulo I cuenta con aprobación académica documentada. Por decisión del usuario se toma la revisión más reciente como referencia provisional sin modificarla. El texto siguiente reproduce los tres objetivos; no acredita aprobación ni datos locales.

**OE1.** Caracterizar la continuidad y la calidad del registro de temperatura del aire, humedad relativa y humedad del sustrato del módulo mediante indicadores de cobertura temporal, completitud, correspondencia temporal y concordancia con referencias de medición cuando estén disponibles.

**OE2.** Comparar el desempeño de la regulación térmica entre la condición de manejo de referencia y la condición integrada mediante el error respecto de una misma consigna, el tiempo fuera del intervalo térmico que se fundamente y la respuesta ante perturbaciones equivalentes.

**OE3.** Estimar el desempeño de identificación visual y la oportunidad de las alertas ante signos asociados con plagas mediante anotaciones independientes y seguimiento de casos del cultivo delimitado, distinguiendo la evaluación local del piloto que se documente con imágenes externas.

## Cobertura de objetivos y parámetros

Cobertura: 3/3 objetivos (100 %), con 10 dimensiones operativas. Cobertura de trazabilidad no equivale a cumplimiento empírico: las estimaciones locales siguen pendientes. Cada salida de resultados se reservará para el Capítulo IV.

| Objetivo / dimensión | Unidad e indicador | Evidencia y estado | Salida y pendiente |
|---|---|---|---|
| OE1: Continuidad temporal | Registros y periodos por sensor/módulo. Cobertura K=100D_v/D_p; % | Firmware publicación1000ms declarada; especificación documental1–2Hz discrepante. **implementación/configuración; sin telemetría local acreditada** | Calcular K y vacíos por variable; resultados pendientes. Frecuencia efectiva, calendario y tolerancia gmax; no reducir D_p por cortes |
| OE1: Integridad del registro | Oportunidades de captura o recepción diferenciadas. Completitud C=100N_v/N_e; % | Implementación de controles de caducidad e invalidez; no es calidad física de sensor. **implementación/pruebas de software por verificar con informe** | Balance esperados/válidos/inválidos/duplicados/ausentes; pendiente. Acordar endpoint y unicidad según identificadores reales |
| OE1: Correspondencia temporal | Registro con captura y recepción comparables. Delta recepción–captura; s | Señales temporales descritas; sincronización física no acreditada. **protocolo propuesto; pendiente** | Distribución de retrasos si estimable. Sin relojes comparables no estimar demora absoluta |
| OE1: Concordancia instrumental | Pares simultáneos sensor–referencia por magnitud. Diferencia x_i−r_i; °C/puntos HR/índice relativo | No referencia simultánea ni calibración física acreditada. **pendiente; no estimable actualmente** | Diferencias descriptivas condicionadas; pendiente. Modelo, incertidumbre y disponibilidad de referencia; humedad volumétrica no acreditada |
| OE2: Seguimiento térmico | Módulo-periodo-condición; lecturas repetidas. IAE_v trapezoidal; °C·s; E_t=IAE_v/D_v; °C | Integrador de simulación regular con paso fijo; no ensayo local. **simulación implementada; ejecución física no acreditada** | Trayectorias/error/duración por periodo; pendiente. Adopción E_t; comparador, consigna, secuencia, estabilización, arrastre y replicación |
| OE2: Permanencia térmica | Tiempo evaluable por condición. Duración fuera de intervalo; s/% | Umbrales configurables no son límites agronómicos validados. **protocolo condicional; no estimable actualmente** | Duración y cobertura de soporte; pendiente. Intervalo específico cultivar/etapa y regla temporal; no heredar valores de simulación |
| OE2: Respuesta a perturbación | Episodio comparable dentro del módulo. Trayectoria error y recuperación; °C/s | Perturbación fijada en simulador; no intervención física acreditada. **simulación/protocolo; pendiente** | Respuesta por episodio; pendiente. Permiso/seguridad, perturbaciones equivalentes, recuperación y duración máxima |
| OE3: Identificación visual | Imagen/objeto según tarea; agrupación por planta/caso. Precisión VP/(VP+FP), sensibilidad VP/(VP+FN); proporción; AP/mAP condicional | Seis clases declaradas; generador geométrico; métricas ilustrativas constantes; sin dataset/pesos. **configuración/simulación; sin estimación local** | Soporte por clase y errores; piloto externo separado; pendiente. Datos, licencia, anotadores, clases, umbrales y unidades; cajas≠severidad |
| OE3: Latencia técnica | Evento captura–alerta vinculado. L=t_A−t_C; s | Circuito de alertas inspeccionable; no trazabilidad local medida. **implementación; ejecución pendiente** | Distribución descriptiva de latencias; pendiente. Relojes, puntos de medida y definición verificable de alerta |
| OE3: Oportunidad local | Caso seguido; plantas e imágenes repetidas dependientes. O−, O+, A; desfase entre A−O+ y A−O−; tiempo | No casos locales documentados ni seguimiento independiente. **no estimable actualmente; protocolo previsto** | Intervalos de desfase por caso; no prometer anticipación. Casos elegibles, identidad, calendario, criterio agronómico de oportunidad |

El archivo tabular complementario contiene instrumento, procedimiento y soporte auditable por dimensión. Las rutas son metadatos de control y no se trasladan a la prosa de la tesis.

## Conflictos y límites que deben conservarse

- La documentación IoT propone publicación de 1–2 Hz y emplea términos como humedad volumétrica o luz fotosintética. La base teórica y la implementación inspeccionada distinguen control local y publicación configurada, índice relativo del sustrato e iluminancia en lux. No se adoptan como mediciones físicas verificadas.
- La configuración visual declara seis clases y una ubicación de datos ajena al entorno inspeccionado. Los directorios de datos no aportan conjuntos de imágenes ni pesos; no existe N local verificable.
- El generador de imágenes separa unidades geométricas sintéticas antes de aumentar entrenamiento; no acredita agrupación de plantas reales, diversidad biológica ni evaluación independiente local.
- La evaluación visual ilustrativa fija valores de métricas en el código; no demuestra cómputo a partir de predicciones y anotaciones.
- El cálculo térmico inspeccionado asume paso fijo y datos sintéticos. La integral temporal propuesta para evidencia local deberá verificarse sobre intervalos realmente observados; no se modificó código.
- No se aprueban aquí consigna, intervalo agronómico, ventanas, perturbaciones, asignación, muestra o hipótesis. La sección 3.7 se adapta a análisis descriptivo para evitar pseudorreplicación.

## Fuentes de definiciones y decisión analítica

- Continuidad y completitud: definiciones operacionales del Capítulo II, sin atribuirlas al VIM.
- Concordancia y calibración: JCGM (2012).
- Error térmico, realimentación y respuesta: Skogestad (2003), articulado con el Capítulo II. E_t se identifica como definición operacional propuesta del estudio.
- Métricas de detección: Padilla et al. (2021), sin convertir cajas en área de tejido afectado.
- Dependencia temporal: NIST (s. f.), página oficial de autocorrelación.
- Cadena de evidencia y límites del caso: Runeson y Höst (2009).

## Verificación de este bloque

- Se redactaron 3.5–3.7 como protocolo y análisis descriptivo adaptado; no se generaron resultados físicos.
- Tablas 14–16: matrices por objetivo; Tabla 17: consistencia; Tabla 18: cadena de procesamiento.
- Se verificó disponibilidad primaria de las cinco fuentes citadas y se conservaron sus metadatos en fuentes-metricas.json.
- No se editaron Capítulos I/II, código, configuración ni instrumentos físicos.
