# Lista de Compras de Hardware (Checklist de Adquisición)

**Proyecto:** Sistema prototipo integrado IoT–PID–IA para invernadero de papa (La Paz, Bolivia)  
**Compatibilidad:** 100 % verificada contra `firmware/esp32_control/src/main.cpp` y `config_invernadero.h`

---

## Bloque 1. Microcontrolador y Sensores (Tiendas de electrónica / robótica)

- [ ] **C01** — **2 × ESP32 DevKit V1 (30 pines, `ESP-WROOM-32`, micro-USB o USB-C)** *(1 principal + 1 de repuesto)*
- [ ] **C02** — **1 × Base de expansión con borneras (*Screw Terminal Shield*) para ESP32 de 30 pines**
- [ ] **S01** — **2 × Módulo sensor `GY-SHT31-D` (Temp. y HR de aire, bus I2C `0x44`, `GPIO 21/22`)** *(1 activo + 1 respaldo/contraste)*
- [ ] **S02** — **1 × Módulo luxómetro `GY-302` (`BH1750FVI`, bus I2C `0x23`, `GPIO 21/22`)**
- [ ] **S03** — **2 × Sonda de temperatura impermeable `DS18B20` (cable de `1 m` o `2 m`, `GPIO 4`)**
- [ ] **S04** — **3 × Sensor capacitivo de humedad de suelo `v1.2` o `v2.0` (analógico `3.3V`, `GPIO 34`)** *(NO comprar el resistivo YL-69)*
- [ ] **S05** — **1 × Sensor de nivel de agua tipo flotador magnético vertical `ZP4510` (`GPIO 35`)**

---

## Bloque 2. Drivers de Potencia y Actuadores (PID Split-Range y Riego)

- [ ] **A01** — **2 × Módulo Driver Dual MOSFET `XY-MOS` (`AOD4184`, `15 A / 400 W`, con optoacoplador, compatible con PWM `3.3V` a `25 kHz` en `GPIO 19`)** *(NO comprar `IRF520` porque no satura a `3.3V`)*
- [ ] **A02** — **2 × Ventilador / Extractor axial `12 V DC` (`120 × 120 × 25 mm`, `0,25–0,40 A`, 2 hilos)** *(1 extractor + 1 intractor)*
- [ ] **A03** — **1 × Relé de Estado Sólido `SSR-25DA` o `SSR-40DA` (entrada `3–32 V DC` para `GPIO 23`, salida `24–380 V AC`) + Disipador de aluminio con pasta térmica**
- [ ] **A04** — **1 × Calefactor cerámico PTC `220 V AC` (`300 W – 500 W`)** *(o lámpara calefactora cerámica infrarroja `E27 200 W – 300 W` con portalámpara de porcelana)*  
  *(Nota: si prefieres **no usar 220 V AC** en el calefactor, cambia A03+A04 por **1 × Calefactor PTC `12 V DC / 100–120 W`** conectado al segundo módulo `XY-MOS`)*
- [ ] **A05** — **1 × Módulo de Relés de `2` o `4` canales (`5 V DC`, con optoacoplador, disparo `Active-LOW` para `GPIO 18` y `GPIO 26`)**
- [ ] **A06** — **1 × Módulo humidificador / nebulizador ultrasónico `5 V DC` (USB) o `24 V DC` con su fuente** (`GPIO 18`)
- [ ] **A07** — **1 × Bomba de agua de diafragma `12 V DC` (`R385`, `1,5–2 L/min`, `0,5–1,2 A`)** (`GPIO 26`)

---

## Bloque 3. Fuentes de Energía, Componentes Pasivos y Protección Eléctrica

- [ ] **P01** — **1 × Fuente conmutada (*Switching*) `12 V DC / 10 A (120 W)`** *(o `12 V / 20 A` si eliges calefactor de `12 V DC`)*
- [ ] **P02** — **2 × Convertidor DC-DC Step-Down (Buck) `LM2596` o `MP1584EN`** *(para bajar de `12 V` a `5,00 V` hacia el ESP32 y relés)*
- [ ] **P03** — **Pack de resistencias `1/4 W`:**
  - **5 × `4,7 kΩ`** *(pull-up obligatorio entre `GPIO 4` y `3.3V` para `DS18B20`)*
  - **5 × `10 kΩ`** *(pull-up externo obligatorio entre `GPIO 35` y `3.3V` para el flotador, ya que `GPIO 35` no tiene pull-up interno)*
- [ ] **P04** — **10 × Diodos `1N4007` + 5 × Diodos Schottky `1N5819`** *(protección flyback en paralelo a ventiladores y bomba)*
- [ ] **P05** — **1 × Interruptor Termomagnético bipolar `C6` o `C10` (`220 V AC`) + 1 × Disyuntor Diferencial `25 A / 30 mA` + 15 cm de riel DIN** *(protección NB 777)*
- [ ] **P06** — **3 × Portafusibles en línea o chasis + fusibles de vidrio (`2 A` y `5 A`)**
- [ ] **P07** — **1 × Caja estanca eléctrica `IP65` (`250 × 200 × 130 mm` aprox.) + 6 × Prensaestopas (`PG7` / `PG9`)**

---

## Bloque 4. Visión Artificial y Calibración Metrológica

- [ ] **V01** — **1 × Cámara Web USB `1080p` con enfoque automático o manual (`Logitech C920 / C922` o cámara USB UVC `5 MP` con cable de extensión USB de `2–3 m`)**
- [ ] **V02** — *(Opcional)* **1 × `ESP32-CAM` (`OV2640`) o `ESP32-S3-CAM` (`OV5640`) + adaptador USB `ESP32-CAM-MB`** *(solo si deseas mostrar un nodo de cámara Wi-Fi adicional)*
- [ ] **V03** — **1 × Paquete de trampas cromáticas adhesivas amarillas (`15 × 20 cm`, `10–20` unidades)**
- [ ] **V04** — **1 × Lámpara / barra LED blanco neutro (`5000 K – 6500 K`, `10–15 W`) + brazo o trípode pequeño para la cámara**
- [ ] **M01** — **1 × Termohigrómetro digital de referencia (`UNI-T UT333` o `HTC-2` con sonda externa)** *(para calibrar el `SHT31` y `DS18B20` en el ensayo `E1`)*

---

## Bloque 5. Cableado, Riego y Estructura del Mini-Invernadero

- [ ] **E01** — **Cables y conectores:** `5 m` cable mellizo o encauchetado `2×16 AWG` (`220 V`), `5 m` cable rojo/negro `18 AWG` (`12 V`), `10 m` cable `22 AWG` o UTP flexible (sensores), `1` juego de cables Dupont (`M-M`, `M-H`, `H-H`), `2` regletas de borneras de tornillo (`12` polos), tubo termocontraíble y cinta aislante
- [ ] **E02** — **Kit de riego para macetas:** `5 m` de manguera de micro-riego (`4/7 mm` o `6×8 mm`), `8–12` goteros regulables con estaca, `10` conectores en `T` y `1` bidón/balde con tapa de `20 L`
- [ ] **E03** — **Mini-invernadero a escala (`~1,0 × 1,5 × 1,5 m`):** tubos PVC de `3/4"` (o listones de madera/perfil metálico), codos/tes, plástico **agrofilm UV (`150–200 micrones`)**, `6 a 12` macetas (`10–15 L`), sustrato agrícola y tubérculo-semilla de papa (*Waycha* / *Desirée*)
