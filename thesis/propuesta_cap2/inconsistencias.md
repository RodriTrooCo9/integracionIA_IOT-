> Actualización del 01/12/2026: este documento conserva el diagnóstico anterior. Para identidad bibliográfica, fechas, cifras y pendientes actuales prevalece [verificacion_fuentes.md](verificacion_fuentes.md). Sus afirmaciones previas de verificación no constituyen una nueva validación.

# Registro de Inconsistencias y Contradicciones Detectadas

Este documento registra todas las contradicciones identificadas al contrastar:
1. **Borrador Word:** `/home/rodrigo/Desktop/IOTtesis/thesis/borrador/TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx`
2. **Guía Institucional PDF:** `/home/rodrigo/Downloads/guia-orientadora-talleres-grado-paneles 2-26.pdf`
3. **Código real del repositorio:** `firmware/esp32_control/`, `server/`, `web/`, `scripts/`, `docker-compose.yml`
4. **Propuesta previa en Markdown:** `/home/rodrigo/Desktop/IOTtesis/tesis/*.md`

> **Regla:** No se ha modificado ningún archivo original. Las decisiones sobre qué especificación prevalece quedan registradas en `pendientes.md`.

---

## 1. Inconsistencias Estructurales y Normativas (Borrador `.docx` vs. Guía PDF USB)

| ID | Aspecto | Borrador `.docx` | Guía Institucional PDF (`guia-orientadora...2-26.pdf`) | Impacto |
| :--- | :--- | :--- | :--- | :--- |
| **INC-01** | **Ubicación de Antecedentes (`2.1`)** | Los antecedentes (`2. ANTECEDENTES`, `2.1`, `2.1.1`, `2.1.2`, `2.1.3`) están colocados dentro del **Capítulo I**. | Los antecedentes (`2.1. Antecedentes y estado del arte`, `2.1.1`, `2.1.2`) pertenecen al **Capítulo II** (págs. 7 y 10). | Duplicación/desorden estructural entre Cap. I y Cap. II. |
| **INC-02** | **Título y numeración del Cap. II** | Se titula `CAPÍTULO II: MARCO TEÓRICO` y usa numeración propia `2.1` a `2.14.1`. | Se titula **`Capítulo II: Fundamentación teórica y legal`** y usa exactamente `2.1` (`2.1.1`, `2.1.2`), `2.2` (`2.2.1`, `2.2.2`), `2.3` (`2.3.1`, `2.3.2`). | El borrador actual no sigue el esquema oficial del primer panel USB. |
| **INC-03** | **Marco Legal e Institucional (`2.3.2`)** | **Ausente** en el borrador `.docx` (solo cita normas técnicas ISO/IEC/IEEE/VDI). | Exige `2.3.2. Contexto institucional y marco legal, cuando aplique` (págs. 7 y 10). | Vacío normativo boliviano e institucional USB (a diferencia de `/tesis/cap2_marco_teorico.md` §2.7 que sí lo incluye). |
| **INC-04** | **Denominación de Tablas vs. Cuadros** | Usa **`Tabla 1`**..**`Tabla 8`** (estilo APA 7). | Usa **`Cuadro 1`**..**`Cuadro 13`**. | Requiere confirmar con docente guía si prevalece APA 7 (`Tabla`) o la guía (`Cuadro`). |
| **INC-05** | **Modalidad en portada** | Dice `TESIS / TESIS DE GRADO`. | Distingue `Tesis` (explicar/analizar problema) vs. `Proyecto de grado` (diseñar, desarrollar y evaluar solución tecnológica, Cuadro 4, pág. 4). | El contenido técnico corresponde más a *Proyecto de grado* aunque la portada dice *Tesis de grado*. |

---

## 2. Inconsistencias Internas dentro del Propio Borrador `.docx`

| ID | Ubicación en `.docx` | Contradicción / Errata interna |
| :--- | :--- | :--- |
| **INC-06** | Portada (línea 8) | `Docente Guía: Lic. / Ing. Freddy Cosme Garnica Carrasco` (título profesional ambiguo `Lic. / Ing.`). |
| **INC-07** | Cap. I §2.1.1 (línea 32) | Oración truncada: `...reconocer los límites de transferencia al prototipo para .` |
| **INC-08** | Cap. I §3.1 (línea 79) | Texto duplicado por error de edición: `la falta de telemetría ambiental continua, y la eficiencia en la regulación protegida tradicional: la falta de telemetría ambiental continua, la ineficiencia en la regulación...` |
| **INC-09** | Cap. I §3.2 y §3.2.1 | Numeración repetida: aparecen dos secciones `3.2` (`3.2 Problema principal y pregunta general` y `3.2 Soluciones propuestas`) y dos `3.2.1` (`3.2.1 Pregunta general` y `3.2.1 Solución al problema principal`), además de dos `3.2.2`. |
| **INC-10** | Cap. I Tabla 1 vs. resto del `.docx` | La Tabla 1 (fila 4) dice **`YOLOv8`** (`Concordancia entre las predicciones de YOLOv8...`), mientras que Resumen, §4.1.1, §5.2.1.A y Cap. II §2.8.2 dicen **`YOLOv 26` / `YOLO26`**. |
| **INC-11** | Cap. I §6.1 y §7.2 vs. Cap. II | Cap. I §6.1 dice `requerirá resolver la decisión pendiente` y §7.2 dice `sin fijar una marca de hardware, una tecnología de backend o una versión de YOLO que permanezcan por decidir`, pero Cap. II ya fija ESP32, SHT31, MQTT, YOLO26, etc. |
| **INC-12** | Cap. I §5.2.1.B, C, D, E | Faltan símbolos matemáticos omitidos al pegar fórmulas (p. ej., `Latencia de transmisión ():`, `temperatura del aire ( en °C)`, `Variable regulada: Estrategia:`, `fijado en un umbral ,`, `expresado estrictamente en .`). |
| **INC-13** | Cap. II §2.14.1 vs. `BIOGRAFÍAS` | El título final dice **`BIOGRAFÍAS`** (errata por *Bibliografía*) y repite 14 referencias ya listadas en `2.14.1` (con variaciones, p. ej. Mejía Ugalde 2019 aparece como UAQ en `2.14.1` y como CINVESTAV en `BIOGRAFÍAS`). |
| **INC-14** | Citas en texto vs. `2.14.1` | Se citan 9 autores en el cuerpo del Cap. II que **no figuran** en la lista `2.14.1`: *Barreto (2022)*, *IPM Decisions (2023)*, *Sensio (2020)*, *Smelpro (2023)*, *UConn (2021)*, *Way & Oren (2010)*, *Wiener (1948)*, *Yamori et al. (2014)*, *Zhao & Sheng (2025)*. |
| **INC-15** | Formato interno del `.docx` | Interlineado mixto (`2.0` en Cap. I y `1.5` en Cap. II), alineación mixta (`left` en Cap. I y `both` en Cap. II), y fuentes residuales `Gungsuh` y `Cardo` mezcladas con `Times New Roman`. |

---

## 3. Inconsistencias Críticas: Borrador `.docx` vs. Código Real del Repositorio

| ID | Componente / Dominio | Qué dice el Borrador `.docx` | Qué existe en el Código Real (`/firmware`, `/server`, `/web`, `docker-compose.yml`) |
| :--- | :--- | :--- | :--- |
| **INC-16** | **Sensores ambientales y edáficos** | Cita **SHT31 / DHT22** para T/HR y sensor capacitivo de suelo (en antecedentes también RHT03). No menciona sensor de luz ni de temperatura de suelo ni flotador. | `config_invernadero.h` y `main.cpp` implementan: **SHT31** (I2C `0x44`), **BH1750** (luxómetro I2C), **DS18B20** (OneWire T° suelo), **capacitivo suelo v1.2** (`GPIO 34`) y **flotador digital de nivel de agua** (`GPIO 35`). No usa DHT22. |
| **INC-17** | **Actuadores y lazos de control PID** | Declara **dos lazos PID desacoplados**: Lazo 1 (T° con extractores axiales PWM vía SSR) y Lazo 2 (HR con **micro-nebulización neumática AirWet** y banda muerta). No menciona calefactor ni bomba de riego en los lazos PID. | `main.cpp` implementa **un único lazo PID discreto de temperatura** (`dt=0.1 s`, `10 Hz`) en **rango partido (*split-range* [-100, +100])**: salida positiva comanda **Calefactor 220V vía SSR** (`GPIO 23`, ventana 2000 ms) y salida negativa comanda **Extractor 12V vía MOSFET PWM 25 kHz** (`GPIO 19`). Además define relés Active-LOW para **humidificador** (`GPIO 18`) y **bomba de riego** (`GPIO 26`), sin marca *AirWet*. El control de HR/riesgo se supervisa en cascada desde `server/app/worker.py`. |
| **INC-18** | **Plagas y enfermedades objetivo** | Delimita estrictamente a **Tizón tardío (*Phytophthora infestans*)** y **Mosca blanca (*Bemisia tabaci*)** (Resumen, §5.2.1.D, Cap. II §2.5). Cap. I Límites menciona "pulgones o mosca blanca". | `vision_service.py` define `CLASES_PAPA = {0: 'tizon_tardio', 1: 'tizon_temprano', 2: 'hoja_sana', 3: 'mosca_minadora', 4: 'pulgon', 5: 'polilla_papa'}`. **No existe la clase `mosca_blanca` (*Bemisia tabaci*)** en el código ni hay pesos reales entrenados para insectos (los pesos reales en `data/models/entrenados_colab/` son de `PlantVillage` 3 clases foliares y `PlantDoc` 2 clases foliares: `tizon_tardio` y `tizon_temprano`). |
| **INC-19** | **Cámara y unidad de cómputo Edge** | Cita cámara genérica o **ESP32-CAM OV2640** + **SBC tipo Raspberry Pi 4/5** o servidor local. | No hay código de firmware para ESP32-CAM en `firmware/`. El backend corre en contenedores Docker en PC/servidor local (`docker-compose.yml`). |
| **INC-20** | **Plataforma de software y bases de datos** | Cita **Node-RED**, **PostgreSQL / TimescaleDB o InfluxDB**, **FastAPI**, **Angular**, y en Tabla 1 dice `base de datos MQTT / Node-RED`. | `docker-compose.yml` y `/web` implementan: **Eclipse Mosquitto 2.0.18 + Telegraf 1.30.0 + InfluxDB 2.7.5 + Grafana 10.4.1 + FastAPI + SQLite WAL (`invernadero_relacional.db`) + Django (`web/`) + Telegram Bot**. No existen Node-RED, PostgreSQL/TimescaleDB ni Angular. |
| **INC-21** | **Fusión multimodal de riesgo (XGBoost + SHAP)** | El `.docx` **no menciona** el modelo de fusión multimodal de riesgo bioclimático con **XGBoost calibrado isotónicamente + SHAP** ni el lazo supervisor en cascada (`worker.py`). | `server/app/worker.py` implementa el **lazo supervisor en cascada** con 24 *features* bioclimáticas, fusión ponderada heurística (`0.45*Clima + 0.35*Visión + 0.20*Tendencia`) o **XGBoost** opt-in (`riesgo_xgboost_calibrado.joblib`), además de alertas por **Telegram**. |
| **INC-22** | **Caudalímetro / Consumo hídrico** | Tabla 1 y §2.10.3 exigen `Fluxómetro caudalímetro digital en la línea de suministro` para medir $\text{L/m}^2/\text{semana}$. | En `firmware/esp32_control/` **no existe** ningún sensor de flujo/caudalímetro conectado ni lectura de volumen de agua en litros. |
| **INC-23** | **Propuesta `/tesis/*.md` vs. `.docx`** | El `.docx` mantiene la versión antigua (con Node-RED, AirWet, Mosca Blanca, sin marco legal). | `/tesis/cap2_marco_teorico.md` ya refleja el código real (SHT31, BH1750, DS18B20, *split-range*, Optuna, XGBoost+SHAP, Mosquitto+Telegraf+InfluxDB+Grafana+FastAPI+Django+SQLite, Marco Legal boliviano), pero su numeración (`2.1` a `2.8`) tampoco coincide con la numeración `2.1`–`2.3` de la Guía PDF USB. |
