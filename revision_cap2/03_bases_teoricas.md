# 03 · Revisión Técnico-Científica de Bases Teóricas y Tecnológicas (Sección `2.2` / Cap. II)

**Agente:** AGENTE 3 – REVISOR TÉCNICO-CIENTÍFICO (`rev_agente3_tecnico`)  
**Nivel de auditoría:** Estricto / Simulación de tribunal de Ingeniería de Sistemas  
**Documento auditado:** `thesis/borrador/TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx` (`P343`–`P722`, PDF págs. 29–97; `Table[1]`–`Table[7]`, rotuladas en texto como `Tabla 2`–`Tabla 8`)  
**Fuentes de contraste:** Código real del repositorio (`firmware/esp32_control/include/config_invernadero.h`, `firmware/esp32_control/src/main.cpp`, `server/app/worker.py`, `server/app/services/vision_service.py`, `server/app/services/mqtt_client.py`, `server/app/core/config.py`, `docker-compose.yml`, `scripts/ejecutar_fase2_identificacion_pid.py`, `scripts/ejecutar_fase5_riesgo_fusion.py`, `data/models/entrenados_colab/verificacion.json`, `tesis/cap3_diseno_metodologico.md`), hojas técnicas y literatura científica verificada en línea.

---

## 1. Veredicto Técnico-Científico Ejecutivo

El Capítulo II del borrador `1.2.docx` exhibe una redacción técnicamente ambiciosa y un cuerpo conceptual superior al promedio en varios fundamentos clásicos (Tetens, Criterios de Hutton, relación algebraica PID ideal/paralela, modelo CPS 3C de NIST y arquitectura general de `YOLO26`). Sin embargo, bajo escrutinio estricto de tribunal, presenta **fallas físico-matemáticas objetivas, inconsistencias de ingeniería eléctrica/control, un desfase profundo frente al prototipo realmente programado y omisiones críticas respecto al diseño metodológico (`Cap. III`) y al código ejecutable**.

| Severidad | `(a) ERROR objetivo` | `(b) INCUMPLIMIENTO` | `(c) SUGERENCIA` | Total |
| :--- | :---: | :---: | :---: | :---: |
| **CRÍTICA** | 5 | 6 | 0 | **11** |
| **ALTA** | 6 | 1 | 0 | **7** |
| **MEDIA** | 2 | 3 | 2 | **7** |
| **BAJA** | 1 | 0 | 0 | **1** |
| **Total** | **14** | **10** | **2** | **26** |

**Principales causas de observación en tribunal:**
1. **Desconexión física con la altitud de La Paz (~3.600 m s. n. m., $P_{\text{atm}} \approx 65\text{–}67{,}5\text{ kPa}$):** Se parametriza $\rho \approx 1{,}2\text{ kg/m}^3$ a nivel del mar y se omiten el efecto barométrico sobre la capacidad calorífica volumétrica ($\rho C_p$), el caudal másico de ventilación y la constante psicrométrica $\gamma$, además de cometer un error dimensional en las unidades de $W_{\text{in}}$ en la Ecuación 2.
2. **Arquitectura de control y hardware ficticia frente al código real:** El borrador fundamenta dos lazos desacoplados con *extractores PWM accionados por SSR* y micro-nebulización `AirWet`, más *Fuzzy-PID* y *MPC* no implementados, mientras que el prototipo real implementa **1 lazo *split-range*** (Calefactor `SSR` + Extractor `MOSFET IRLZ44N` PWM 25 kHz) + **control en cascada** (`worker.py`) + **Optuna (TPE)** + **Hampel/EMA**.
3. **Omisión total del núcleo predictivo y fitosanitario real:** Faltan por completo `XGBoost` para riesgo bioclimático, calibración isotónica/`Brier Score`, `SHAP`, `BlightManager`/Wallin, y **4 de las 6 clases reales** de `vision_service.py` (*Alternaria solani*, *Liriomyza huidobrensis*, *Myzus persicae*, *Phthorimaea operculella*), mientras se fundamenta *Bemisia tabaci* (ausente en `CLASES_PAPA`) con un error terminológico (*«holometábolo incompleto»*).
4. **Inconsistencias técnicas puntuales verificadas:** `DHT22` atribuido al bus `OneWire` e incompatible con muestreo determinista a 10 Hz; `PubSubClient` limitado a QoS 0 en publicación frente a la exigencia declarada de QoS 1/2; latencia ONNX CPU errónea para `YOLO11n` (`~68,2 ms` frente a `56,1 ± 0,8 ms` oficial); y mezcla no convertida de PID serie SIMC (`τ_2` de SOPDT) dentro de una tabla rotulada «para plantas FOPDT».

---

## 2. Fortalezas Reales Verificadas en el Borrador

1. **Formulación psicrométrica base (Ecuaciones 4–6, `2.4.3`, PDF págs. 43–44, `P410`–`P412`):** La ecuación de Tetens sobre agua líquida $V_{\text{SAT}}(T) = 0{,}61078 \cdot \exp\!\left[\frac{17{,}27\,T}{237{,}3 + T}\right]\,\text{kPa}$ y su acoplamiento hacia el $\text{DPV}$ son matemáticamente exactos para $T \ge 0\,^\circ\text{C}$ y coinciden fielmente con `calcular_vpd()` en `firmware/esp32_control/src/main.cpp` (líneas 96–102).
2. **Criterios de Hutton y dimorfismo infectivo de *P. infestans* (`2.5.2`, PDF págs. 48–49, `P433`–`P440`):** Las condiciones de Hutton (dos días consecutivos con $T_{\min} \ge 10{,}0\,^\circ\text{C}$ y $\ge 6\text{ h/día}$ con $\text{HR} \ge 90\,\%$, Ecuaciones 9a–9b) y la diferenciación biológica entre germinación indirecta por zoosporas (10–15 °C) y directa por tubo germinativo (16–24 °C) concuerdan con la literatura oficial del *James Hutton Institute* / AHDB y Andrade-Piedra et al. (2005).
3. **Álgebra PID continua y reglas clásicas FOPDT (`2.7.1`–`2.7.2`, PDF págs. 58–62, `P482`–`P484`, `Table[5]`/`Tabla 6` filas 1–4):** La equivalencia entre la forma paralela (Ec. 11) y la forma ideal estándar en Laplace (Ec. 12: $T_i = K_p/K_i$, $T_d = K_d/K_p$), las reglas de Ziegler-Nichols en lazo abierto y cerrado (filas 1–3) y las reglas SIMC PI de Skogestad (fila 4) están correctamente expresadas.
4. **Actualización arquitectónica a `YOLO26` y métricas de detección (`2.8.2`, `2.10.3`, PDF págs. 66–69, 76–78, `Table[6]`/`Tabla 7`):** La incorporación de `YOLO26` (lanzado en enero de 2026) con inferencia *NMS-free*, eliminación de DFL, `ProgLoss`, `STAL` y `MuSGD` (inspirado en *Kimi K2*), así como los parámetros, `mAP@50-95` y latencias CPU ONNX de `YOLO26n` (`40,9 %`, `38,9 ± 0,7 ms`), `YOLO26s` (`48,6 %`, `87,2 ± 0,9 ms`), `YOLO26m` (`53,1 %`, `220,0 ± 1,4 ms`) y `YOLOv8n` (`37,3 %`, `~80,4 ms`), coinciden con los *benchmarks* de Ultralytics; igualmente son correctas las ecuaciones 21–24 (`IoU`, `Precision`, `Recall`, `F1-Score`).
5. **Fundamentación de IoT/CPS y comparación de cabeceras M2M (`2.6.2`–`2.6.3`, PDF págs. 54–57, `Table[4]`/`Tabla 5`):** La distinción epistemológica entre IoT y CPS bajo el modelo «3C» (NIST, 2018), el argumento técnico de autonomía LAN (*Edge/Fog*) frente a fallas WAN en el Altiplano, y las especificaciones base de `MQTT` (`ISO/IEC 20922`, cabecera mínima de 2 bytes sobre TCP, QoS 0/1/2, LWT) frente a `CoAP` (`RFC 7252`, cabecera de 4 bytes sobre UDP, CON/NON) y `HTTP/1.1` son técnicamente acertados.

---

## 3. Hallazgos Técnico-Científicos Detallados

### 3.1 Bloque 1: Agronomía, Termodinámica del Invernadero y Fitopatología (`2.3`–`2.5`, `Table[2]`–`Table[3]`, Ec. 1–9b)

#### `TC-01` — Inconsistencia dimensional grave en las unidades declaradas de humedad absoluta $W_{\text{in}}$ en la Ecuación 2
- **Ubicación:** `2.4.2`, PDF pág. 42, `P402`–`P403` (Ecuación 2).
- **Tipo / Severidad:** `(a) ERROR objetivo` | **CRÍTICA**
- **Evidencia textual:**
  - `P402`: *«evolución dinámica de la humedad absoluta interior ($W_{\text{in}}$, expresada en **gramos de agua por kilogramo de aire seco o en $\text{kg/m}^3$**).»*
  - `P403`: $\frac{dW_{\text{in}}}{dt} = \frac{1}{H \cdot \rho} \cdot \left[ (E_t + E_c - E_{\text{cond}}) - (W_{\text{in}} - W_{\text{out}}) \cdot q_v \cdot \rho \right]$ *(Ecuación 2)*.
- **Análisis técnico:**
  1. Se equiparan dos magnitudes físicamente distintas: la **razón de mezcla / humedad específica** ($\text{g}_{\text{agua}}/\text{kg}_{\text{aire}}$ o $\text{kg}/\text{kg}$) y la **humedad absoluta volumétrica** ($\text{kg}_{\text{agua}}/\text{m}^3_{\text{aire}}$).
  2. Si $W_{\text{in}}$ estuviera en $\text{kg}/\text{m}^3$, el término advectivo $(W_{\text{in}} - W_{\text{out}}) \cdot q_v \cdot \rho$ tendría unidades $[\text{kg}^2 / (\text{m}^5\cdot\text{s})]$, incompatible dimensionalmente con $(E_t + E_c - E_{\text{cond}})$ en $[\text{kg}/(\text{m}^2\cdot\text{s})]$ (`P397`), y dividir por $(H\cdot\rho)$ produciría unidades erróneas.
  3. Si $W_{\text{in}}$ estuviera en $\text{g}/\text{kg}$ (factor $10^3$), habría un **error numérico de escala de $1.000\times$** frente a $E_t, E_c, E_{\text{cond}}$ expresados en $\text{kg}/(\text{m}^2\cdot\text{s})$. La Ecuación 2 solo es dimensionalmente consistente si $W_{\text{in}}$ y $W_{\text{out}}$ son la **humedad específica o razón de mezcla adimensional en $\text{kg}_{\text{agua}}/\text{kg}_{\text{aire}}$**.
- **Corrección requerida:** Definir $W_{\text{in}}, W_{\text{out}}$ estrictamente en $\text{kg}_{\text{vapor}}/\text{kg}_{\text{aire}}$ (o multiplicar explícitamente por $10^3$ si se reporta en $\text{g}/\text{kg}$) y añadir la ecuación psicrométrica dependiente de la presión barométrica $P_{\text{atm}}$ que conecta $W_{\text{in}}$ con $V_{\text{AIRE}}$ de la Ecuación 3: $V_{\text{AIRE}} = \frac{W_{\text{in}} \cdot P_{\text{atm}}}{0{,}622 + W_{\text{in}}}$.

#### `TC-02` — Omisión cuantitativa del efecto barométrico de la altitud de La Paz (~3.600 m s. n. m.) sobre $\rho$, capacidad calorífica volumétrica, flujo másico y constante psicrométrica $\gamma$
- **Ubicación:** `2.4.1`–`2.4.2`, PDF págs. 41–42, `P389`–`P400`, `P403`.
- **Tipo / Severidad:** `(b) INCUMPLIMIENTO` | **CRÍTICA**
- **Evidencia textual:**
  - `P393` (`2.4.1`): *«$\rho$: Densidad o masa específica del aire interior (aproximadamente **1,2 kg/m³ a nivel estándar**, sujeta a variación barométrica con la altitud y la temperatura).»*
  - `P400` (`2.4.1`): cita a Pérez Rojas & Cortés (2018) sobre incorporar la dependencia de $\rho$ respecto a temperatura y presión parcial de vapor, pero **no formula ninguna ecuación** para $\rho(P_{\text{atm}}, T, e_a)$ ni incorpora la altitud de La Paz.
- **Análisis técnico (verificado con física atmosférica estándar):**
  - En la Universidad Salesiana de Bolivia (Achachicala, La Paz, `3.600–3.650 m s. n. m.`, según `tesis/cap3_diseno_metodologico.md` §3.1.2), la presión barométrica media es **$P_{\text{atm}} \approx 65{,}0\text{–}67{,}5\text{ kPa}$** ($\approx 64\text{–}67\,\%$ de $101{,}325\text{ kPa}$ al nivel del mar).
  - Por ley de gases ideales ($\rho = P/(R_d T)$ a $18\,^\circ\text{C}$), la densidad del aire cae de $1{,}212\text{ kg/m}^3$ (nivel del mar) a **$\rho \approx 0{,}778\text{–}0{,}808\text{ kg/m}^3$** (una reducción del **33–36 %**, o $\sim 0{,}80\text{–}0{,}85\text{ kg/m}^3$ considerando humedad/temperaturas frías nocturnas).
  - En la **Ecuación 1**, esto reduce en $\sim 33\text{–}36\,\%$ la capacitancia térmica volumétrica $C_p \rho H$ (acelerando los transitorios térmicos $\tau$ ante radiación solar y heladas radiativas) y reduce en igual proporción la masa de aire evacuada por unidad de caudal volumétrico $q_v$ del extractor axial ($q_v C_p \rho$).
  - En la **Ecuación 2** y evaporación $E$, la **constante psicrométrica** $\gamma = \frac{C_p P_{\text{atm}}}{\varepsilon L}$ cae proporcionalmente a $P_{\text{atm}}$ de $0{,}0671\text{ kPa/}^\circ\text{C}$ (nivel del mar) a **$0{,}0430\text{–}0{,}0447\text{ kPa/}^\circ\text{C}$** en La Paz, alterando la razón entre flujo de calor sensible y latente (relación de Bowen) y la tasa evaporativa. Además, el calor latente $L \approx 2{,}501\times 10^6\text{ J/kg}$ citado en `P397` corresponde a $0\,^\circ\text{C}$ y los coeficientes $L_1, L_2$ de la linealización `L = L_1 - L_2 · T_in` quedan sin definir ni unidades.
- **Corrección requerida:** Parametrizar explícitamente $P_{\text{atm}} \approx 67{,}5\text{ kPa}$, $\rho(P_{\text{atm}}, T_{\text{in}}, V_{\text{AIRE}})$, $\gamma(P_{\text{atm}})$ y $L(T_{\text{in}}) = 2{,}501\times 10^6 - 2370\,T_{\text{in}}\,\text{J/kg}$, además de corregir la notación de albedo (`p_g` en `P395` por $\rho_g$).

#### `TC-03` — Omisión total de 4 de las 6 clases reales del proyecto en Fitopatología y contradicción con *Bemisia tabaci*
- **Ubicación:** `2.5` (`2.5.1`–`2.5.3`), PDF págs. 46–52, `P425`–`P452`, y `Table[3]` (`Tabla 4`), además de `2.12.2` (`P597`).
- **Tipo / Severidad:** `(b) INCUMPLIMIENTO` | **CRÍTICA**
- **Evidencia textual vs. Código real:**
  - `P425` (`2.5`): *«los dos agentes dañinos prioritarios delimitados en la presente investigación —el tizón tardío (Phytophthora infestans) y la mosca blanca (Bemisia tabaci)—»*; `Table[3]` (`Tabla 4`) solo caracteriza estas dos especies.
  - En `server/app/services/vision_service.py` (líneas 20–24):
    `CLASES_PAPA = {0: 'tizon_tardio', 1: 'tizon_temprano', 2: 'hoja_sana', 3: 'mosca_minadora', 4: 'pulgon', 5: 'polilla_papa'}`.
  - En `data/models/entrenados_colab/verificacion.json` y `CATALOGO_MODELOS_COLAB` (`vision_service.py` líneas 398–423): los modelos entrenados en Colab sobre *PlantVillage* y *PlantDoc* detectan/clasifican **`tizon_tardio` (*Phytophthora infestans*)** y **`tizon_temprano` (*Alternaria solani*)** (+ `hoja_sana`), y **no incluyen `mosca_blanca`**. Asimismo, `tesis/cap3_diseno_metodologico.md` (líneas 94, 213, 261, 291) define explícitamente *A. solani*, *Liriomyza huidobrensis*, *Myzus persicae* y *Phthorimaea operculella*.
- **Análisis técnico:** El Marco Teórico carece por completo de fundamentación biológica, sintomatológica, microclimática y de umbrales MIP para:
  1. **Tizón temprano (*Alternaria solani*):** Presente en los modelos reales entrenados y en `CLASES_PAPA` (`tizon_temprano`), cuyas lesiones necróticas con anillos concéntricos en diana requieren diferenciación diagnóstica respecto a *P. infestans*.
  2. **Mosca minadora (*Liriomyza huidobrensis*), pulgón verde (*Myzus persicae*) y polilla de la papa (*Phthorimaea operculella*):** Plagas clave del cultivo de papa andino definidas en `INSECTOS` de `vision_service.py` y en las trampas amarillas de `Cap. III`.
- **Corrección requerida:** Ampliar la sección `2.5` y la `Tabla 4` (`Table[3]`) para fundamentar biología, sintomatología visual y criterios de muestreo en follaje/trampas de las 5 especies patológicas/entomológicas reales de `CLASES_PAPA` (aclarando si *B. tabaci* se mantiene como ampliación o se sustituye por *L. huidobrensis*/*M. persicae*/*P. operculella* en coherencia con el código).

#### `TC-04` — Inconsistencia psicrométrica interna en la `Table[2]` (`Tabla 3`) y contradicción de rangos de $\text{DPV}$
- **Ubicación:** `2.3.2`–`2.3.3` y `2.4.3`, PDF págs. 36, 38–40, 44, `P370`, `Table[2]` (`Tabla 3`), `P414`.
- **Tipo / Severidad:** `(a) ERROR objetivo` | **ALTA**
- **Evidencia textual:**
  - `Table[2]` (`Tabla 3`, filas 1–5): asigna un rango único de `HR (%)` para día y noche junto con $T_{\text{nocturna}}$ de $12\text{–}16\,^\circ\text{C}$ y un `DPV óptimo (kPa)` declarado. Por ejemplo, Fase I: $T_{\text{diurna}} = 18\text{–}22\,^\circ\text{C}$, $T_{\text{nocturna}} = 12\text{–}16\,^\circ\text{C}$, $\text{HR} = 75\text{–}85\,\%$, $\text{DPV} = 0{,}4\text{–}0{,}7\text{ kPa}$; Fase III: $T_d = 18\text{–}20\,^\circ\text{C}$, $T_n = 12\text{–}15\,^\circ\text{C}$, $\text{HR} = 70\text{–}80\,\%$, $\text{DPV} = 0{,}5\text{–}0{,}9\text{ kPa}$; Fase V: $\text{HR} = 60\text{–}70\,\%$, $\text{DPV} = 0{,}8\text{–}1{,}2\text{ kPa}$.
  - `P370`: duración de Fase I = *«15 a 30 días tras la siembra»*, mientras `Table[2]` fila 1 dice *«0 – 25 DDS»*.
  - `P414`: régimen óptimo $\text{DPV} \in [0{,}5;\, 1{,}1]\text{ kPa}$, mientras `tesis/cap3_diseno_metodologico.md` (`OE5`) evalúa $[0{,}8;\, 1{,}2]\text{ kPa}$.
- **Análisis técnico (verificado mediante Ecuación 6 de Tetens):**
  - En **Fase I** nocturna ($12\text{–}16\,^\circ\text{C}$, $\text{HR} = 75\text{–}85\,\%$), el $\text{DPV}$ calculado es **$0{,}210\text{–}0{,}455\text{ kPa}$**, cayendo por debajo del umbral de saturación/riesgo fúngico declarado por el propio texto en `P416` ($\text{DPV} < 0{,}4\text{ kPa}$).
  - En **Fase III** diurna ($18\text{–}20\,^\circ\text{C}$, $\text{HR} = 70\text{–}80\,\%$), el $\text{DPV}$ real varía entre **$0{,}413$ y $0{,}701\text{ kPa}$** (nunca alcanza el límite superior declarado de `0.9 kPa`), y de noche ($12\text{–}15\,^\circ\text{C}$) cae a **$0{,}281\text{–}0{,}512\text{ kPa}$**.
  - En **Fase V** diurna ($18\text{–}24\,^\circ\text{C}$, $\text{HR} = 60\text{–}70\,\%$), a $18\,^\circ\text{C}$ y $70\,\%$ $\text{HR}$ el $\text{DPV} = 0{,}619\text{ kPa}$ (por debajo del mínimo `0.8 kPa` de la tabla).
- **Corrección requerida:** Desacoplar los rangos objetivo de $\text{HR}$ diurna y nocturna en la `Tabla 3` (para evitar $\text{DPV} < 0{,}4\text{ kPa}$ de noche), unificar la duración de Fase I y armonizar la ventana objetivo de $\text{DPV}$ con el Capítulo III.

#### `TC-05` — Error conceptual entomológico en metamorfosis de *Bemisia tabaci* e imprecisión sobre Criterios de Hutton en `Table[3]`
- **Ubicación:** `2.5.3`, PDF pág. 50, `P444`; y `Table[3]` (`Tabla 4`), fila 2.
- **Tipo / Severidad:** `(a) ERROR objetivo` | **MEDIA**
- **Evidencia textual:**
  - `P444`: *«El ciclo biológico **holometábolo incompleto (hemimetábolo modificado)** de B. tabaci atraviesa seis estadios de desarrollo»*.
  - `Table[3]` (`Tabla 4`), fila 2: *«HR >= 85 %–90 % (DPV < 0,4 kPa); T entre 10 °C y 22 °C; agua libre foliar >= 6 h (Criterio de Hutton)»*.
- **Análisis técnico (verificado en entomología agrícola y AHDB):**
  1. *«Holometábolo incompleto»* es una contradicción biológica: *holometábolo* designa metamorfosis completa (huevo-larva-pupa-adulto, p. ej. Lepidoptera como *P. operculella*), mientras que los hemípteros Aleyrodidae (*B. tabaci*) poseen metamorfosis **incompleta (hemimetábola / neometábola)** donde la «pupa» es en realidad un cuarto estadio ninfal sésil (*red-eyed nymph*), sin fase pupal verdadera.
  2. El **Criterio de Hutton** oficial (James Hutton Institute / AHDB, 2017–2020) exige estrictamente $\text{HR} \ge 90\,\%$ (no `85 %–90 %`) durante $\ge 6\text{ h}$/día en 2 días consecutivos con $T_{\min} \ge 10\,^\circ\text{C}$, usando $\text{HR} \ge 90\,\%$ como variable meteorológica proxy de agua libre foliar sin requerir sensores de humectación directa ni el umbral adicional de $\text{DPV} < 0{,}4\text{ kPa}$ (que corresponde más bien a otros modelos como Wallin / `BlightManager`).
- **Corrección requerida:** Reemplazar por *«desarrollo hemimetábolo (neometábolo)»* y distinguir explícitamente en `Tabla 4` el umbral estricto de Hutton ($\text{HR} \ge 90\,\%$, $\ge 6\text{ h}$ por 2 días consecutivos) frente a la estimación complementaria de horas de hoja húmeda ($\text{LWH}$) y modelo de Wallin (`BlightManager`).

#### `TC-06` — Precisión sobre ecuaciones de Tetens bajo helada nocturna y calibración dieléctrica edáfica (`Ec. 4–8`)
- **Ubicación:** `2.4.3`–`2.4.4`, PDF págs. 43–46, `P410`–`P412`, `P420`–`P423`; `2.13` ítem 8, PDF pág. 86, `P611`.
- **Tipo / Severidad:** `(c) SUGERENCIA` | **MEDIA**
- **Evidencia textual:**
  - `P410` (`Ec. 4`): Tetens con constantes sobre agua líquida ($17{,}27$ y $237{,}3$), mientras en `main.cpp` línea 107 `calcular_punto_rocio()` usa `b = 237.7`.
  - `P422` (`Ec. 8`): $\theta_v (\%\,\text{VWC}) = \omega_g \cdot (\rho_b / \rho_w)$ con $\omega_g$ ya en porcentaje (numéricamente correcto en $\text{g/cm}^3$), pero `P611` (`2.13`) define $\text{VWC}$ como *«producto de la humedad gravimétrica por la densidad aparente»*, omitiendo $\rho_w$.
- **Análisis técnico:** En La Paz ocurren heladas nocturnas $< 0\,^\circ\text{C}$ (`P377` cita $0\text{ a }-2\,^\circ\text{C}$); bajo $0\,^\circ\text{C}$ la presión de vapor de saturación sobre hielo emplea los coeficientes de Tetens sobre hielo ($21{,}875$ y $265{,}5$), y en `P420` debe fundamentarse que la lectura ADC de 12 bits del `ESP32` exhibe no linealidad en extremos y que la respuesta del sensor capacitivo requiere compensación por densidad aparente, textura, salinidad y temperatura del sustrato (`DS18B20`), justificando por qué la curva lineal preliminar `map(adc, 3100, 1450, 0, 100)` en `main.cpp` (línea 139) debe sustituirse por regresión gravimétrica polinómica en campo.

---

### 3.2 Bloque 2: Teoría de Control Automático y Regulación PID (`2.7`, `2.10.2`, `Table[5]`/`Tabla 6`, Ec. 10–14, 19–20)

#### `TC-07` — Inconsistencia de signo / sentido de acción entre Ecuación 10, Ecuación 11 y `P486` para extracción
- **Ubicación:** `2.7.1`, PDF págs. 58–59, `P480`, `P482`, `P486`.
- **Tipo / Severidad:** `(a) ERROR objetivo` | **CRÍTICA**
- **Evidencia textual:**
  - `P480` (Ec. 10): $e(t) = SP(t) - PV(t)$.
  - `P482` (Ec. 11): $u(t) = K_p \cdot e(t) + K_i \int_0^t e(\tau)\,d\tau + K_d \frac{de(t)}{dt}$.
  - `P486`: *«Cuando la temperatura interior supera el setpoint de 22 °C, el término proporcional **incrementa inmediatamente** el ciclo de trabajo PWM de los extractores axiales.»*
- **Análisis técnico:** Si $PV > SP$ (p. ej. $25\,^\circ\text{C} > 22\,^\circ\text{C}$), la Ecuación 10 arroja $e(t) = -3\,^\circ\text{C} < 0$. Con $K_p > 0$, la Ecuación 11 produce $u(t) < 0$, lo cual **disminuiría** (o saturaría en $0\,\%$) la acción de un extractor directo en lugar de incrementarla, a menos que: (a) el controlador tenga ganancia negativa / error invertido $e(t) = PV(t) - SP(t)$ (lazo de enfriamiento puro con $k_p < 0$), o (b) opere en arquitectura **bipolar *split-range*** ($u \in [-100\,\%, +100\,\%]$) donde $u > 0$ acciona calefacción y $|u|$ con $u < 0$ acciona extracción (como efectivamente ocurre en `main.cpp` líneas 198–209). En `1.2.docx`, como el Lazo 1 solo define extractores sin calefactor y no define *split-range*, el signo de la ley de control resulta físicamente contradictorio con `P486`.
- **Corrección requerida:** Formular explícitamente la ley *split-range* bipolar ($u \in [-100\,\%, +100\,\%]$, con $u^+ \to \text{SSR calefactor}$ y $|u^-| \to \text{PWM extractor}$) o definir el signo inverso de acción para plantas con ganancia negativa ($k_p < 0$).

#### `TC-08` — Doble error en `Table[5]` (`Tabla 6`, fila 5): parámetro SOPDT $\tau_2$ en tabla rotulada «para plantas FOPDT» y mezcla de forma serie vs. ideal
- **Ubicación:** `2.7.2`, PDF págs. 60–62, `P493`, `P497`–`P500` (`Table[5]` / `Tabla 6`).
- **Tipo / Severidad:** `(a) ERROR objetivo` | **CRÍTICA**
- **Evidencia textual:**
  - `P493` (Ec. 14): define exclusivamente la planta de **primer orden** FOPDT $G_p(s) = \frac{k_p \exp(-t_m s)}{\tau s + 1}$.
  - `P498`: título de `Tabla 6` = *«Ecuaciones de sintonización de controladores P, PI y PID según los métodos de Ziegler-Nichols y Skogestad (SIMC) **para plantas FOPDT**»*.
  - `Table[5]` fila 5 (`Skogestad SIMC Analítico (PID serie)`): $K_p = \tau / [k_p \cdot (\tau_c + t_m)]$, $T_i = \min[\tau,\, 4(\tau_c + t_m)]$, **$T_d = \tau_2\text{ (segunda constante)}$**.
- **Análisis técnico (verificado con Skogestad, 2003, *Journal of Process Control*, 13(4), 291–309):**
  1. **Símbolo indefinido e incompatible con FOPDT:** En SIMC (Skogestad, 2003), la regla $T_d = \tau_2$ proviene estrictamente de cancelar el segundo polo de una planta de **segundo orden con retardo (SOPDT)** $G(s) = \frac{k_p e^{-t_m s}}{(\tau_1 s + 1)(\tau_2 s + 1)}$ obtenida mediante la *Half Rule*. Para una planta FOPDT pura (Ec. 14), $\tau_2 = 0$, por lo que la regla SIMC estándar produce un controlador **PI** (o requiere aproximación IMC-PID de primer orden sobre el retardo, como $T_i = \tau + 0{,}5\theta$, $T_d = \frac{\tau\theta}{2\tau+\theta}$, utilizada de hecho en `scripts/ejecutar_fase2_identificacion_pid.py` líneas 129–134). El texto nunca define SOPDT ni $\tau_2$.
  2. **Incompatibilidad serie vs. ideal:** La fila 5 especifica `(PID serie)` ($C(s) = K_c' (1 + \frac{1}{\tau_I' s})(\tau_D' s + 1)$), pero coloca sus constantes en las mismas columnas $(K_p, T_i, T_d)$ que Ziegler-Nichols (forma **ideal/paralela** de Ec. 11 y 12) sin dar las fórmulas de transformación $K_p = K_c'(1 + \tau_D'/\tau_I')$, $T_i = \tau_I' + \tau_D'$, $T_d = \frac{\tau_I'\tau_D'}{\tau_I'+\tau_D'}$. Aplicar directamente $(K_c', \tau_I', \tau_D')$ en la Ec. 11/13 introduce un error de ganancia proporcional e integral siempre que $\tau_D' > 0$.
- **Corrección requerida:** Corregir la `Tabla 6`: (a) presentar las reglas IMC-PID aplicables a FOPDT o definir previamente el modelo SOPDT y la *Half Rule* para $\tau_2$, (b) incluir explícitamente la conversión de PID serie a PID paralelo/ideal, y (c) incorporar las ecuaciones de **Cohen-Coon** usadas en `Cap. III` y `scripts/ejecutar_fase2_identificacion_pid.py`.

#### `TC-09` — Desajuste entre el texto y la Ecuación 13 en discretización (Tustin, forma incremental, filtro derivativo y derivada sobre PV)
- **Ubicación:** `2.7.1`, PDF págs. 59–60, `P488`–`P490` (Ecuación 13).
- **Tipo / Severidad:** `(a) ERROR objetivo` | **ALTA**
- **Evidencia textual:**
  - `P488`: afirma que la acción derivativa *«en la práctica se implementa con un filtro paso bajo de primer orden sobre la variable medida»*.
  - `P489`: *«la Ecuación 11 debe discretizarse para un periodo de muestreo constante $\Delta t$ (segundos) mediante aproximaciones rectangulares **o trapezoidales (Tustin)**, adoptando la forma de algoritmo PID **posicional o incremental** en diferencias finitas:»*
  - `P490` (Ec. 13): $u[k] = K_p \cdot e[k] + K_i \cdot \Delta t \cdot \sum_{j=0}^{k} e[j] + \frac{K_d}{\Delta t}(e[k] - e[k-1])$.
- **Análisis técnico:**
  1. La Ec. 13 **no** contiene integración trapezoidal de Tustin ($\frac{K_i \Delta t}{2}\sum (e[j]+e[j-1])$), **no** muestra la forma incremental ($\Delta u[k]$), **no** incluye filtro paso bajo en D (prometido en `P488`) y **no** formula la derivada sobre la medida ($-K_d \frac{PV[k]-PV[k-1]}{\Delta t}$) para evitar el *derivative kick* (tampoco incluye banda muerta ni *anti-windup* condicional que `main.cpp` sí implementa en líneas 159–190).
  2. Además, `P489` deja ambiguo si el PID se ejecuta *«dentro del microcontrolador ESP32 o del servidor de control local»*, contradiciendo el principio de tiempo real estricto de `2.9.1` (`P537`) y el código real (`main.cpp` ejecuta el PID localmente a `10 Hz` / `dt = 0.1 s`).
- **Corrección requerida:** Alinear la Ecuación 13 con el controlador discreto posicional real (derivada sobre $PV[k]$, *anti-windup* por sujeción condicional o *clamping* matemático y banda muerta) y aclarar que el lazo interno corre exclusivamente en el `ESP32`.

#### `TC-10` — Brecha estructural total de control entre `1.2.docx` y el sistema real (`split-range`, cascada, Optuna TPE, Hampel+EMA) + teoría no utilizada (`Fuzzy-PID`, `MPC`)
- **Ubicación:** `2.7.2`–`2.7.3`, `2.11.1`, `Table[7]` (`Tabla 8`), PDF págs. 60–63, 79, 81–82, `P496`, `P501`–`P503`, `P578`–`P579` (y Cap. I `P273`–`P274`).
- **Tipo / Severidad:** `(b) INCUMPLIMIENTO` | **CRÍTICA**
- **Evidencia textual vs. Código real:**
  - `1.2.docx` (`P273–274`, `P418–419`, `P496`, `P579`): describe **2 lazos PID desacoplados** (`Lazo 1`: temperatura solo con extractores PWM mediante SSR; `Lazo 2`: HR mediante micro-nebulización `AirWet` con banda muerta). Por el contrario, `2.7.3` (`P501–503`) desarrolla extensamente **Fuzzy-PID** y **MPC** que no se implementan.
  - En código real (`config_invernadero.h`, `main.cpp`, `worker.py`, `scripts/ejecutar_fase2_identificacion_pid.py`, `tesis/cap3_diseno_metodologico.md`):
    1. Existe **un único lazo PID discreto de temperatura a `10 Hz` en rango partido (*split-range*)** ($u \in [-100\,\%, +100\,\%]$) que comanda **calefactor 220 V AC por ventana temporal SSR (`2000 ms`, `GPIO 23`)** y **extractor 12 V DC por PWM a `25 kHz` (`GPIO 19`, MOSFET `IRLZ44N`)**; los pines `GPIO 18` (humidificador) y `GPIO 26` (bomba) solo se inicializan apagados en `setup()` sin lazo PID de humedad implementado en `main.cpp`.
    2. Existe una arquitectura de **control jerárquico en cascada**: `worker.py` (lazo supervisor externo cada `15 s`) ajusta dinámicamente `sp_temperatura` y `sp_humedad` vía MQTT según el índice multimodal de riesgo fitosanitario.
    3. El preprocesamiento sensorial usa **filtro Hampel (ventana 3, umbral $3{,}5\,^\circ\text{C}$) + filtro EMA** ($\alpha = 0{,}15$ aire, $0{,}10$ suelo).
    4. La sintonización paramétrica óptima en `Cap. III` usa **optimización bayesiana con `Optuna` (estimador `TPE`, *Tree-structured Parzen Estimator*)** sobre la función de costo multiobjetivo $J = \text{IAE} + 50\max(0, M_p - 5)^2 + 0{,}01\,TV_u$ y método de dos puntos de Smith + regresión no lineal `curve_fit`, además de **Cohen-Coon** — **ninguno de estos cinco elementos (`split-range`, cascada, Optuna TPE, Hampel/EMA, Cohen-Coon) tiene sustento en el Capítulo II de `1.2.docx`**.
- **Corrección requerida:** Documentar formalmente en `2.7` los fundamentos de: (a) control *split-range* y control en cascada; (b) preprocesamiento Hampel + EMA; (c) identificación FOPDT (Smith + mínimos cuadrados no lineales) y reglas Cohen-Coon; y (d) optimización bayesiana con `Optuna (TPE)` y variación total de control ($TV_u$). Reducir `Fuzzy-PID` y `MPC` a una breve nota de contraste en `2.11.1`.

#### `TC-11` — Definición defectuosa de $e_{ss}(\%)$ (Ecuación 19) y ausencia de ecuación formal para $M_p$ y $TV_u$
- **Ubicación:** `2.10.2`, PDF págs. 75–76, `P555`–`P560`.
- **Tipo / Severidad:** `(a) ERROR objetivo` | **MEDIA**
- **Evidencia textual:**
  - `P556` (Ec. 19): $e_{ss}(\%) = \left|\frac{SP - PV_{\text{estacionario}}}{SP}\right| \cdot 100$.
  - `P557`: define verbalmente *Sobreimpulso Máximo ($M_p$)* y *Oscilación Térmica ($\Delta T$)* sin ecuación.
- **Análisis técnico:** Dividir por $SP$ en grados Celsius ($^\circ\text{C}$, escala de intervalo no absoluta) carece de invarianza de escala y diverge si $SP \to 0\,^\circ\text{C}$ (riesgo de helada); en control de procesos térmicos se expresa $e_{ss}$ en unidades absolutas ($|SP - PV_{ss}|$ en $^\circ\text{C}$, tal como hace `ejecutar_fase2_identificacion_pid.py` línea 219) o normalizado respecto al salto del escalón $|SP - PV_0|$. Asimismo, debe formalizarse $M_p(\%) = \max\!\left(0,\, \frac{y_{\max} - SP}{SP - y_0}\cdot 100\right)$, $t_s$ (criterio $\pm 2\,\%$) y $TV_u = \sum |u[k] - u[k-1]|$, métrica clave en `OE2` / `Cap. III` totalmente omitida en `2.10.2`.

---

### 3.3 Bloque 3: Inteligencia Artificial, Visión por Computadora y Analítica Predictiva (`2.8`, `2.10.3`, `Table[6]`/`Tabla 7`, Ec. 15, 21–25)

#### `TC-12` — Omisión crítica del subsistema predictivo real: `XGBoost` bioclimático, calibración isotónica (`Brier Score`), `SHAP` y fusión multimodal (`OE4`)
- **Ubicación:** `2.8` y `2.10.3`, PDF págs. 63–70, 76–78, `P507`, `P562`–`P574`.
- **Tipo / Severidad:** `(b) INCUMPLIMIENTO` | **CRÍTICA**
- **Evidencia textual vs. Código real:**
  - En `1.2.docx`, el término `XGBoost` aparece **una sola vez** en el cuerpo (`P507`, `2.8.1`), descartado como clasificador clásico de visión basado en descriptores manuales de color/textura; `SHAP`, `Brier Score`, `calibración isotónica`, `Platt scaling`, `ROC-AUC`, `PR-AUC`, `LWH` (horas de hoja húmeda) y `BlightManager` (Wallin, 1962) tienen **0 ocurrencias**.
  - En `server/app/worker.py` (líneas 39–273), `scripts/ejecutar_fase5_riesgo_fusion.py` y `tesis/cap3_diseno_metodologico.md` (§3.3.5, §3.5 `OE4`): el núcleo de inteligencia artificial epidemiológica se sustenta en un modelo **`XGBoost` binario con calibración isotónica** sobre 24 características bioclimáticas causales (`LWH`, depresión de rocío, ventanas de 6/24/48 h), evaluado por **`Brier Score`**, `ROC-AUC` y `PR-AUC`, interpretado con **valores de Shapley (`SHAP TreeExplainer`)**, contrastado frente a `BlightManager` (Wallin, 1962), `SVM-RBF`, `Random Forest` y `Bioclimatic LSTM`, y acoplado en la **fusión multimodal** $S_{\text{riesgo}} = \operatorname{clip}(0{,}45\,P_{\text{clima}} + 0{,}35\,S_{\text{visión}} + 0{,}20\,T_{48\text{h}}, 0, 1)$.
- **Corrección requerida:** Incorporar una subsección completa en `2.8` (o `2.5`/`2.8`) que fundamente matemáticamente: (a) árboles potenciados por gradiente (`XGBoost`, Chen & Guestrin, 2016) para series tabulares agroclimáticas; (b) calibración probabilística (regresión isotónica y *Platt scaling*) y *Brier Score* / `ROC-AUC` / `PR-AUC`; (c) explicabilidad mediante valores de Shapley (`SHAP`, Lundberg & Lee, 2017); y (d) fusión multimodal y modelos epidemiológicos de horas de hoja húmeda (`LWH`, Wallin, 1962).

#### `TC-13` — Cifra errónea en `Table[6]` (`Tabla 7`) para latencia CPU ONNX de `YOLO11n` y discrepancia menor de FLOPs en `YOLO26`
- **Ubicación:** `2.8.2`, PDF pág. 68–69, `Table[6]` (`Tabla 7`), filas 3–6, y `P521`, `P523`.
- **Tipo / Severidad:** `(a) ERROR objetivo` | **ALTA**
- **Evidencia textual vs. Documentación oficial verificada (Ultralytics):**
  - `Table[6]` (`Tabla 7`, fila 3): asigna a **`YOLO11n`** una latencia CPU ONNX de **`~68,2 ms`**.
  - `Table[6]` (filas 4–6): asigna a `YOLO26n / 26s / 26m` FLOPs de `5,4 / 20,7 / 68,2 B`.
  - `P521`: expande el acrónimo `STAL` como *«Scale-Tolerant Anchor-free Label Assignment»*.
- **Verificación objetiva (`search_web` sobre documentación oficial Ultralytics):**
  1. **Error en `YOLO11n` CPU ONNX:** La documentación oficial de Ultralytics para `YOLO11` (`docs.ultralytics.com/models/yolo11/`) reporta para `YOLO11n` (640 px) una latencia CPU ONNX de **`56,1 ± 0,8 ms`** (no `~68,2 ms`). Con `56,1 ms` frente a `38,9 ms` de `YOLO26n`, la ganancia de velocidad es $56{,}1 / 38{,}9 = 1{,}44\times$ (coherente con el eslogan oficial *«up to 43 % faster CPU inference»*, equivalente a $\approx 30{,}7\,\%$ menos latencia), mientras que `68,2 ms` exageraría la aceleración a $+75\,\%$ y coincide sospechosamente con los `68,2 B` FLOPs de `YOLO26m`.
  2. **Actualización de FLOPs en `YOLO26` y `YOLOv5`:** Los valores `5,4 / 20,7 / 68,2 B` correspondieron al anuncio inicial de enero de 2026 (`yolo26.com`), mientras que las tablas vigentes en `docs.ultralytics.com/models/yolo26/` listan **`5,5 / 20,9 / 68,4 B`**. En `YOLOv5n / YOLOv5s`, los parámetros (`1,9–7,2 M`), FLOPs (`4,5–16,5 B`) y `mAP@50-95` (`28,0–37,4 %`) coinciden con la serie `v5` clásica, pero la latencia `~75 – 180 ms` en CPU ONNX no corresponde a una tabla homogénea oficial única (Ultralytics reporta `73,6 ms` / `120,7 ms` para los modelos actualizados `yolov5nu`/`yolov5su`).
  3. **Acrónimo `STAL` (`P521`):** En Ultralytics oficial, `STAL` significa ***Small-Target-Aware Label Assignment***, no *«Scale-Tolerant Anchor-free Label Assignment»*.
- **Corrección requerida:** Corregir la latencia CPU ONNX de `YOLO11n` a **`56,1 ms`** (aclarando la base hardware/benchmark de Ultralytics), actualizar o precisar la versión de FLOPs de `YOLO26` (`5,5 / 20,9 / 68,4 B` o citar fecha/revisión de la tabla) y corregir el significado oficial de `STAL`.

#### `TC-14` — Atribución falsa de `YOLO26` al estudio `ASAHI-AR`, tamaño de parche SAHI incoherente con el código y salto lógico en umbrales (`P531`–`P532`)
- **Ubicación:** `2.8.3`, PDF pág. 70, `P531`–`P532`.
- **Tipo / Severidad:** `(a) ERROR objetivo` | **ALTA**
- **Evidencia textual vs. Literatura y Código:**
  - `P531`: *«cuya integración con **YOLO26** y variantes adaptativas (ASAHI-AR) ha sido validada en 2026 para el conteo de insectos agrícolas diminutos por **Pereira de Freitas Neto et al. (2026)**»*; y describe parches de *«p. ej., **640 × 640 píxeles**»*.
  - `P532`: reporta que `ASAHI-AR` elevó `mAP@50` a `0,551 ± 0,023`, `Recall` a `0,697 ± 0,016` y `F1-score` a `0,627 ± 0,020` (frente a `Full-Image YOLOv8n`: `0,476 ± 0,060` y `mAP@50-95 = 0,128 ± 0,009`), concluyendo que *«estos hallazgos fundamentan por qué [...] constituye la estrategia algorítmica idónea para cumplir el umbral de evaluación exigido en la Tabla 1 (mAP@0.5 >= 0,80, F1-score >= 85 %)»*.
- **Análisis técnico:**
  1. **Atribución errónea de arquitectura:** El *preprint* de Pereira de Freitas Neto et al. (2026) sobre `INSECT-SOYBEAN-DET-1C` evaluó `SAHI`/`ASAHI-AR` con **`YOLOv8n` y `Faster R-CNN`**, **no con `YOLO26`**.
  2. **Salto lógico cuantitativo:** Los propios números citados (`mAP@50 = 0,551` y `F1 = 0,627`) están **muy por debajo** de los umbrales fijados en la `Tabla 1` de la tesis (`mAP@0.5 >= 0,80` y `F1 >= 85 %`), por lo que no demuestran su cumplimiento.
  3. **Discrepancia de tamaño de ventana con `vision_service.py`:** `P531` ejemplifica cortes de `640 × 640 px`, mientras que `vision_service.py` (líneas 307–308) y `Cap. III` fijan `slice_height=320, slice_width=320, overlap=0.2`.
- **Corrección requerida:** Corregir que Pereira de Freitas Neto et al. (2026) validaron `ASAHI-AR` sobre `YOLOv8n`/`Faster R-CNN` (mostrando una mejora relativa significativa, aunque aún exigiendo calibración de dominio y capturas locales para alcanzar `0,80`/`0,85`), y alinear el tamaño de ventana SAHI a `320 × 320 px` (`solapamiento 20 %`).

#### `TC-15` — Contradicción entre el rechazo teórico a la clasificación global (`PlantVillage`) y los artefactos reales entrenados (`verificacion.json`, `vision_service.py`)
- **Ubicación:** `2.8.1`–`2.8.2`, `2.11.3`, PDF págs. 65, 80, `P513`, `P515`, `P584`.
- **Tipo / Severidad:** `(b) INCUMPLIMIENTO` | **ALTA**
- **Evidencia textual vs. Código real:**
  - `P515` y `P584`: descartan la clasificación global de hoja (*PlantVillage*) por caer *«por debajo del 40 %»* en escenas reales y afirman que el sistema detecta lesiones incipientes $\le 5\,\%$ e insectos de $1\text{ mm}$.
  - En `vision_service.py` (líneas 347, 398–423, 508–564) y `verificacion.json`:
    1. El catálogo activo incluye **`yolo26n_plantvillage_classify`** (`Acc@1 = 100 %` en *PlantVillage*).
    2. Los detectores entrenados (**`yolo26n_plantdoc_detect`**, test `mAP50 = 49,26 %`, `mAP50-95 = 32,16 %`; y `yolo11n_plantdoc_detect`) usan cajas de **hoja completa** (`box_semantics = 'whole_leaf'`, `severidad_disponible = false`), por lo que **no miden severidad de lesión $\le 5\,\%$**.
    3. Las trampas amarillas (`TRAMPA_AMARILLA`) poseen actualmente un respaldo heurístico de **colorimetría HSV y umbralización adaptativa** (`procesar_trampa_amarilla_colorimetria()`), sin pesos YOLO entrenados para insectos.
- **Corrección requerida:** En `2.8` y `2.10.3`, fundamentar teóricamente la distinción de contrato entre **clasificación foliar (`PlantVillage`)**, **detección de hoja completa (`PlantDoc`)** y **detección de lesiones/insectos en campo** (incluyendo `mAP@50-95` —faltante en `2.10.3`—, `Accuracy Top-1` y el método de interpolación discreta de `AP` frente a la integral continua de la Ec. 25, además de las bases de umbralización adaptativa/HSV auxiliar).

#### `TC-16` — Ausencia de fundamentación estadística para la validación experimental (`Cap. III` §3.7)
- **Ubicación:** `2.10`–`2.12`, PDF págs. 73–85, `P542`–`P601`.
- **Tipo / Severidad:** `(b) INCUMPLIMIENTO` | **MEDIA**
- **Evidencia textual vs. `Cap. III`:** `2.10` define métricas descriptivas (`D_reg`, `L_tx`, `RMSE`, `e_ss`, `IAE`, `mAP`), pero omite totalmente los fundamentos estadísticos de contraste de hipótesis utilizados en `tesis/cap3_diseno_metodologico.md` (§3.7): pruebas de supuestos (**Shapiro-Wilk**, **D'Agostino-Pearson**, **Levene** de Brown-Forsythe, **Durbin-Watson**), pruebas no paramétricas (**U de Mann-Whitney**, **W de Wilcoxon** pareada, **correlación $\rho$ de Spearman**) y métricas de tamaño del efecto ($r_{rb}$, $|r|$ de Rosenthal).
- **Corrección requerida:** Incorporar un subapartado breve de fundamentos estadísticos inferenciales en `2.10` (o en una subsección de evaluación experimental coherente con `Cap. III`).

---

### 3.4 Bloque 4: Tecnologías IoT, Electrónica de Potencia, Hardware Embebido y Software (`2.6`, `2.9`, `2.10.1`, `Table[4]`/`Tabla 5`, Ec. 16–18)

#### `TC-17` — Error de protocolo de bus en `DHT22` (`OneWire`) e incompatibilidad física con muestreo determinista a `10 Hz`
- **Ubicación:** `2.6.1`, `2.7.2`, `2.9.1`, PDF págs. 53, 60, 71, `P458`, `P494`, `P537`.
- **Tipo / Severidad:** `(a) ERROR objetivo` | **CRÍTICA**
- **Evidencia textual:**
  - `P458`: *«sensores termohigrométricos digitales **SHT31/DHT22 con bus I2C/OneWire**»*.
  - `P537`: *«Para la **lectura determinista** de los sensores termohigrométricos (**SHT31/DHT22**)...»*
- **Análisis técnico (verificado con hojas técnicas de Sensirion SHT31 y Aosong DHT22/AM2302):**
  1. El `DHT22` **no utiliza el protocolo `1-Wire` (`OneWire`) de Dallas/Maxim** (que sí utiliza el `DS18B20`), sino un **protocolo propietario de un solo hilo (*single-bus*)** incompatible eléctrica y temporalmente con el bus `OneWire`.
  2. El `DHT22` requiere un intervalo mínimo de muestreo de **$2{,}0\text{ s}$ (`0,5 Hz`)**, precisión inferior ($\pm 0{,}5\,^\circ\text{C}$, $\pm 2\text{–}5\,\%\,\text{HR}$) y lectura *bit-banged* sensible a interrupciones Wi-Fi/RTOS, por lo que **es físicamente incompatible** con la lectura determinista a **`10 Hz` (`100 ms`)** del `ESP32` en `main.cpp` (que utiliza exclusivamente **`SHT31`** por `I2C` a `0x44`, con exactitud nominal $\pm 0{,}2\text{–}0{,}3\,^\circ\text{C}$ y $\pm 2\,\%\,\text{HR}$).
- **Corrección requerida:** Eliminar `DHT22` como sensor activo del prototipo (relegándolo si acaso a alternativa descartada en selección), corregir la atribución de `OneWire` asignándola correctamente al **`DS18B20`** (`GPIO 4`), y especificar **`SHT31`** en `I2C` (`0x44`, `SDA=GPIO21`, `SCL=GPIO22`).

#### `TC-18` — Error de electrónica de potencia: PWM de alta frecuencia sobre extractores a través de relevadores de estado sólido (`SSR`)
- **Ubicación:** `2.4.4`, `2.9.1`, `2.13` ítem 18, PDF págs. 45, 71, 88, `P419`, `P537`, `P621`.
- **Tipo / Severidad:** `(a) ERROR objetivo` | **CRÍTICA**
- **Evidencia textual:**
  - `P419`: *«extractores axiales controlados por modulación de ancho de pulso PWM **a través de relevadores de estado sólido**»*.
  - `P537`: *«generación de señales PWM **hacia los relevadores de estado sólido de los extractores y electroválvulas de nebulización**»*.
  - `P621` (`2.13`): *«controlar de forma continua la velocidad de los extractores axiales **mediante relevadores de estado sólido**»*.
- **Análisis técnico vs. `config_invernadero.h` y `main.cpp`:**
  1. Un `SSR` convencional de corriente alterna (cruce por cero a 50/60 Hz) **no puede transmitir señales PWM de `25 kHz` (`LEDC`)** ni regular continuamente velocidad de motores DC o electroválvulas; exige modulación proporcional lenta por ventana de tiempo (como los `2000 ms` aplicados al **calefactor resistivo 220 V AC** en `GPIO 23`).
  2. En el firmware real (`config_invernadero.h` líneas 13–16 y `main.cpp` líneas 211–226), el **extractor axial 12 V DC** se gobierna con un **transistor MOSFET canal-N (`IRLZ44N`) en `GPIO 19` mediante `LEDC` PWM a `25 kHz` (8 bits)**, mientras que el **`SSR` en `GPIO 23`** conmuta exclusivamente el **calefactor 220 V AC**, y el humidificador (`GPIO 18`) y la bomba (`GPIO 26`) operan mediante **módulo de relés `Active-LOW`**.
- **Corrección requerida:** Separar rigurosamente la fundamentación de: (a) conmutación PWM ultrasónica (`25 kHz`) mediante **MOSFET** para cargas DC inductivas/ventiladores, y (b) modulación temporal proporcional en ventana lenta (`2,0 s`) mediante **SSR** optoacoplado con detección de cruce por cero para el calefactor AC.

#### `TC-19` — Contradicción entre los niveles MQTT QoS 1/2 exigidos en el borrador y el uso real de `PubSubClient` (limitado a QoS 0 en publicación)
- **Ubicación:** `2.6.2`, PDF pág. 55–56, `P467`, `Table[4]` (`Tabla 5`) fila 4.
- **Tipo / Severidad:** `(a) ERROR objetivo` | **ALTA**
- **Evidencia textual vs. Código real:**
  - `P467` y `Table[4]` fila 4: afirman que *«QoS 2 [...] idóneo para comandos críticos de actuación»* y que *«El uso de MQTT QoS 1/2 garantiza la meta de disponibilidad de registros >= 98 %»*.
  - En `firmware/esp32_control/src/main.cpp` (líneas 8, 288–292, 320, 341): el nodo `ESP32` utiliza la librería **`PubSubClient 2.8`**, cuya función `publish()` **solo soporta `QoS 0`** (sin confirmación `PUBACK`), y sus llamadas `mqttClient.subscribe(TOPIC_CONTROL_SP)` omiten el segundo argumento y suscriben por defecto en `QoS 0` (además, `PubSubClient` no soporta `QoS 2` en ninguna operación). Por su parte, `worker.py` y `mqtt_client.py` (`paho-mqtt`) usan `qos=1`, nunca `qos=2`.
- **Corrección requerida:** Alinear la descripción teórica de `2.6.2` y `Tabla 5` al nivel realmente implementado (`QoS 0` desde `PubSubClient` en el ESP32 apoyado en la fiabilidad TCP de red LAN y `QoS 1` en `Telegraf`/`FastAPI`/`worker.py`), o documentar como trabajo/mejora la migración del cliente ESP32 hacia `esp-mqtt`/`AsyncMqttClient` si se requiere `QoS 1` ascendente.

#### `TC-20` — Afirmación inexacta sobre aislamiento físico de núcleos en `ESP32` y omisión de sincronización de relojes (NTP) para `L_tx` (Ecuación 17)
- **Ubicación:** `2.9.1` y `2.10.1`, PDF págs. 71, 74, `P537`, `P549`–`P550` (Ecuación 17).
- **Tipo / Severidad:** `(a) ERROR objetivo` | **ALTA**
- **Evidencia textual vs. `main.cpp`:**
  - `P537`: *«Su arquitectura de doble núcleo permite dedicar un núcleo al manejo de la pila inalámbrica Wi-Fi/MQTT y el segundo núcleo a la **ejecución sin latencia de interrupciones** del bucle de muestreo y actuación PID.»*
  - `P550` (Ec. 17): $L_{tx} = t_{db} - t_{\text{nodo}}\;[\text{s}]$.
- **Análisis técnico:**
  1. En `main.cpp` (líneas 397–427), todo el firmware de aplicación corre en un **superlazo único de Arduino (`loop()`)** usando temporización cooperativa por `millis()`, sin `xTaskCreatePinnedToCore` dedicado ni interrupciones de temporizador hardware para aislar el PID de bloqueos en `reconectar_mqtt()` o en las lecturas `OneWire`/`I2C`. Además, el `ESP32` posee **no linealidad conocida en su ADC SAR de 12 bits**, no mencionada en `2.4.4` ni `2.9.1`.
  2. Medir $L_{tx} = t_{db} - t_{\text{nodo}}$ entre el `ESP32` y la base de datos exige relojes sincronizados (`NTP`); sin embargo, `2.6` no fundamenta sincronización horaria y `main.cpp` (línea 308) publica `timestamp_ms = millis()` (tiempo relativo desde el encendido, no *epoch* UTC), imposibilitando el cálculo directo de la Ec. 17 sin conversión/NTP.
- **Corrección requerida:** Precisar en `2.9.1` la arquitectura real de tareas FreeRTOS/Arduino del ESP32 (y el papel del *Hardware Watchdog* `esp_task_wdt` de 10 s y las limitaciones ADC) y añadir el fundamento de sincronización temporal (`NTP` / marca de recepción en *broker* o servidor) en `2.6` y `2.10.1`.

#### `TC-21` — Desajuste masivo de pila tecnológica: 7 tecnologías «fantasma» no usadas vs. 13 tecnologías reales sin fundamentar
- **Ubicación:** `2.6.1`, `2.9.1`–`2.9.2`, `2.10.3`, PDF págs. 53–54, 71–73, 78, `P458`–`P461`, `P494`, `P537`–`P541`, `P574`.
- **Tipo / Severidad:** `(b) INCUMPLIMIENTO` | **CRÍTICA**
- **Evidencia textual vs. Código real (`config_invernadero.h`, `main.cpp`, `docker-compose.yml`, `settings.py`, `cap3`):**

| Categoría | Tecnologías declaradas en `1.2.docx` que **NO existen** en el proyecto real | Tecnologías **implementadas en el proyecto real** que carecen de fundamento en `1.2.docx` |
| :--- | :--- | :--- |
| **Sensores / Actuadores** | `DHT22` (`P458`, `P494`, `P537`), `AirWet` (`P274` Cap. I), `fluxómetro caudalímetro digital` (`Table[0]`, `P574`) | `BH1750` (luxómetro I2C `0x23`), `DS18B20` (sonda edáfica OneWire `GPIO 4`; ausente en Cap. II), interruptor de **flotador** (`GPIO 35`), **calefactor 220 V AC + SSR** (`GPIO 23`), **MOSFET `IRLZ44N`** (`25 kHz`, `GPIO 19`), relés `Active-LOW` |
| **Cómputo / Middleware** | `Raspberry Pi 4/5` (`P538`), `Node-RED` (`P460`, `P541`), redes `HC-12` / `LoRaWAN` / `SigFox` (`P459` sin descarte explícito) | **Docker / Docker Compose** (6 contenedores aislados), **`Telegraf` `1.30.0`**, *Hardware Watchdog* (`WDT 10 s`), autenticación `Mosquitto` (`PBKDF2-SHA512`) |
| **Persistencia / Backend / Frontend** | `PostgreSQL / TimescaleDB` (`P460`, `P541`), `Angular` (`P461`) | **`InfluxDB v2`** (solo nombrado sin teoría de series temporales), **`Grafana 10.4.1`**, **`FastAPI`** (solo nombrado sin teoría ASGI/Pydantic), **`Django 6.1.2`**, **`SQLite` en modo `WAL`** (`aiosqlite`), **`Telegram Bot API`** |

- **Corrección requerida:** Purgar de Cap. II toda referencia operativa a `Node-RED`, `PostgreSQL/TimescaleDB`, `Angular`, `AirWet`, `DHT22`, `Raspberry Pi` y `caudalímetro` (o justificar brevemente por qué se descartan), e incorporar la fundamentación técnica de la pila real (`BH1750`, `DS18B20`/OneWire, flotador, etapa MOSFET+SSR, contenedorización Docker, `Telegraf → InfluxDB v2 → Grafana`, `FastAPI`, `Django + SQLite WAL` y mensajería `Telegram`).

#### `TC-22` — Título engañoso en `Table[4]` (`Tabla 5`) y omisión de tópicos reales y seguridad MQTT
- **Ubicación:** `2.6.2`, PDF págs. 54–56, `P464`, `P469`–`P472` (`Table[4]` / `Tabla 5`).
- **Tipo / Severidad:** `(b) INCUMPLIMIENTO` | **MEDIA**
- **Evidencia textual:**
  - `P470` titula la `Tabla 5`: *«Comparativa técnica de protocolos de mensajería IoT (MQTT, CoAP, HTTP) **y tecnologías de red** para monitoreo agrícola»*, pero las columnas de `Table[4]` solo comparan `MQTT`, `CoAP` y `HTTP/1.1 REST` — **no compara ninguna tecnología de red** (`Wi-Fi`, `HC-12`, `LoRaWAN`).
  - `P464` cita tópicos de ejemplo `invernadero/papa/clima` e `invernadero/papa/control_pid`, mientras `config_invernadero.h` y `config.py` usan `invernadero/telemetria/microclima`, `invernadero/telemetria/pid`, `invernadero/control/setpoints` (`setpoint` en firmware), `invernadero/vision/detecciones` e `invernadero/riesgo/indice`. Tampoco se aborda la seguridad en MQTT (autenticación `PBKDF2-SHA512` implementada en `docker-compose.yml`).
- **Corrección requerida:** Agregar la subtabla o filas de tecnologías de red (Wi-Fi IEEE 802.11 b/g/n frente a sub-GHz/LPWAN) o corregir el título de la `Tabla 5`, actualizar los nombres de tópicos al esquema real e incluir principios de seguridad M2M.

---

### 3.5 Bloque 5: Coherencia Estructural y Epistemológica de la Sección `2.2` (`2.1`–`2.2`, `2.10`–`2.13`, `Table[1]`/`Tabla 2`, `Table[7]`/`Tabla 8`)

#### `TC-23` — Incumplimiento estructural con la Guía Institucional USB e invasión de contenido propio del Capítulo III
- **Ubicación:** Todo el Capítulo II (`P343`–`P631`, PDF págs. 29–90), en especial `2.10` (`P542`–`P574`) y `2.12` (`P591`–`P601`).
- **Tipo / Severidad:** `(b) INCUMPLIMIENTO` | **CRÍTICA**
- **Evidencia textual vs. `00_contexto.md`:**
  - La Guía Orientadora USB exige en Cap. II (`Fundamentación teórica y legal`) las secciones `2.1 Antecedentes` (`2.1.1`–`2.1.2`), `2.2 Bases teóricas` (`2.2.1`–`2.2.2`) y `2.3 Marco legal y contextual` (`2.3.1`–`2.3.2`). El borrador `1.2.docx` deja los antecedentes en Cap. I, omite el Marco Legal y organiza las bases teóricas en `2.1`–`2.14.1`.
  - Además, `2.10` y `2.12` mezclan teoría con **reglas operacionales de diseño, umbrales de aceptación, estructura de fichas de entrevista y diseño de bitácoras experimentales** (`P544`, `P596`–`P601`), duplicando funciones propias del **Capítulo III** (`Diseño Metodológico`) e incluso mencionando herramientas ausentes en `2.6` (como *«la teoría de colas»* en `P594` o *«curvas de reacción higrométrica»* en `P598` que `scripts/ejecutar_fase2_identificacion_pid.py` no modela).
- **Corrección requerida:** Reestructurar bajo el esquema oficial USB (`2.2.1` y `2.2.2`), trasladar criterios operacionales/instrumentos al Cap. III y mantener en `2.2` únicamente los fundamentos conceptuales y matemáticos.

#### `TC-24` — Sobreafirmación en `2.2.2` (`Table[1]`/`Tabla 2`: «Agricultura 5.0» y «Gemelos Digitales») y ruido teórico en `2.7.3` (`Fuzzy-PID`, `MPC`)
- **Ubicación:** `2.2.2` (`P354`, `Table[1]`/`Tabla 2` fila 5), `2.7.3` (`P501`–`P503`), PDF págs. 32–33, 62–63.
- **Tipo / Severidad:** `(b) INCUMPLIMIENTO` | **MEDIA**
- **Evidencia textual:**
  - `Table[1]` (`Tabla 2`, fila 5): atribuye a Agricultura 5.0 (2023–Presente) **«Gemelos Digitales»** y **«Homeostasis autónoma en lazo cerrado local [...] con detección temprana <= 5 % severidad»**, aunque el Capítulo II no fundamenta qué es un gemelo digital (pese a existir una vista interactiva en `Django`) ni fundamenta la IA explicable (`SHAP`) que `P354` menciona genéricamente como *«inteligencia artificial explicable»*.
  - `2.7.3` dedica dos párrafos extensos a `Fuzzy-PID` y `MPC` que no forman parte del sistema implementado, mientras omite los algoritmos de control realmente implementados (`split-range`, cascada, `Optuna TPE`).
- **Corrección requerida:** Si se incluye «Gemelo Digital» en `Tabla 2` y el panel `Django` lo implementa, fundamentarlo brevemente en `2.9.2`; de lo contrario, ajustar las afirmaciones de `Tabla 2` al alcance real del prototipo y recortar `2.7.3`.

#### `TC-25` — Errores tipográficos y omisión de `Tabla 2`–`Tabla 8` en el Índice de Tablas preliminar
- **Ubicación:** Índice preliminar (`P106`, PDF pág. 7), `2.10.1` (`P549`, PDF pág. 74), `2.13` (`P611`, PDF pág. 86) y `Table[1]`–`Table[7]`.
- **Tipo / Severidad:** `(a) ERROR objetivo` | **BAJA**
- **Evidencia textual:**
  - `P549`: error tipográfico `deExtremo a Extremo` (falta espacio).
  - `P611`: error tipográfico `8.Contenido Volumétrico` (falta espacio tras el punto).
  - `P106` (`Índice de Tablas`): lista únicamente `Tabla 1. Matriz de operacionalización de variables del sistema`, omitiendo las siete tablas del Capítulo II (`Tabla 2`–`Tabla 8`, correspondientes a `Table[1]`–`Table[7]`).
- **Corrección requerida:** Corregir las erratas tipográficas y actualizar automáticamente el `Índice de Tablas` del documento `.docx`.

#### `TC-26` — Glosario (`2.13`) incompleto frente al léxico técnico real y precisiones formales en `Ec. 15` y `Ec. 25`
- **Ubicación:** `2.8.1` (`P510`, Ec. 15), `2.10.3` (`P573`, Ec. 25), `2.13` (`P602`–`P628`, PDF págs. 85–89).
- **Tipo / Severidad:** `(c) SUGERENCIA` | **MEDIA**
- **Evidencia textual:**
  - `2.13` define 25 términos básicos, pero omite siglas y conceptos centrales del código real y de `Cap. III`: `LWH`, `Hampel`, `EMA`, `TPE`, `Optuna`, `XGBoost`, `SHAP`, `Brier Score`, `WAL`, `OneWire`, `WDT`, `SSR`, `MOSFET`, `FOPDT`, `SIMC`, `VDI 2206`.
  - `P510` (Ec. 15): formula la convolución discreta 2D clásica con inversión de índices $I(i-m, j-n)\cdot K(m,n)$, mientras que en implementaciones de *Deep Learning* (PyTorch/`Ultralytics`) el operador efectivo es correlación cruzada sin inversión de signo. Asimismo, `P573` (Ec. 25) escribe $AP_i = \int_0^1 P_i(R)\,dR$ sin mencionar la envolvente monótona interpolada discreta usada en evaluación real (COCO / Padilla et al., 2020).
- **Corrección requerida:** Ampliar la sección `2.13` (o glosario general) con las siglas técnicas reales del proyecto y añadir las precisiones formales de correlación cruzada (Ec. 15) e interpolación discreta de precisión promedio (Ec. 25).

---

## 4. Matrices de Verificación Técnica y Trazabilidad

### 4.1 Verificación de Benchmarks YOLO (`Table[6]` / `Tabla 7`) frente a Ultralytics Oficial

| Modelo en `Table[6]` (`1.2.docx`) | Parámetros (M) Borrador vs. Oficial | FLOPs (B) Borrador vs. Oficial | `mAP@50-95` (%) Borrador vs. Oficial | Latencia CPU ONNX (ms) Borrador vs. Oficial | Dictamen Técnico |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`YOLOv5n / v5s`** | `1,9 – 7,2` / `1,9 – 7,2` | `4,5 – 16,5` / `4,5 – 16,5` | `28,0 – 37,4` / `28,0 – 37,4` | `~75 – 180` / (`73,6–120,7` en `v5nu/su`) | Parámetros/FLOPs/mAP correctos para `v5`; latencia `~75–180` sin fuente homogénea exacta. |
| **`YOLOv8n`** | `3,2` / `3,2` | `8,7` / `8,7` | `37,3` / `37,3` | `~80,4` / `80,4` | **Verificado** contra Ultralytics oficial. (Nota: Blas Lozano et al., 2024/2025 fue presentado en CISCI 2025 sobre tomate a 24 FPS). |
| **`YOLO11n`** | `2,6` / `2,6` | `6,5` / `6,5` | `39,5` / `39,5` | **`~68,2` vs. `56,1 ± 0,8`** | **ERROR OBJETIVO (`TC-13`):** Latencia CPU ONNX oficial de `YOLO11n` es `56,1 ms`, no `68,2 ms`. |
| **`YOLO26n`** | `2,4` / `2,4` | `5,4` vs. `5,5` *(early vs. actual)* | `40,9` / `40,9` | `38,9 ± 0,7` / `38,9 ± 0,7` | Params, mAP y latencia **verificados**; FLOPs revisado a `5,5 B` en docs vigentes. |
| **`YOLO26s`** | `9,5` / `9,5` | `20,7` vs. `20,9` | `48,6` / `48,6` | `87,2 ± 0,9` / `87,2 ± 0,9` | Params, mAP y latencia **verificados**; FLOPs revisado a `20,9 B` en docs vigentes. |
| **`YOLO26m`** | `20,4` / `20,4` | `68,2` vs. `68,4` | `53,1` / `53,1` | `220,0 ± 1,4` / `220,0 ± 1,4` | Params, mAP y latencia **verificados**; FLOPs revisado a `68,4 B` en docs vigentes. |

### 4.2 Verificación de Ecuaciones del Capítulo II (`Ec. 1`–`Ec. 25`)

| Ecuación (`P###`) | Contenido | Consistencia SI / Álgebra | Observación de Tribunal |
| :--- | :--- | :---: | :--- |
| **Ec. 1** (`P389`) | Balance térmico $dT_{\text{in}}/dt$ | **Consistente en SI**, pero parámetros incompletos | Falta parametrización barométrica de La Paz ($\rho \approx 0{,}78\text{–}0{,}85\text{ kg/m}^3$ vs. $1{,}2$), coeficientes de $L(T_{\text{in}})$ y notación $\rho_g$ en lugar de `p_g`. |
| **Ec. 2** (`P403`) | Balance hídrico $dW_{\text{in}}/dt$ | **ERROR DIMENSIONAL (`TC-01`)** | `P402` declara $\text{g/kg}$ o $\text{kg/m}^3$; ninguna coincide con la fórmula tal como está escrita junto a $E$ en $\text{kg/(m}^2\cdot\text{s)}$ y $\rho$. Solo vale para $W$ en $\text{kg/kg}$. |
| **Ec. 3** (`P405`) | $\text{HR}(\%) = (V_{\text{AIRE}}/V_{\text{SAT}})\cdot 100$ | **Consistente** | Falta ecuación puente $V_{\text{AIRE}}(W_{\text{in}}, P_{\text{atm}})$ desde Ec. 2. |
| **Ec. 4–6** (`P410–412`) | Tetens $V_{\text{SAT}}, V_{\text{AIRE}}, \text{DPV}$ | **Consistente ($T \ge 0\,^\circ\text{C}$)** | Falta régimen sobre hielo ($T < 0\,^\circ\text{C}$ en heladas de La Paz) y aclaración sobre constante $237{,}7$ de Magnus en punto de rocío (`main.cpp`). |
| **Ec. 7–8** (`P421–422`) | $\omega_g(\%)$ y $\theta_v(\%\,\text{VWC})$ | **Consistente numéricamente** | Requiere $\rho_b, \rho_w$ en unidades coherentes ($\text{g/cm}^3$); corregir definición en `P611` que omite $\rho_w$. |
| **Ec. 9a–9b** (`P439–440`) | Criterios de Hutton | **Exacta** | Corregir `Tabla 4` (`Table[3]`) que mezcla `85–90 %` y `DPV < 0,4 kPa` dentro del criterio de Hutton. |
| **Ec. 10–12** (`P480–484`) | Error y PID continuo / Laplace | **Álgebra correcta; signo ambiguo (`TC-07`)** | Con $e = SP - PV$ y $K_p > 0$, $T > SP$ da $u < 0$, contrario a `P486` (aumento de extracción) salvo *split-range* explícito. |
| **Ec. 13** (`P490`) | PID discreto | **Incompleta vs. texto (`TC-09`)** | Muestra solo Euler hacia atrás posicional sin Tustin, sin forma incremental, sin filtro D y sin derivada sobre PV / *anti-windup*. |
| **Ec. 14** (`P493`) | Planta FOPDT | **Consistente** | Insuficiente para justificar `T_d = τ_2` en `Tabla 6` fila 5 (que exige SOPDT, `TC-08`). |
| **Ec. 15** (`P510`) | Convolución discreta 2D | **Consistente** | En rigor matemático de CNN (PyTorch), el operador implementado suele ser correlación cruzada $I(i+m, j+n)K(m,n)$; conviene aclararlo por rigor. |
| **Ec. 16–18** (`P548–552`) | $D_{\text{reg}}, L_{tx}, \text{RMSE}$ | **Consistente con observación** | Ec. 17 ($L_{tx} = t_{db} - t_{\text{nodo}}$) exige sincronización NTP ausente en el firmware (`millis()`). |
| **Ec. 19–20** (`P556–559`) | $e_{ss}(\%)$ e $\text{IAE}$ | **Parcial (`TC-11`)** | Ec. 19 divide por $SP$ en $^\circ\text{C}$ (no invariante ante cero Celsius); faltan ecuaciones formales de $M_p$, $t_s$, $\text{ITAE}$ y $TV_u$. |
| **Ec. 21–25** (`P564–573`) | IoU, P, R, F1, AP, mAP@0.5 | **Consistente** | Ec. 25 usa integral continua; conviene precisar interpolación discreta (COCO/VOC), agregar `mAP@50-95` y `Top-1 Acc`. |

---

## 5. Recomendaciones Priorizadas de Corrección

1. **Corregir las fallas físico-matemáticas y técnicas objetivas (`TC-01`, `TC-02`, `TC-07`, `TC-08`, `TC-13`, `TC-17`, `TC-18`, `TC-19`):**
   - Corregir unidades de $W_{\text{in}}$ en la Ec. 2 a $\text{kg}_{\text{agua}}/\text{kg}_{\text{aire}}$ y agregar el cálculo barométrico de $\rho$, $C_p\rho$ y $\gamma$ para La Paz ($3.600\text{ m s. n. m.}$, $65\text{–}67{,}5\text{ kPa}$).
   - Rehacer la `Tabla 3` (`Table[2]`) desacoplando `HR` diurna y nocturna para eliminar la contradicción psicrométrica con $\text{DPV} < 0{,}4\text{ kPa}$.
   - Corregir el sentido de acción en `2.7.1`, corregir `Tabla 6` (`Table[5]`, fila 5 SIMC serie vs. ideal / FOPDT vs. SOPDT) e incluir Cohen-Coon, y alinear Ec. 13 con derivada sobre PV + *anti-windup* + *split-range*.
   - Corregir `DHT22` (`OneWire` $\to$ descartado frente a `SHT31` `I2C` a 10 Hz), separar `MOSFET PWM 25 kHz` (extractor DC) de `SSR` por ventana de tiempo (calefactor AC), ajustar QoS MQTT a `PubSubClient` (`QoS 0` en nodo) vs. `paho-mqtt` (`QoS 1`), y corregir `YOLO11n` a `56,1 ms` + siglas `STAL` + autoría real (`YOLOv8n`) de `ASAHI-AR`.
2. **Alinear completamente las bases teóricas con el sistema real y el Capítulo III (`TC-03`, `TC-10`, `TC-12`, `TC-21`):**
   - Incorporar fundamentos de las 4 clases fitosanitarias faltantes (*Alternaria solani*, *Liriomyza huidobrensis*, *Myzus persicae*, *Phthorimaea operculella*), del filtrado Hampel + EMA, optimización bayesiana `Optuna (TPE)`, control en cascada y *split-range*, modelado `XGBoost` + calibración isotónica/`Brier Score` + `SHAP` + fusión multimodal, pruebas estadísticas no paramétricas, y la pila real (`BH1750`, `DS18B20`, flotador, `Docker`, `Telegraf`, `InfluxDB v2`, `Grafana`, `FastAPI`, `Django`, `SQLite WAL`, `Telegram`).
   - Retirar `Node-RED`, `PostgreSQL/TimescaleDB`, `Angular`, `AirWet`, `DHT22`, `Raspberry Pi` y `caudalímetro` como componentes del sistema (o consignarlos únicamente como alternativas evaluadas y descartadas).
3. **Reestructurar según la Guía Institucional USB (`TC-23`):** Encajar el capítulo dentro de `2.2 Bases teóricas` (`2.2.1` y `2.2.2`), mover antecedentes a `2.1`, agregar `2.3 Marco legal y contextual`, y depurar de Cap. II las reglas operacionales de instrumentación y evaluación propias del Capítulo III.
