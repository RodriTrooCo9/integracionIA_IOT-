# Guía Técnica de Armado Físico, Pruebas en Banco y Flujo Operativo

**Proyecto:** Sistema prototipo integrado IoT–PID–IA para el cultivo de papa bajo invernadero (La Paz, Bolivia)  
**Fuentes de verdad:** [`config_invernadero.h`](file:///home/rodrigo/Desktop/IOTtesis/firmware/esp32_control/include/config_invernadero.h), [`main.cpp`](file:///home/rodrigo/Desktop/IOTtesis/firmware/esp32_control/src/main.cpp), [`worker.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/worker.py), [`diagrama_flujo_funcionamiento.png`](file:///home/rodrigo/Desktop/IOTtesis/hardware/diagrama_flujo_funcionamiento.png)

> **Regla de oro de seguridad:** Arma primero **toda la etapa de alimentación (`P01`–`P06`) y verifica los voltajes con multímetro en vacío** ANTES de insertar el **ESP32** (`C01`) en su base con borneras (`C02`).

---

## 1. Armado Objeto por Objeto (Conexiones Exactas)

### Bloque A — Alimentación, Protecciones y Caja Estanca (`P01`–`P07`)
1. **Tablero AC `220 V / 50 Hz` (cumplimiento NB 777):**
   - Cable de alimentación (`L`, `N`, `PE`) entra a la caja `IP65` (`P07`) por un prensaestopas `PG9`.
   - Conecta primero al **Disyuntor Diferencial `25 A / 30 mA`** (`P05`) y de ahí al **Termomagnético bipolar `C6/C10`** (`P05`). Todo cable `220 V` debe usar `AWG 16` con terminales o punteras, nunca empalmes sueltos ni cinta floja.
   - Desde la salida del termomagnético alimenta dos ramas:
     - Rama 1 (`L`, `N`, `PE`): borneras `L`, `N`, `GND` de la **Fuente Switching `12 V DC / 10 A`** (`P01`).
     - Rama 2 (`L` interrumpida por `SSR`): un polo del **SSR-25DA** (`P03/A03`, ver Bloque C).
2. **Distribución DC (`12 V` y `5,00 V`) con Masa Común (`GND`):**
   - Del `+V` (`12 V`) de la fuente `P01`, saca un fusible de `5 A` hacia una regleta de borneras **`+12 V_ACT`** (alimentará extractores `A02` y bomba `A07`) y otro fusible de `2 A` hacia las entradas `IN+` de **ambos convertidores Buck `LM2596`** (`P02`).
   - **Calibración obligatoria en vacío:** enciende `P01`, mide con multímetro la salida `OUT+/OUT-` de los dos `LM2596` y gira su potenciómetro multivuelta hasta leer **`5,00 V ± 0,05 V`**. Fija el tornillo con una gota de silicona/esmalte.
   - Conecta la salida del **Buck #1 (`5,00 V`)** al pin **`VIN` (`5V`)** y **`GND`** del **ESP32** (`C01`/`C02`).
   - Conecta la salida del **Buck #2 (`5,00 V`)** únicamente a **`JD-VCC` (o `VCC` de bobinas)** del módulo de relés (`A05`) y al humidificador USB (`A06`) si es de `5 V`. **Une todas las tierras (`GND 12 V` = `GND 5 V` = `GND ESP32`)** en una bornera común de `GND`, salvo la línea aislada de optoacopladores si usas jumper `JD-VCC`.

---

### Bloque B — Controlador y Sensores (`C01`, `C02`, `S01`–`S05`)
Inserta el **ESP32 DevKit V1 (`C01`)** en el **Screw Terminal Shield (`C02`)** con todo apagado. Conecta cada sensor usando cable blindado o par trenzado limpio:

1. **`S01` — `GY-SHT31-D` (Temp. y HR de aire, bus I2C `0x44`):**
   - `VCC` $\rightarrow$ **`3.3 V`** del ESP32 | `GND` $\rightarrow$ **`GND`** | `SDA` $\rightarrow$ **`GPIO 21`** | `SCL` $\rightarrow$ **`GPIO 22`** | `ADDR` $\rightarrow$ **`GND`** (o libre, por defecto `0x44`).
   - *Armado mecánico:* colócalo a la altura del dosel de las plantas (centro del invernadero), dentro de la caja ventilada / pantalla de radiación para que el sol directo ni las gotas de nebulización alteren la lectura.
2. **`S02` — `GY-302` (`BH1750FVI`, Luxómetro, bus I2C `0x23`):**
   - Comparte el mismo bus I2C en paralelo con el SHT31: `VCC` $\rightarrow$ **`3.3 V`** | `GND` $\rightarrow$ **`GND`** | `SDA` $\rightarrow$ **`GPIO 21`** | `SCL` $\rightarrow$ **`GPIO 22`** | `ADDR` $\rightarrow$ **`GND`** (`0x23`).
   - *Armado mecánico:* mirando hacia arriba cerca del dosel, sin sombra del chasis. *(Si usas cables I2C de más de `50 cm`, mantén `SDA` y `SCL` cortos para evitar ruido en el bus).*
3. **`S03` — Sonda `DS18B20` (Temp. de suelo, `OneWire`):**
   - Cable rojo (`VCC`) $\rightarrow$ **`3.3 V`** | Cable negro (`GND`) $\rightarrow$ **`GND`** | Cable amarillo/blanco (`DATA`) $\rightarrow$ **`GPIO 4`**.
   - **Obligatorio:** soldar o empernar una resistencia de **`4,7 kΩ`** entre **`GPIO 4`** y **`3.3 V`**.
   - *Armado mecánico:* enterrar la cápsula de acero a `10–12 cm` de profundidad junto a la zona radicular del tubérculo en la maceta central.
4. **`S04` — Sensor Capacitivo de Humedad de Suelo `v1.2 / v2.0`:**
   - `VCC` $\rightarrow$ **`3.3 V`** | `GND` $\rightarrow$ **`GND`** | `AOUT` $\rightarrow$ **`GPIO 34`** (`ADC1_CH6`). *(Nota: alimentando a `3.3 V` te aseguras de no exceder el rango máximo `3.3 V` del ADC del ESP32 y mantener la compatibilidad con `ADC_SUELO_AIRE_SECO = 3100` y `ADC_SUELO_AGUA_SAT = 1450`).*
   - *Armado mecánico:* antes de enterrarlo en sustrato húmedo, sella los bordes laterales del PCB (fibra expuesta) y la zona electrónica superior con esmalte aislante/silicona neutra y termocontraíble transparente.
5. **`S05` — Flotador de Nivel de Tanque `ZP4510`:**
   - Un cable del flotador $\rightarrow$ **`GND`** | el otro cable $\rightarrow$ **`GPIO 35`**.
   - **Obligatorio (`pin input-only` sin pull-up en silicio):** coloca físicamente una resistencia de **`10 kΩ`** entre **`GPIO 35`** y **`3.3 V`**. Sin esta resistencia, el pin quedará flotando leyendo basura eléctrica aunque `main.cpp` llame `INPUT_PULLUP`.
   - *Armado mecánico:* fijar verticalmente en la pared interna del tanque de `20 L` (`E02`) unos `4–5 cm` por encima de la toma de succión de la bomba.

---

### Bloque C — Actuadores de Potencia y Riego (`A01`–`A07`, `P04`)

1. **`A01 + A02` — Extractores `12 V DC` con Driver PWM `XY-MOS` (`AOD4184`, `25 kHz`):**
   - Lado señal: `PWM` del `XY-MOS` $\rightarrow$ **`GPIO 19`** | `GND` del `XY-MOS` $\rightarrow$ **`GND`** común.
   - Lado potencia: `DC+ / VIN+` $\rightarrow$ **`+12 V_ACT`** (con fusible `5 A`) | `DC- / VIN-` $\rightarrow$ **`GND`** común.
   - Lado carga (`OUT+ / OUT-`): conecta los dos ventiladores de `120 mm` en **paralelo** (`rojo -> OUT+`, `negro -> OUT-`), **y coloca en paralelo en los bornes de salida un diodo Schottky `1N5819` (o `1N4007`) en antiparalelo** (banda/cátodo hacia `OUT+`, ánodo hacia `OUT-`) para absorber los picos inductivos a `25 kHz`.
   - *Armado mecánico:* monta **1 extractor arriba** (sacando aire caliente/húmedo) y **1 intractor abajo** en la cara opuesta (ingresando aire fresco).
2. **`A03 + A04` — Calefactor PTC `220 V AC` con `SSR-25DA` + Disipador:**
   - Lado control (`DC`): borne **`3 (+)`** del `SSR` $\rightarrow$ **`GPIO 23`** | borne **`4 (-)`** del `SSR` $\rightarrow$ **`GND`** común. *(Con `3,3 V` el `SSR-25DA` genuino entra en umbral mínimo de `3–32 V DC`; prueba con el programa de banco que su LED rojo de entrada enciende firme cuando `GPIO 23 = HIGH`. Si ves luz tenue o no conmuta, intercalar un transistor `2N2222`/`BC547` alimentando el lado control del SSR con `5 V`).*
   - Lado AC (`220 V`, **dentro de caja IP65 cerrada y detrás del termomagnético/diferencial**): la fase (`L`) interrumpida pasa por el borne **`1`** y sale por el borne **`2`** hacia un cable del **Calefactor PTC (`300–500 W`)**; el neutro (`N`) va directo al otro cable del calefactor.
   - Aplica **pasta térmica** entre la base metálica del `SSR` y su **disipador de aluminio**, e instala el calefactor sobre soporte ignífugo lejos del plástico agrofilm (`>= 25 cm`) con circulación de aire.
3. **`A05 + A06 + A07` — Módulo de Relés `Active-LOW` para Humidificador y Bomba:**
   - Control (`VCC/GND/IN1/IN2`): `IN1` $\rightarrow$ **`GPIO 18`** (Humidificador) | `IN2` $\rightarrow$ **`GPIO 26`** (Bomba `R385`) | `VCC` $\rightarrow$ **`5 V`** (o `3.3V` en pines lógicos según módulo) + `JD-VCC` a **Buck #2 `5 V`** sin sobrecargar el regulador del ESP32.
   - Carga **Humidificador (`A06`)**: corta el positivo `+5 V` o `+24 V` del humidificador usando el par `COM / NO` del **Canal 1**.
   - Carga **Bomba `R385 12 V` (`A07`)**: conecta `+12 V_ACT` $\rightarrow$ `COM2`, `NO2` $\rightarrow$ `+ rojo` de la bomba, `- negro` de la bomba $\rightarrow$ `GND` común. **Obligatorio:** pon un diodo **`1N4007`** en paralelo a los terminales de la bomba (`banda/cátodo` al `+` de la bomba, `ánodo` al `GND`) para evitar que las chispas inductivas congelen el Wi-Fi del ESP32 al apagar la bomba.

> **Advertencia crítica detectada al auditar el firmware (`main.cpp`):**  
> En la versión congelada actual de [`main.cpp`](file:///home/rodrigo/Desktop/IOTtesis/firmware/esp32_control/src/main.cpp#L358-L366), los pines `GPIO 35` (flotador), `GPIO 18` (relé humidificador) y `GPIO 26` (relé bomba) **se inicializan en estado seguro apagado (`HIGH`)**, pero `loop()` todavía no lee automáticamente `GPIO 35` ni enciende `GPIO 18`/`GPIO 26`. Al montar físicamente la bomba y el humidificador, bastará añadir esas 10 líneas de histéresis en `loop()` (respetando el interbloqueo de tanque vacío del flotador) sobre una rama nueva de firmware posterior al congelamiento de tesis.

---

### Bloque D — Visión Artificial y Mini-Invernadero (`V01`–`V04`, `E01`–`E03`)
- Instala la **Webcam USB 1080p (`V01`)** en brazo/trípode apuntando a la **trampa cromática amarilla (`V03`)** (para ensayo `E6` con `SAHI 320×320`) o a dosel representativo iluminado por la barra **LED `5000–6500 K` (`V04`)**, conectada al servidor/laptop donde corre FastAPI + `vision_service.py`.
- Arma la estructura de **`1,0 × 1,5 × 1,5 m`** (`2,25 m³`) con marco rígido y cubierta tensa de **agrofilm UV**, sellando puertas/uniones para reducir fugas térmicas y reproducir la dinámica térmica (`tau ~ 240 s`).

---

## 2. Protocolo de Pruebas en Banco (Orden Seguro Paso a Paso)

1. **Prueba 1 (En frío — sin energía):** Con multímetro en modo continuidad, verifica **ausencia de cortocircuito** entre `220 V L/N`, `+12 V/GND`, `+5 V/GND` y `3.3 V/GND`. Confirma las dos resistencias pull-up (`4,7 kΩ` en `GPIO 4` y `10 kΩ` en `GPIO 35`).
2. **Prueba 2 (Solo fuente y Buck — sin ESP32 ni cargas):** Conecta `220 V`, calibra ambos `LM2596` a **`5,00 V`** exactos y verifica que el diferencial de `30 mA` dispara al presionar su botón **`TEST`**.
3. **Prueba 3 (Solo ESP32 por USB):** Desconecta `220 V` y `12 V`; conecta el ESP32 a la laptop, abre monitor serie a `115200 baud`, confirma arranque sin resets (`WDT = 10 s`), escaneo I2C (`0x44` para `SHT31` y `0x23` para `BH1750`), lectura de `DS18B20`, `ADC GPIO 34` (al aire ~`3100`, en vaso con agua ~`1450`), y parpadeo de heartbeat en `GPIO 2`.
4. **Prueba 4 (Actuadores en vacío — 12 V primero, 220 V al final):** Prueba el giro suave de los extractores a `25 kHz` (`XY-MOS`), el chasquido limpio de los relés sin reiniciar el ESP32, y por último el calentamiento del PTC en ventana de `2,0 s` dentro de la caja IP65 cerrada.
5. **Prueba 5 (Integración IoT):** Levanta el stack en la laptop (`make gen-passwd && make up && make server`, activando **`MQTT_COMPAT_ESP32_LEGACY=true`** en `.env` para que `worker.py` emita en el tópico exacto `invernadero/control/setpoint`), verifica publicación `1 Hz` en `invernadero/telemetria/microclima` y recepción de setpoints en tiempo real.

---

## 3. Diagrama de Flujo Operativo y Resultados de Pruebas Internas Ejecutadas

El flujo completo entre el nodo de borde (**ESP32 10 Hz / 1 Hz**) y el lazo supervisor en cascada (**Mosquitto -> Visión `YOLO26n` + `SAHI` -> `worker.py` -> FastAPI / Telegram / SQLite WAL**) está representado en [`diagrama_flujo_funcionamiento.png`](file:///home/rodrigo/Desktop/IOTtesis/hardware/diagrama_flujo_funcionamiento.png).

### Pruebas internas ejecutadas en el repositorio (`hardware/test_interno_hardware_pipeline.py`)
1. **Auditoría estática de pines y temporización (`firmware/esp32_control`):** `10/10` pines sin colisiones; confirmados `PWM = 25000 Hz`, `PID = 100 ms (10 Hz)`, `ventana SSR = 2000 ms`, `WDT = 10 s`; identificados `GPIO 34` y `35` como input-only (sin pull-up interno) y señalizados `PIN_DIGITAL_FLOTADOR`, `PIN_RELE_HUMIDIF` y `PIN_RELE_BOMBA` como inicializados apagados en `setup()` sin regla automática aún en `loop()`.
2. **Simulación matemática fiel de `main.cpp` sobre planta FOPDT de La Paz ($K=0{,}1639, \tau=242{,}96\text{ s}, \theta=33{,}33\text{ s}, T_{amb}=8{,}2\,^\circ\text{C}$):**
   - Rechazo del pico atípico simulado de $+12\,^\circ\text{C}$ por filtro **Hampel** (`true`).
   - Activación de **Anti-Windup condicional** durante saturación inicial (`true`).
   - Arranque en rama **Calefactor SSR** (`cv > 0`), error medio absoluto `0,5752 °C` en régimen `600–700 s`, y transición automática a rama **Extractor PWM 25 kHz** (`cv < 0`) al simular carga térmica solar con temperatura final controlada en `18,69 °C` (`SP = 18,0 °C`).
3. **Puente extremo a extremo Backend (`SupervisorWorker` + `MQTT_COMPAT_ESP32_LEGACY=true` + `FastAPI`):**
   - Telemetría de alto riesgo + detección visual (`severidad 14 %`, `8` insectos) $\rightarrow$ Score multimodal **`0,6484`** (**Nivel `ALTO`**) $\rightarrow$ Dual-publish confirmado en `invernadero/control/setpoint` (`sp_temp = 19,5 °C`, `sp_hum = 65,0 %`) + `HTTP 200 OK` en `/api/v1/health` y `/api/v1/control/setpoints`.
   - Adicionalmente, durante esta prueba interna se detectó y corrigió una incompatibilidad en [`mqtt_client.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/services/mqtt_client.py#L47) (`MQTTClientService._on_disconnect`) frente a la firma de 5 argumentos de `paho-mqtt v2`.
4. **Simulador ESP32 en modo `--dry-run --compat-esp32`:** código de salida `0` verificado.
