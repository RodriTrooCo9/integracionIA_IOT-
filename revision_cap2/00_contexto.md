# 00 · Auditoría del Contexto Completo de la Tesis (`00_contexto.md`)

**Agente:** AGENTE 0 – AUDITOR DEL CONTEXTO (FASE 1, solo lectura)  
**Título de la tesis evaluado:** *"PROTOTIPO DE SISTEMA INTEGRADO IOT–PID–INTELIGENCIA ARTIFICIAL PARA LA REGULACIÓN MICROCLIMÁTICA Y DETECCIÓN TEMPRANA DE PLAGAS EN EL CULTIVO DE PAPA BAJO INVERNADERO"*  
**Fecha de auditoría:** 2026-11-18  

---

## 1. Versiones de la Tesis y Ubicación Exacta del Capítulo II

Al inspeccionar el repositorio `/home/rodrigo/Desktop/IOTtesis/` se identificaron **tres versiones distintas** con un Capítulo II existente, además de la Guía Institucional USB:

| Versión detectada | Ruta | Tamaño / Párrafos / Tablas | Ubicación y extensión real del Cap. II (LibreOffice PDF) | Estructura usada en Cap. II |
| :--- | :--- | :---: | :--- | :--- |
| **Borrador oficial indicado en prompt** | `thesis/borrador/TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx` | `1.250.914 B`, `747` párrafos, `8` tablas | Párrafos `P343`–`P722` (`CAPÍTULO II: MARCO TEÓRICO` hasta `2.14.1` + `BIOGRAFÍAS` en `P723`). En PDF (`100` págs. totales): **págs. 29–97 (~69 págs.)** + `BIOGRAFÍAS` **págs. 98–100**; **`20.324` palabras** en párrafos (excl. tablas). | Numeración propia `2.1`–`2.14.1` **sin** Marco Legal (`2.3.2`) y con `2. ANTECEDENTES` ubicados en Cap. I (págs. 10–20). |
| **Propuesta unificada previa (`propuesta_cap2`)** | `thesis/propuesta_cap2/TG-I_Tesis_alvaro_rodrigo_PROPUESTA_UNIFICADA.docx` *(y `.docx`/`.md` sueltos de Cap. II)* | `2.476.377 B`, `506` párrafos, `7` tablas | Párrafos `P287` en adelante (`CAPÍTULO II. FUNDAMENTACIÓN TEÓRICA Y LEGAL`). En PDF (`64` págs. totales; standalone `34` págs.): **22 págs. de cuerpo** + **12 págs. Referencias** (`92` citas). *(Nota técnica observada: los títulos del Cap. II tienen estilo `[normal]` en lugar de `Heading 1/2/3`).* | Estructura oficial USB `2.1` (`2.1.1`–`2.1.2`), `2.2` (`2.2.1`–`2.2.2`), `2.3` (`2.3.1`–`2.3.2`) + `Síntesis`. |
| **Versión Markdown/Docx de `/tesis/`** | `tesis/cap2_marco_teorico.md` y `tesis/Tesis_Capitulos_I_II_III_APA7.docx` | `74.293 B` `.md` / `7.542.073 B` `.docx` | Cap. II indexado desde pág. 24 a pág. 59 en TOC de ese `.docx`. | Numeración propia `2.1`–`2.8` (incluye `2.7 Marco legal`), no idéntica a `2.1`–`2.3.2` de la guía PDF. |
| **Guía Institucional USB** | `/home/rodrigo/Downloads/guia-orientadora-talleres-grado-paneles 2-26.pdf` | `1.014.533 B`, `19` páginas | Exige en págs. 7 y 10 la estructura de 3 niveles **`2.1.1`–`2.3.2`** bajo el título **`Capítulo II: Fundamentación teórica y legal`**. | `2.1.1`, `2.1.2`, `2.2.1`, `2.2.2`, `2.3.1`, `2.3.2`. |

---

## 2. Formato Detectado y Observaciones Previas del Docente

### 2.1 Formato XML real en `thesis/borrador/TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx`
- **Papel y márgenes:** `20,99 cm × 29,7 cm` (**A4**, orientación vertical; APA 7 estándar usa Carta `21,59 × 27,94 cm`). Márgenes: `2,54 cm` en los 4 lados.
- **Tipografía:** Estilos `Heading 1`–`3` y `Title` definidos con **`Times New Roman` `12 pt`** (`sz=24`). En el cuerpo del Cap. II (`P343`–`P722`) hay caracteres residuales con formato directo en **`Gungsuh`** (`1.018` caracteres) y **`Cardo`** (`273` caracteres).
- **Interlineado y alineación en `.docx`:** Inconsistente internamente: estilos `Heading 1`–`3` y Cap. I usan interlineado **doble** (`line="480"`, `2.0`), mientras que el Cap. II actual (`P343`–`P722`) usa **`line="360"` (`1.5`)** en `356` párrafos (`24` en `1.0`), alineación **`JUSTIFY`** en `267` párrafos (frente a `63` `LEFT` y `26` `CENTER`), cuando APA 7 exige alineación a la **izquierda** e interlineado **doble**.
- **Tablas y Figuras:** El borrador `.docx` rotula **`Tabla 1`**..**`Tabla 8`** y **`Figura 1`** (estilo APA 7: etiqueta en línea superior y `Nota.` al pie). En contraste, la **Guía PDF USB** rotula **`Cuadro 1`**..**`Cuadro 13`**.
- **Estilo de citas:** **APA 7.ª edición** (autor-fecha). En `1.2.docx` existe sección final titulada erróneamente `BIOGRAFÍAS` (`P723`) que duplica 14 referencias de `2.14.1`.

### 2.2 Comentarios y observaciones del docente guía
- **En `word/comments.xml` del borrador `1.2.docx`:** **0 comentarios del docente guía.** Solo existe **1 comentario** (`id="0"`) del propio postulante (*Rodrigo Alvaro De la barra velasco*, `2026-11-06T19:09:25Z`): *"Este documento es el canon de otros borradores solo cambiar si es nesesario(borrar este comentariocada vez que se presente)"*.
- En `propuesta_cap2/*.docx` y `tesis/*.docx`: `comments.xml` ausente (`0` comentarios).
- **`[DATO FALTANTE]`**: Posibles observaciones verbales o en correo/ficha del docente guía (`Lic. / Ing. Freddy Cosme Garnica Carrasco`) fuera del archivo `.docx`.

---

## 3. Objetivos, Pregunta, Hipótesis, Variables e Indicadores

### 3.1 Del borrador oficial (`thesis/borrador/1.2.docx`, Cap. I)
- **Objetivo General (`4.1`, `P243`):** *"Desarrollar un sistema automatizado para el monitoreo y control de las condiciones microclimáticas y la detección oportuna de posibles plagas o anomalías visibles en cultivos de papa (Solanum tuberosum) desarrollados en invernaderos, mediante la integración de tecnologías IoT, control PID e inteligencia artificial basada en visión artificial."*
- **Objetivos Específicos (`4.1.1`, `P245`–`P247`):**
  1. Implementar un módulo de monitoreo IoT para medir y registrar temperatura, humedad relativa y humedad del suelo.
  2. Desarrollar un módulo de control automático PID y actuadores para regular las variables ambientales definidas respecto a referencias para papa.
  3. Implementar un módulo de visión artificial basado en el modelo **`YOLOv 26`** para detectar posibles plagas o anomalías visibles en plantas de papa sobre conjunto de prueba.
- **Pregunta general (`3.2.1`, `P221`):** Cómo mejorar el monitoreo/control microclimático y la identificación de plagas en *S. tuberosum* bajo invernadero integrando IoT e IA.
- **Hipótesis (`5.1`, `P253`):** La implementación de un sistema ciberfísico automatizado (IoT, PID, IA por visión) mejorará el monitoreo, regulación microclimática y detección oportuna de plagas/anomalías visibles en *S. tuberosum*.
- **Variables e indicadores (`5.2` y `Tabla 1` / `Table[0]`):**
  - *V. Independiente:* Sistema integrado IoT–PID–IA (`Nivel 0: manual` vs. `Nivel 1: automatizado`).
  - *VD1 (Calidad de monitoreo):* Disponibilidad $\ge 98\%$, latencia $\le 5\text{ s}$, `% VWC` calibrado por gravimetría (menciona `base de datos MQTT / Node-RED`).
  - *VD2 (Regulación microclimática):* $e_{ss} \le 5\%$, $\Delta T \le 2\,^\circ\text{C}$, tiempo fuera de *setpoint* reducido $> 60\%$, `IAE` (menciona `SHT31 / DHT22`).
  - *VD3 (Detección visual):* $\text{mAP@0.5} \ge 0{,}80$, $\text{F1-score} \ge 85\%$, latencia de alerta $\le 30\text{ min}$ (severidad $\le 5\%$; **`Tabla 1` dice erróneamente `YOLOv8`**).
  - *Indicador complementario:* Consumo hídrico ($\text{L/m}^2/\text{semana}$) con `Fluxómetro caudalímetro digital`.

### 3.2 Contraste con `/tesis/cap1_introduccion.md` y `/tesis/cap3_diseno_metodologico.md`
Los capítulos elaborados en `/tesis/` amplían el alcance a **5 Objetivos Específicos (`OE1`–`OE5`)** y **8 protocolos experimentales (`E1`–`E8`)**:
- `OE1` (`E1`, `E6`, `E8`): `ESP32 DevKit V1`, `SHT31`, `DS18B20`, `BH1750`, capacitivo v1.2, flotador, filtro `Hampel + EMA`, `SSR` 220V + `MOSFET PWM 25 kHz`, `Mosquitto`, `Telegraf → InfluxDB v2 → Grafana`, `FastAPI`, `Django 6.1.2`, `SQLite WAL`.
- `OE2` (`E2`, `E3`, `E4`, `E8`): Modelado térmico **FOPDT** ($K, \tau, \theta$), sintonía bayesiana **`Optuna (TPE)`**, PID discreto a `10 Hz` en rango partido (*split-range*) con banda muerta $\pm 0{,}25\,^\circ\text{C}$, derivada sobre PV y *anti-windup* condicional ($\Delta\text{IAE} \le -25\%$ vs. On/Off, $M_p \le 5\%$, menor $TV_u$).
- `OE3` (`E5`, `E6`): Curaduría sin fuga por duplicados, comparación **`YOLO26n` vs. `YOLO11n`** + **`SAHI` (`320×320`)**.
- `OE4` (`E7`, `E8`): Fusión multimodal bioclimática-visual (`BlightManager`/Wallin + **`XGBoost`** isotónico + **`SHAP`**; $0{,}45 P_{\text{clima}} + 0{,}35 S_{\text{visión}} + 0{,}20 T_{48\text{h}}$) con alertas por `Telegram`.
- `OE5` (`E8`): Evaluación integral Nivel 1 vs. Nivel 0, permanencia `VPD` ($0{,}8\text{–}1{,}2\text{ kPa}$) y calidad `ISO/IEC 25010`.

---

## 4. Componentes Reales del Prototipo vs. Borrador `.docx`

| Subsistema | Declarado en `1.2.docx` | Implementado en Código Real (`firmware/`, `server/`, `web/`, `docker-compose.yml`) |
| :--- | :--- | :--- |
| **Microcontrolador / Edge** | `ESP32` (+ mención a `Raspberry Pi 4/5` en antecedentes/arquitectura) | `ESP32 DevKit V1` (`board = esp32dev`, PlatformIO, `10 Hz` PID, `1 Hz` MQTT, WDT `10 s`). Sin `Raspberry Pi` en el código. |
| **Sensores** | `SHT31` / `DHT22`, capacitivo de suelo, fluxómetro caudalímetro digital | `SHT31` (`I2C 0x44`), `BH1750` (`I2C 0x23`), `DS18B20` (`OneWire GPIO 4`), capacitivo `v1.2` (`GPIO 34`), flotador nivel agua (`GPIO 35`). **Sin `DHT22` ni caudalímetro en firmware.** |
| **Actuadores y Control** | 2 lazos PID desacoplados (`T°` extractores PWM SSR; `HR` micro-nebulización neumática `AirWet` banda muerta) | 1 lazo PID discreto de temperatura *split-range* (`GPIO 23` calefactor 220V `SSR` ventana `2000 ms`; `GPIO 19` extractor 12V `MOSFET PWM 25 kHz`) + relés `Active-LOW` humidificador (`GPIO 18`) y bomba (`GPIO 26`) inicializados en `setup()` + lazo supervisor en cascada (`worker.py`). **Sin marca `AirWet`.** |
| **IA y Fusión** | `YOLO26` (`YOLOv8` en `Tabla 1`) + `SAHI` | `YOLO26n` / `YOLO11n` (PyTorch + ONNX Runtime opt-in) + `SAHI 320×320`, pesos reales Colab (`PlantVillage` 3 clases, `PlantDoc` 2 clases foliares) + **`XGBoost` calibrado + `SHAP`** + `Optuna (TPE)`. |
| **Protocolos / Plataforma** | `MQTT` (`Mosquitto`), `Wi-Fi`, `REST API`, `Node-RED`, `PostgreSQL / TimescaleDB` o `InfluxDB`, `Angular` | `Mosquitto 2.0.18` (auth PBKDF2-SHA512), `Wi-Fi 2.4 GHz`, `Telegraf 1.30.0`, `InfluxDB 2.7.5`, `Grafana 10.4.1`, `FastAPI`, `Django 6.1.2`, `SQLite WAL`, `Telegram Bot`. **Sin `Node-RED`, `PostgreSQL/TimescaleDB` ni `Angular`.** |

---

## 5. Cultivo, Plagas, Institución, Normas y Glosario

- **Cultivo:** Papa (*Solanum tuberosum L.*); sin variedad específica fijada aún para ensayo de campo en `1.2.docx` (se mencionan variedades andinas / *S. phureja* en antecedentes).
- **Plagas y enfermedades objetivo:**
  - En `1.2.docx`: **Tizón tardío (*Phytophthora infestans*)** y **Mosca blanca (*Bemisia tabaci* / *Trialeurodes vaporariorum*)** (Cap. I Límites menciona también pulgones).
  - En código real (`vision_service.py`): `CLASES_PAPA = {0: 'tizon_tardio', 1: 'tizon_temprano', 2: 'hoja_sana', 3: 'mosca_minadora', 4: 'pulgon', 5: 'polilla_papa'}` (**no incluye `mosca_blanca`**; pesos entrenados actuales cubren solo enfermedades foliares).
- **Institución y lugar:** **Universidad Salesiana de Bolivia (USB)** — Carrera de Ingeniería de Sistemas, La Paz - Bolivia (altitud ~3.600 m s. n. m.; sin dirección/coordenadas exactas en `1.2.docx`).
- **Normas ya citadas en `1.2.docx`:** VDI 2206, IEC 61508, ISO/IEC 30141, ITU-T Y.4000, IEEE P2413, IEEE 802.11 b/g/n, OASIS / ISO/IEC 20922 (MQTT), RFC 7252 (CoAP), ISO 8601, ISO/IEC 25010. **Cero leyes bolivianas en `1.2.docx`.**
- **Glosario y siglas principales en uso (`1.2.docx`):** IoT, PID, IA, CPS, Edge AI, FOPDT, SIMC, IMC, MPC, VPD/DPV, HR, VWC, DDS, PWM, SSR, MOSFET, ADC, I2C, MQTT, CoAP, HTTP, CNN, YOLO, NMS, DFL, SAHI, IoU, mAP, MIP, NDE/EIL, UDE/ET. (Faltan definir explícitamente siglas usadas en Cap. I y código: `LWH`, `Hampel`, `EMA`, `TPE`, `Optuna`, `XGBoost`, `SHAP`, `WAL`, `OneWire`, `WDT`, `VDI 2206`).

---

## 6. Matriz de Trazabilidad (Título y Objetivos → Cap. II del Borrador `1.2.docx` vs. Otras Versiones)

| Elemento a fundamentar | Ubicación en Cap. II de `1.2.docx` (auditoría base) | Estado en `1.2.docx` | Nota comparativa (`propuesta_cap2/` / `/tesis/`) |
| :--- | :--- | :---: | :--- |
| **Término 1: Prototipo** | `2.10` (Modelo VDI 2206) y `2.9.1` (ESP32) | **PARCIAL / MEZCLADO** | Mezcla fundamentación teórica con reglas de diseño/evaluación propias de Cap. III (`2.10`, `2.12`). |
| **Término 2: Sistema integrado** | `2.2.3` (TGS/Cibernética) y `2.6.3` (CPS modelo 3C) | **CUBIERTO** | `propuesta_cap2` añade explícitamente cascada + fusión multimodal (`2.2.1.2`, `2.2.1.3`). |
| **Término 3: IoT** | `2.6` (`2.6.1`–`2.6.3`), `2.9.2` | **CUBIERTO CON INCONSISTENCIAS** | `2.6`/`2.9.2` cita Node-RED/TimescaleDB/Angular en lugar del stack real (`InfluxDB/Telegraf/Grafana/FastAPI/Django/SQLite`). |
| **Término 4: PID** | `2.7` (`2.7.1`–`2.7.3`) | **PARCIAL** | Cubre FOPDT, ZN/CC/SIMC, pero omite *split-range*, Optuna TPE, filtro Hampel+EMA y control en cascada usados en código y Cap. III. |
| **Término 5: Inteligencia artificial** | `2.8` (`2.8.1`–`2.8.3`) | **PARCIAL** | Cubre CNN, YOLO26 y SAHI; **NO CUBRE** `XGBoost`, calibración isotónica/Brier ni explicabilidad `SHAP` (`OE4`/Cap. III). |
| **Término 6: Regulación microclimática** | `2.4` (`2.4.1`–`2.4.4`) | **CUBIERTO CON EXCESO** | Balance térmico/hídrico, DPV y gravimetría; incluye detalles de instrumentación cercanos al diseño propio de Cap. III. |
| **Término 7: Detección temprana de plagas** | `2.5` (`2.5.1`–`2.5.3`) | **PARCIAL** | Cubre *P. infestans* (Hutton) y *B. tabaci*, pero **NO CUBRE** `Alternaria solani` (*tizón temprano*), `mosca_minadora`, `pulgón` ni `polilla_papa` del código real. |
| **Término 8: Cultivo de papa** | `2.3` (`2.3.1`–`2.3.3`) | **CUBIERTO** | Fisiología, fenología, fotoasimilados y rangos termo-hídricos (*S. tuberosum*). |
| **Término 9: Invernadero** | `2.2.2`, `2.4.1`, `2.4.2` | **CUBIERTO** | Volumen de control termodinámico y agricultura protegida (sin especificar datos de La Paz en `2.3.2` porque falta `2.3.2`). |
| **Antecedentes (`2.1` Guía USB)** | Están en **Cap. I (`2. ANTECEDENTES`, `P156`–`P212`)**, no en Cap. II | **MAL UBICADO / AUSENTE EN CAP. II** | Incumple estructura obligatoria `2.1` (`2.1.1`–`2.1.2`) de la guía PDF USB. |
| **Marco legal y contexto (`2.3.2` Guía USB)** | **No existe en `1.2.docx`** | **NO CUBIERTO** | Ausencia total de CPE, Leyes 144, 300, 1333, 2061/830, 164, INIAF y contexto institucional USB. |
| **OG / OE1 (Monitoreo IoT + calibración)** | `2.4.4`, `2.6`, `2.9`, `2.10.1` | **PARCIAL** | Faltan fundamentos de `BH1750`, `DS18B20`, flotador y stack `Telegraf/InfluxDB/SQLite WAL`. |
| **OE2 (Control PID + actuadores)** | `2.7`, `2.10.2` | **PARCIAL** | Describe 2 lazos + `AirWet`, en vez de *split-range* SSR+PWM, *anti-windup*, Optuna y cascada. |
| **OE3 (Visión YOLO26 + SAHI)** | `2.8`, `2.10.3` | **CUBIERTO (con errata en Cap. I)** | Cubierto en `2.8`, pero contradicho por `YOLOv8` en Tabla 1 de Cap. I y sin cubrir `Alternaria` / `PlantDoc`. |
| **OE4 / OE5 (`/tesis/` Cap. I/III: XGBoost+SHAP, Mann-Whitney/Wilcoxon, ISO 25010)** | **No cubierto en `1.2.docx`** (`2.10` solo VDI 2206 y métricas simples) | **NO CUBIERTO** | Requerido si se evalúa coherencia con `/tesis/cap3_diseno_metodologico.md`. |
