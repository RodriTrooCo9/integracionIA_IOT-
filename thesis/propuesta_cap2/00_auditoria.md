> Actualización del 01/12/2026: este documento conserva el diagnóstico anterior. Para identidad bibliográfica, fechas, cifras y pendientes actuales prevalece [verificacion_fuentes.md](verificacion_fuentes.md). Sus afirmaciones previas de verificación no constituyen una nueva validación.

# Auditoría Integral del Borrador y del Proyecto Real para el Capítulo II

**Título de la tesis:** *"PROTOTIPO DE SISTEMA INTEGRADO IOT–PID–INTELIGENCIA ARTIFICIAL PARA LA REGULACIÓN MICROCLIMÁTICA Y DETECCIÓN TEMPRANA DE PLAGAS EN EL CULTIVO DE PAPA BAJO INVERNADERO"*  
**Postulante:** Alvaro Rodrigo De La Barra Velasco  
**Docente Guía (según borrador):** Lic. / Ing. Freddy Cosme Garnica Carrasco  
**Institución / Carrera:** Universidad Salesiana de Bolivia (USB) — Ingeniería de Sistemas, La Paz - Bolivia (2026)  
**Borrador auditado:** `/home/rodrigo/Desktop/IOTtesis/thesis/borrador/TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx`  
**Guía institucional:** `/home/rodrigo/Downloads/guia-orientadora-talleres-grado-paneles 2-26.pdf`  
**Repositorio real auditado:** `/home/rodrigo/Desktop/IOTtesis/` (`firmware/esp32_control/`, `server/`, `web/`, `scripts/`, `docker-compose.yml`, `tesis/*.md`)  

---

## 1. Datos del Borrador y Formato Real Detectado

### 1.1 Formato real del archivo Word (`TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx`)
Inspección directa del XML interno (`word/document.xml`, `word/styles.xml`, `word/comments.xml`):

- **Tamaño de papel:** `20.99 cm × 29.7 cm` (**A4**, orientación vertical / `portrait`).
- **Márgenes:** Superior `2.54 cm`, Inferior `2.54 cm`, Izquierdo `2.54 cm`, Derecho `2.54 cm`, Encabezado `1.27 cm`, Pie de página `2.54 cm`.
- **Tipografía:**
  - Estilos definidos (`Normal`, `Title`, `Subtitle`, `Heading 1`–`Heading 6`): **Times New Roman, 12 pt**.
  - Runs directos detectados en el texto: `Times New Roman` (predominante, 8011 caracteres con formato directo), con residuos de pegado en `Gungsuh` (1152 caracteres) y `Cardo` (273 caracteres).
  - Tamaños de fuente en runs directos: `12.0 pt` (cuerpo y títulos), `10.0 pt` y `9.0 pt` (principalmente en tablas/notas), `13.0 pt` (8 caracteres residuales).
- **Interlineado:**
  - En estilos `Heading 1`–`6`, `Title`, `Subtitle` y párrafos de Cap. I/Bibliografía: `line="480"` (`2.0` — **interlineado doble**).
  - En el borrador de Cap. II ya incluido en el `.docx`: `line="360"` (`1.5` — **interlineado 1.5**), con espaciado posterior `after="120"` (6 pt).
  - En portada e índices: `line="240"` (`1.0` — sencillo).
- **Sangría:** Primera línea `1.27 cm` (`0.5 in`) en párrafos narrativos; sangría francesa `1.27 cm` / `2.54 cm` en listas y referencias bibliográficas (`left="1.27"`, `hanging="2.54"`).
- **Alineación:** Mixta en el borrador: `both` (justificado, 336 párrafos, predominante en Cap. II), `left` (izquierda, 333 párrafos, predominante en Cap. I y títulos `Heading 2`–`6`), `center` (37 párrafos, portada, `Heading 1` y ecuaciones).
- **Numeración y jerarquía de subtítulos:**
  - Portada + Preliminares + `CAPÍTULO I: MARCO DE REFERENCIA` (con `2. ANTECEDENTES`, `3. DESCRIPCION Y FORMULACION DEL PROBLEMA`, `4. OBJETIVOS DE INVESTIGACIÓN`, `5. HIPÓTESIS`, `6. JUSTIFICACION, DELIMITACION Y ALCANCE`, `7. IDEA PRELIMINAR DE SOLUCIÓN O INTERVENCIÓN SISTÉMICA`) + `CAPÍTULO II: MARCO TEÓRICO` (numerado `2.1` a `2.14.1`) + `BIOGRAFÍAS` [sic] + `repositorio`.
- **Denominación de tablas y figuras:**
  - **Tablas:** Se denominan **`Tabla 1`** .. **`Tabla 8`** (estilo APA 7: número en línea propia, título descriptivo en línea siguiente, `Nota.` al pie).
  - **Figuras:** Se denominan **`Figura 1`** (estilo APA 7: número, título y `Nota.` al pie).
- **Estilo de citas y referencias:** **APA 7.ª edición** (autor-fecha en texto y lista alfabética con sangría francesa).

### 1.2 Comentarios, notas y textos resaltados en el `.docx`
- **Comentarios del docente guía:** **AUSENTES.** `word/comments.xml` contiene únicamente **1 comentario** (`id="0"`), escrito por el propio postulante (`author="Rodrigo Alvaro De la barra velasco"`, fecha `2026-11-06T19:09:25Z`) anclado al título:
  > *"Este documento es el canon de otros borradores solo cambiar si es nesesario(borrar este comentariocada vez que se presente)"*
- **Resaltados / colores de fuente:** 32 fragmentos con color de fuente distinto de negro automático (`#303030` gris oscuro en antecedentes copiados de otros borradores, `#1f1f1f` en sección 5.2/alcance de hardware, y `#1155cc` en el enlace GitHub final). No hay anotaciones ni correcciones del docente guía.

### 1.3 Requisitos de la Guía Institucional PDF (`guia-orientadora-talleres-grado-paneles 2-26.pdf`)
- **Título oficial del Capítulo II según guía:** **`Capítulo II: Fundamentación teórica y legal`** (págs. 7–8 y 10–11).
- **Estructura obligatoria / orientadora del Capítulo II:**
  - **`2.1. Antecedentes y estado del arte`**
    - `2.1.1. Estudios previos pertinentes` (o `Estudios previos relacionados`)
    - `2.1.2. Aportes y vacíos relacionados con el proyecto` (o `Aportes, diferencias y vacíos identificados`)
  - **`2.2. Bases teóricas y tecnológicas`**
    - `2.2.1. Modelos y fundamentos que sustentan el estudio` (o `Teorías y modelos relacionados con el problema`)
    - `2.2.2. Fundamentos tecnológicos, si corresponden` (o `Fundamentos tecnológicos o disciplinares pertinentes`)
  - **`2.3. Marco conceptual y contextual`**
    - `2.3.1. Conceptos centrales` (o `Conceptos clave definidos para el estudio`)
    - `2.3.2. Contexto institucional y marco legal, cuando aplique` (o `Contexto institucional o marco legal, si corresponde`)
- **Diferencia de modalidad (Cuadro 4, pág. 4):**
  - *Tesis:* comprender, interpretar, explicar o analizar un problema con base en evidencia → documento de investigación con resultados y discusión.
  - *Proyecto de grado:* diseñar, desarrollar y evaluar una solución ante una necesidad identificada → propuesta o solución tecnológica fundamentada y validada.
- **Criterios de calidad (Cuadro 13, pág. 16):** Coherencia, Fundamentación (fuentes pertinentes y actuales que sustentan decisiones), Viabilidad, Rigor, Pertinencia de la solución, Ética, Comunicación.
- **Errores a evitar (Sección 10, pág. 16):** Elegir tecnología antes de delimitar el problema; confundir metodología de ingeniería con diseño metodológico de investigación; formular objetivos como tareas técnicas; afirmar mejoras sin indicadores/evidencia; incluir variables por costumbre; presentar matrices como sustituto de argumentación.
- **Nota de formato de la guía:** La guía usa **`Cuadro 1`..`Cuadro 13`**, mientras el borrador `.docx` usa **`Tabla 1`..`Tabla 8`** (APA 7).

---

## 2. Síntesis del Contenido Actual del Borrador `.docx`

### 2.1 Objetivos, Pregunta e Hipótesis (Capítulo I del `.docx`)
- **Pregunta general (3.2.1):** *¿Cómo mejorar el monitoreo y control de las condiciones microclimáticas, así como la identificación de plagas en cultivos de papa (Solanum tuberosum) desarrollados en invernaderos, mediante la implementación de un sistema automatizado basado en tecnologías IoT e inteligencia artificial?*
- **Objetivo general (4.1):** *Desarrollar un sistema automatizado para el monitoreo y control de las condiciones microclimáticas y la detección oportuna de posibles plagas o anomalías visibles en cultivos de papa (Solanum tuberosum) desarrollados en invernaderos, mediante la integración de tecnologías IoT, control PID e inteligencia artificial basada en visión artificial.*
- **Objetivos específicos (4.1.1):**
  1. Implementar un módulo de monitoreo basado en tecnologías IoT para medir y registrar las variables microclimáticas del invernadero, incluyendo la temperatura, la humedad relativa y la humedad del suelo.
  2. Desarrollar un módulo de control automático basado en un controlador PID y actuadores que permitan regular las variables ambientales definidas para el invernadero, de acuerdo con los valores de referencia establecidos para el cultivo de papa.
  3. Implementar un módulo de visión artificial basado en el modelo YOLOv 26 para detectar posibles plagas o anomalías visibles en las plantas de papa mediante el análisis de imágenes, evaluando su desempeño con un conjunto de imágenes de prueba.
- **Hipótesis (5.1):** La implementación de un sistema ciberfísico automatizado (IoT, control PID, visión por computadora) permitirá mejorar el monitoreo y la regulación microclimática, así como la detección oportuna de posibles plagas y anomalías visibles en *Solanum tuberosum*.

### 2.2 Variables e Indicadores (Tabla 1 y Sección 5.2 del `.docx`)
1. **Variable Independiente:** *Sistema integrado IoT–PID–IA* (Nominal/Categórica: Nivel 0 manual / Nivel 1 automatizado).
2. **Variable Dependiente 1:** *Calidad del monitoreo ambiental* — Disponibilidad de datos ($\ge 98\%$), Latencia de red ($\le 5\text{ s}$), Contenido volumétrico de agua (% VWC con calibración gravimétrica).
3. **Variable Dependiente 2:** *Desempeño de la regulación microclimática* — Error en estado estacionario ($e_{ss} \le 5\%$), Oscilación/sobretemperatura ($\le 2\,^\circ\text{C}$), Tiempo fuera de setpoint reducido $> 60\%$, Índice integral IAE.
4. **Variable Dependiente 3:** *Desempeño de la detección visual* — $\text{mAP@0.5} \ge 0.80$, $\text{F1-score} \ge 85\%$, Latencia de alerta temprana $\le 30\text{ min}$ (severidad $\le 5\%$). *(Nota: Tabla 1 dice "YOLOv8" por errata).*
5. **Indicador Complementario:** *Consumo de recursos hídricos* ($\text{L/m}^2/\text{semana}$).

### 2.3 Cultivo, Plagas y Ubicación
- **Cultivo:** Papa (*Solanum tuberosum L.*); en antecedentes y bases se citan también *S. phureja* y referencias a variedades andinas (sin definir variedad específica para el ensayo físico).
- **Plagas/enfermedades objetivo (según `.docx`):** Tizón tardío (*Phytophthora infestans*) y Mosca blanca (*Bemisia tabaci* / *Trialeurodes vaporariorum*). *(En el código real `vision_service.py`: `tizon_tardio`, `tizon_temprano`, `hoja_sana`, `mosca_minadora`, `pulgon`, `polilla_papa`).*
- **Ubicación / Institución:** Universidad Salesiana de Bolivia, La Paz - Bolivia (~3.600 m s. n. m. en `/tesis/`, sin dirección ni coordenadas exactas).

### 2.4 Componentes: Borrador `.docx` vs. Proyecto Real en Código
| Subsistema | Declarado en Borrador `.docx` | Implementado en Código Real (`/firmware`, `/server`, `/web`, `docker-compose.yml`) |
| :--- | :--- | :--- |
| **MCU / Nodo** | ESP32 (y mención genérica a SBC Raspberry Pi 4/5) | **ESP32 DevKit V1** (30 pines, C++/PlatformIO, 10 Hz PID, 1 Hz MQTT, WDT 10 s) |
| **Sensores** | SHT31 / DHT22 (aire T/HR), capacitivo de suelo; RHT03/DS18B20 en antecedentes | **SHT31** (I2C `0x44` T/HR aire), **BH1750** (I2C luxómetro), **DS18B20** (OneWire T suelo), **Capacitivo suelo v1.2** (`GPIO 34`), **Flotador nivel agua** (`GPIO 35`) |
| **Actuadores** | Extractores axiales PWM (SSR) + micro-nebulización neumática (**AirWet**) | **Calefactor 220V SSR** (`GPIO 23`, ventana 2000 ms) + **Extractor 12V MOSFET IRLZ44N PWM 25 kHz** (`GPIO 19`) en *split-range*; **Humidificador relé** (`GPIO 18`); **Bomba riego relé** (`GPIO 26`) |
| **Control PID** | Dos lazos desacoplados (Lazo 1 T° PWM; Lazo 2 HR banda muerta) | **Lazo único interno de T°** en ESP32 (`dt=0.1 s`, filtro Hampel+EMA, derivada sobre PV, anti-windup clamping, *split-range* [-100, +100]) + **Lazo externo supervisor en cascada** (`worker.py`) |
| **IA / Visión** | **YOLO26** + **SAHI** (Tabla 1 dice YOLOv8); clases: *P. infestans* y *B. tabaci* | **YOLO26n / YOLO11n** (PyTorch/ONNX) + **SAHI** (320×320); pesos reales Colab (`PlantVillage` 3 clases foliares, `PlantDoc` 2 clases foliares); `CLASES_PAPA` (6 clases, sin *B. tabaci*); **XGBoost + SHAP** para fusión de riesgo |
| **Protocolos / Red** | MQTT (Mosquitto), Wi-Fi, REST API | **Mosquitto 2.0.18** (auth PBKDF2-SHA512), Wi-Fi 2.4 GHz, FastAPI REST, Telegram Bot |
| **Plataforma / BD** | Node-RED, PostgreSQL / TimescaleDB o InfluxDB, Angular | **Telegraf 1.30.0 → InfluxDB 2.7.5 → Grafana 10.4.1**, **FastAPI**, **Django** (`web/`), **SQLite WAL** |

### 2.5 Normas y Estándares Ya Citados en el `.docx`
- **Ingeniería / Software / IoT:** VDI 2206, IEC 61508, ISO/IEC 30141, ITU-T Y.4000, IEEE P2413, IEEE 802.11 b/g/n, OASIS / ISO/IEC 20922 (MQTT), RFC 7252 (CoAP), ISO 8601, ISO/IEC 25010.
- **Ausentes:** Todo el marco legal boliviano e institucional USB (CPE, Ley 164, Ley 300, Ley 144, etc.).

### 2.6 Lista Completa de Referencias Ya Existentes en el `.docx`
**En Cap. II (`2.14.1`, 76 referencias):** A1 Digital (2026); Acuña et al. (2023); Agrios (2005); AGROPERÚ Informa (2022); AgroTech Campus (2024); Aguilar Polit (2025); AHDB Horticulture (2020); Akyon et al. (2022); Alfaro Ruíz (2001); Amjoud & Amrouch (2023); Andrade-Piedra et al. (2005); Arias Barragán et al. (2022); Åström & Hägglund (1995); Atzori et al. (2010); Bequette (2010); Blas Lozano et al. (2024); Brodribb & Jordan (2011); CABI BioProtection Portal (2023); Camacho et al. (2020); Chanchí-Golondrino et al. (2022); Chen & Guestrin (2016); Cruz-Trujillo et al. (2021); Devaux et al. (2020); EPN (2022); Farooq & Akram (2021); Farooq et al. (2020); Fawcett (2006); FAPI (2020); Flores Vargas (2020); Gallego (2022); García Cortes et al. (2018); Goodfellow et al. (2016); Gordillo-Gaitán (2024); Grupo Garatu (2017); Gutiérrez (2020); Haverkort (2018); Hernández-Sampieri & Mendoza (2018); Huamán (2017); ISPA (2021); Kläring (2001); Kokalj (2026); Koppert México (2023); Kushner et al. (2024); LeCun et al. (2015); Liu et al. (2021); Martin (2017); Medicina Buenos Aires (2018); Medina Corini (2024); Mejía Ugalde (2019); Mohanty et al. (2016); Muñoz-Mendoza & Chancay-Garcia (2026); NIST (2018); Ogata (2010); FAO (2021); Padilla et al. (2020); Pereira de Freitas Neto et al. (2026); Pérez Rojas & Cortés (2018); Pineda Medina et al. (2023); Roa Delgado (2022); Romero Molano & Orduz Pérez (2026); Seginer (2002); Skogestad (2003); Skogestad (2004); Struik (2007); Tangarife et al. (2020); Ultralytics (2026); Van Ooteghem (2007); van Straten et al. (2011); Vargas Díaz et al. (2026); Villazante Choque (2022); Wilches Ortiz et al. (2022a); Wilches-Ortiz et al. (2023); Wolfert et al. (2017); Yeerjiang et al. (2024); Zambon et al. (2019); Ziegler & Nichols (1942).  
**Nota:** Se citan en texto pero faltan en `2.14.1`: *Barreto (2022)*, *IPM Decisions (2023)*, *Smelpro (2023)*, *Sensio (2020)*, *UConn (2021)*, *Way & Oren (2010)*, *Wiener (1948)*, *Yamori et al. (2014)*, *Zhao & Sheng (2025)*.  
**En sección `BIOGRAFÍAS` [sic] (14 referencias, duplicadas de `2.14.1`):** Aguilar Polit (2025), Andrade-Piedra et al. (2005), Chanchí-Golondrino et al. (2022), Cruz-Trujillo et al. (2021), Flores Vargas (2020), García Cortes et al. (2018), Medina Corini (2024), Mejía Ugalde (2019), Pérez Rojas & Cortés (2018), Pineda Medina et al. (2023), Roa Delgado (2022), Romero Molano & Orduz Pérez (2026), Tangarife et al. (2020), Villazante Choque (2022).

### 2.7 Glosario / Siglas y Conceptos Requeridos por Capítulos I y III–VI
- **Siglas presentes en `.docx` y código:** IoT, PID, IA, CPS, Edge AI, FOPDT, SIMC, IMC, MPC, VPD/DPV, HR, VWC, PWM, SSR, MOSFET, ADC, I2C, OneWire, WDT, EMA, MQTT, QoS, CoAP, HTTP, REST, JSON, WAL, CNN, YOLO, NMS, DFL, SAHI, IoU, mAP, MIP, NDE/EIL, UDE/ET, LWH, SHAP, TPE, Optuna, XGBoost.
- **Conceptos de Cap. I, Cap. III (`/tesis/cap3_diseno_metodologico.md`) y futuros Cap. IV–VI que Cap. II debe fundamentar:**
  1. Filtrado digital de señales en borde (Hampel + EMA) y psicrometría andina (altitud ~3.600 m s. n. m., Tetens, Magnus, VPD, punto de rocío).
  2. Modelado FOPDT, optimización bayesiana con Optuna (TPE), control PID discreto en rango partido (*split-range*) con derivada sobre la medida (*anti-derivative kick*) y *anti-windup* condicional, y control en cascada (lazo interno 10 Hz + lazo supervisor).
  3. Detección con YOLO26n / YOLO11n + inferencia particionada SAHI (320×320), fuga de datos (*data leakage*) por hash de píxeles, semántica de cajas (hoja completa vs. lesión).
  4. Fusión multimodal de riesgo fitopatológico (heurística ponderada + XGBoost calibrado isotónicamente + explicabilidad SHAP).
  5. Diseño cuasiexperimental en bloques apareados (Nivel 0 vs. Nivel 1), pruebas estadísticas no paramétricas (Mann-Whitney / Wilcoxon), Modelo en V (VDI 2206) y marco legal boliviano e institucional USB.

---

## 3. Matriz de Trazabilidad del Título hacia el Capítulo II (Estructura Guía USB)

| Término del Título | Sección del Cap. II (Guía USB) | Contenidos Teóricos / Legales a Cubrir | Capítulos Dependientes |
| :--- | :--- | :--- | :--- |
| **Prototipo** | `2.2.1` / `2.2.2` / `2.3.2` | Modelo en V (VDI 2206 / IEC 61508), escala de laboratorio, límites de transferencia escalar, normativa USB. | Cap. I, III, IV, V, VI |
| **Sistema integrado** | `2.2.1` / `2.2.2` | Teoría General de Sistemas (TGS), Cibernética (homeostasis), Sistemas Ciberfísicos (CPS, Modelo 3C), arquitectura en cascada. | Cap. I, III, IV, V |
| **IoT** | `2.1.1` / `2.2.2` | Arquitectura IoT 4 capas (ISO/IEC 30141), ESP32, sensores (SHT31, DS18B20, BH1750, capacitivo), filtros Hampel/EMA, MQTT (ISO/IEC 20922), Telegraf/InfluxDB/Grafana/FastAPI/Django/SQLite, Ley 164. | Cap. I, III, IV, V |
| **PID** | `2.1.1` / `2.2.1` / `2.2.2` | Lazo abierto vs. cerrado, PID continuo/discreto, anti-windup, derivada sobre PV, *split-range* (SSR + PWM), FOPDT, Ziegler-Nichols, Skogestad SIMC, Optuna (TPE), índices IAE/ISE/ITAE/$e_{ss}$. | Cap. I, III, IV, V |
| **Inteligencia artificial** | `2.1.1` / `2.2.2` | CNN, Transfer Learning, YOLO26n/YOLO11n (NMS-free, ProgLoss, STAL, MuSGD), SAHI, métricas (IoU, Precision, Recall, F1, mAP@0.5), fusión multimodal (XGBoost + SHAP). | Cap. I, III, IV, V |
| **Regulación microclimática** | `2.2.1` | Termodinámica de invernaderos (balance térmico y de masa hídrica), altitud de La Paz (~3.600 m s. n. m.), psicrometría (Tetens, Magnus, VPD/DPV, punto de rocío). | Cap. I, III, IV, V |
| **Detección temprana de plagas** | `2.1.1` / `2.2.1` / `2.3.1` | Triángulo epidemiológico, MIP (NDE/UDE), *Phytophthora infestans* (Criterios de Hutton, severidad $\le 5\%$), *Alternaria solani*, plagas entomológicas (*Bemisia tabaci* vs. clases en código), Ley 300 / Ley 144 / SENASAG. | Cap. I, III, IV, V |
| **Cultivo de papa** | `2.2.1` / `2.3.1` / `2.3.2` | Taxonomía (*Solanum tuberosum L.*), fenología (5 fases), termoperiodismo y setpoints por fase, importancia andina y soberanía alimentaria. | Cap. I, III, IV, V |
| **Invernadero** | `2.2.1` / `2.3.1` / `2.3.2` | Volumen de control protegido, cubierta selectiva, amortiguamiento térmico altiplánico, contexto institucional/laboratorio en La Paz. | Cap. I, III, IV, V |
