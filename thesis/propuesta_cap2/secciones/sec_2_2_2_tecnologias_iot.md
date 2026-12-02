### 2.2.2 Fundamentos tecnológicos

El desarrollo de un sistema ciberfísico para agricultura protegida exige integrar de manera coherente hardware embebido, transductores, etapas de potencia, protocolos de comunicación y plataformas de procesamiento. La fundamentación tecnológica del prototipo se organiza bajo estándares internacionales de arquitectura para el Internet de las Cosas (IoT) y metodologías de ingeniería de sistemas mecatrónicos.

#### Arquitectura IoT por capas y enfoque ciberfísico

Según la recomendación **ITU-T Y.4000** (antes Y.2060), un sistema IoT se estructura en cuatro capas —dispositivo, red, soporte de servicios/aplicaciones y aplicación— con capacidades transversales de gestión y seguridad (Atzori et al., 2010; International Telecommunication Union [ITU], 2012). En convergencia, la norma **ISO/IEC 30141** establece una arquitectura de referencia basada en dominios (entidad física, sensado y control, acceso e intercambio de recursos, servicios IoT, aplicaciones y usuarios) orientada a la interoperabilidad y confiabilidad (ISO/IEC, 2018). Bajo este marco, el prototipo se articula en cuatro niveles operativos:

1. **Capa de percepción:** agrupa los sensores microclimáticos y edáficos junto con los actuadores térmicos, hídricos y de ventilación que interactúan con el invernadero.
2. **Capa de red y transporte:** comprende el enlace inalámbrico IEEE 802.11 b/g/n (Wi-Fi 2,4 GHz) y el protocolo MQTT sobre TCP/IP para el transporte desacoplado de telemetría y consignas.
3. **Capa de procesamiento y *middleware*:** integra el *broker* de mensajería, la recolección y almacenamiento de series temporales, la persistencia relacional y los servicios de inferencia y control supervisor.
4. **Capa de aplicación:** materializa la interacción mediante tableros analíticos, una aplicación web de gestión y alertas en mensajería instantánea.

El acoplamiento entre dominios físicos y digitales sigue la directriz **VDI/VDE 2206** (2021) para sistemas ciberfísicos, cuyo Modelo en V vincula la descomposición interdisciplinaria de requisitos (electrónica, mecánica/hidráulica y software) con la integración y verificación progresiva mediante puntos de control.

#### Unidad de procesamiento embebido

El nodo de campo se basa en el microcontrolador **ESP32** (arquitectura Tensilica Xtensa® LX6 de doble núcleo de 32 bits, hasta 240 MHz, 520 KB de SRAM interna y Wi-Fi IEEE 802.11 b/g/n integrado) (Espressif Systems, 2023). Esta plataforma permite ejecutar simultáneamente tareas determinísticas de control y comunicaciones asíncronas sin módulos externos de red. Sus periféricos cubren directamente las necesidades del prototipo: un conversor analógico-digital (**SAR ADC**) de 12 bits para humedad del suelo; el controlador **LEDC PWM** de hasta 16 canales independientes por hardware para modular ventilación sin sobrecarga de CPU; buses $\text{I}^2\text{C}$ y GPIO; y un temporizador de vigilancia (**Watchdog Timer**, WDT) de 10 s que reinicia el nodo ante bloqueos del firmware.

#### Principios de funcionamiento de sensores y actuadores

La instrumentación combina transductores digitales calibrados de fábrica con sensores analógicos y discretos aptos para ambientes húmedos (**Tabla 1**).

**Tabla 1**  
*Especificaciones técnicas de los sensores implementados en el nodo de campo*

| Sensor | Variable medida | Principio físico | Interfaz / Dirección | Rango y exactitud nominal |
| :--- | :--- | :--- | :--- | :--- |
| **Sensirion SHT31** | Temperatura y humedad relativa del aire | CMOSens® (polímero capacitivo + *bandgap*) | $\text{I}^2\text{C}$ (`0x44`, hasta 1 MHz) | $-40\text{ a }+125\,^\circ\text{C}$ ($\pm 0{,}2\,^\circ\text{C}$ en $0\text{–}90\,^\circ\text{C}$); $0\text{–}100\,\%\text{ HR}$ ($\pm 2\,\%\text{ HR}$) |
| **Rohm BH1750FVI** | Iluminancia ambiental | Fotodiodo de silicio $V(\lambda)$ + ADC 16 bits | $\text{I}^2\text{C}$ (`0x23`) | $1\text{–}65.535\text{ lx}$ (extensible $0{,}11\text{–}100.000\text{ lx}$); variación $\pm 20\,\%$ |
| **DS18B20** | Temperatura del suelo (sonda impermeable) | Termómetro digital de unión semiconductora | OneWire (1 hilo) | $-55\text{ a }+125\,^\circ\text{C}$ ($\pm 0{,}5\,^\circ\text{C}$ en $-10\text{ a }+85\,^\circ\text{C}$); 9–12 bits |
| **Capacitivo v1.2** | Humedad volumétrica del suelo | Capacitancia dieléctrica ($\varepsilon_r$) + oscilador NE555/TL555C | Analógica (`GPIO 34`) | Salida inversa (~1,0–3,0 V según sustrato); requiere calibración |
| **Flotador magnético** | Nivel mínimo de agua | Interruptor de láminas (*reed switch*) + imán | Digital (`GPIO 35`) | Estado binario (protección contra marcha en seco) |

*Nota.* Datos nominales de Sensirion (2022), ROHM Semiconductor (2011) y Analog Devices (2019).

El **Sensirion SHT31** integra en un encapsulado DFN el elemento capacitivo, procesamiento analógico, memoria de calibración e interfaz $\text{I}^2\text{C}$ mediante tecnología CMOSens®, ofreciendo mayor estabilidad frente a sensores económicos como el DHT22 (Sensirion, 2022). El **Rohm BH1750FVI** emplea un fotodiodo con respuesta cercana a la curva fotópica humana y baja sensibilidad infrarroja (ROHM Semiconductor, 2011), mientras que el **DS18B20** mide temperatura edáfica vía OneWire con resolución programable de hasta 12 bits ($0{,}0625\,^\circ\text{C}$) (Analog Devices, 2019).

Para la humedad del suelo se seleccionó el **sensor capacitivo v1.2**, cuyas pistas aisladas bajo máscara antisoldante forman un condensador cuyo dieléctrico es el sustrato. Como la permitividad relativa del agua ($\varepsilon_r \approx 80$) supera ampliamente a la del aire ($\approx 1$) y minerales secos ($3\text{–}5$), el incremento hídrico eleva la capacitancia y modula un oscilador astable **NE555/TL555C**, rectificado a tensión continua para el ADC. Esto evita el flujo de corriente continua por el suelo, suprimiendo la electrólisis y corrosión electroquímica que degrada en semanas a los sensores resistivos **YL-69**, además de reducir la interferencia por salinidad. Asimismo, el **interruptor flotador magnético** impide el trabajo en seco de la bomba, y la **caudalimetría de efecto Hall** —mediante una microturbina con imán que genera pulsos proporcionales al flujo— ofrece una vía directa para cuantificar el consumo hídrico ($\text{L/m}^2/\text{semana}$).

En la etapa de potencia se diferencian tres mecanismos de actuación:

- **Calefactor PTC y SSR con cruce por cero:** el calefactor cerámico de coeficiente positivo (PTC) se autorregula térmicamente al incrementar su resistencia con la temperatura. Su alimentación AC de 220 V (`GPIO 23`) se conmuta mediante un relé de estado sólido (SSR) *zero-cross*, que dispara únicamente en el cruce por cero de la onda senoidal para suprimir interferencia electromagnética, operando por modulación temporal lenta (ventana de 2.000 ms).
- **Extractor axial DC 12 V y MOSFET canal N (IRLZ44N):** el MOSFET de nivel lógico **IRLZ44N** ($V_{DSS} = 55\,\text{V}$, $I_D = 47\,\text{A}$ a $25\,^\circ\text{C}$, $R_{DS(\text{on})} \le 22\,\text{m}\Omega$ a $10\,\text{V}$ y $\approx 28\,\text{m}\Omega$ a $5\,\text{V}$) (Infineon Technologies, 2014) regula la velocidad del extractor mediante **PWM a 25 kHz** (`GPIO 19`), evitando ruido audible y habilitando el control en rango partido (*split-range*) junto al calefactor.
- **Módulo de relés optoacoplados:** brinda aislamiento galvánico entre la lógica de 3,3 V y cargas ON/OFF: el **humidificador ultrasónico** (`GPIO 18`, transductor piezoeléctrico que atomiza agua en niebla fría) y la **bomba de diafragma** (`GPIO 26`, desplazamiento positivo autocebante para riego).

#### Protocolos de comunicación y plataforma de software

El intercambio de mensajes entre el ESP32 y el servidor emplea **MQTT** (**OASIS / ISO/IEC 20922**, 2016) sobre **Wi-Fi IEEE 802.11 b/g/n**. Su patrón publicar/suscribir desacopla emisores y receptores mediante un *broker*, con cabeceras desde 2 bytes y tres niveles de calidad de servicio: **QoS 0** (*at most once*, sin acuse, para telemetría continua), **QoS 1** (*at least once*, confirmado con `PUBACK`, para comandos críticos) y **QoS 2** (*exactly once*, en cuatro pasos, para transacciones sin duplicados). La **Tabla 2** contrasta MQTT frente a **CoAP** (RFC 7252) y **HTTP/REST**.

**Tabla 2**  
*Comparación técnica de protocolos de comunicación IoT*

| Criterio | MQTT (ISO/IEC 20922) | CoAP (RFC 7252) | HTTP/REST |
| :--- | :--- | :--- | :--- |
| **Transporte** | TCP | UDP | TCP |
| **Paradigma** | Publicar / Suscribir (*broker*) | Petición / Respuesta (RESTful) | Petición / Respuesta |
| **Fiabilidad** | QoS 0, 1 y 2 | Mensajes CON / NON | Garantía TCP (sin QoS propio) |
| **Sobrecarga** | Muy baja (desde 2 bytes) | Muy baja (4 bytes fijos) | Alta (cabeceras textuales) |
| **Uso en el proyecto** | **Telemetría 1 Hz y comandos** | Descartado (enfocado a 6LoWPAN) | **APIs de gestión e inferencia** |

*Nota.* Elaboración propia basada en ISO/IEC (2016) y Shelby et al. (2014).

El *broker* **Eclipse Mosquitto 2.0.18** alimenta un *pipeline* de observabilidad compuesto por **Telegraf 1.30.0** (colector suscrito a tópicos MQTT), **InfluxDB 2.7.5** (base de series temporales indexada por tiempo y etiquetas) y **Grafana 10.4.1** (visualización en tiempo real). Los servicios de aplicación se implementan con **FastAPI** (API asíncrona y trabajador de inferencia/cascada), **Django** (interfaz web administrativa) y un bot de **Telegram** para alertas tempranas. Para datos relacionales locales se utiliza **SQLite en modo WAL** (*Write-Ahead Logging*), que registra transacciones secuenciales en un archivo `-wal` con índice compartido (`-shm`), habilitando lecturas concurrentes sin bloquear al escritor único (SQLite Consortium, 2024). Frente a alternativas citadas en el borrador como Node-RED o PostgreSQL, esta selección basada en código Python y SQLite WAL reduce el consumo de memoria en contenedores locales y mantiene tipado estricto sin sobrecarga operativa.

#### Computación en el borde (*Edge*) vs. Nube y seguridad básica en IoT

Siguiendo el paradigma de **computación en el borde** (Shi et al., 2016), el filtrado digital (Hampel y EMA), los cálculos psicrométricos y el lazo PID de 10 Hz se ejecutan localmente en el ESP32. Ante una caída del Wi-Fi o del servidor, el nodo preserva sus consignas vigentes y mantiene la estabilidad térmica y las protecciones físicas sin depender de la nube, delegando al servidor únicamente la analítica histórica, la visión artificial y la supervisión en cascada.

En seguridad básica IoT (Boeckl et al., 2019), el sistema aplica cuatro controles: (a) autenticación obligatoria en Mosquitto (`allow_anonymous false`) con contraseñas cifradas mediante **PBKDF2-SHA512** (prefijo `$7$`, sal e iteraciones); (b) *tokens* de acceso para InfluxDB y la API; (c) validación de tipos y rangos físicos en FastAPI y el firmware; y (d) separación de credenciales en variables de entorno.

La articulación de la arquitectura ISO/IEC 30141, el nodo ESP32 con sensado digital y capacitivo, la etapa de potencia SSR/MOSFET y la plataforma Mosquitto–InfluxDB–FastAPI–SQLite WAL consolida una base tecnológica resiliente para la regulación microclimática PID y la detección temprana de plagas en *Solanum tuberosum*.

---

## Referencias verificadas de la sección (APA 7)

Analog Devices. (2019). *DS18B20: Programmable resolution 1-Wire digital thermometer* [Hoja de datos]. https://www.analog.com/media/en/technical-documentation/data-sheets/DS18B20.pdf

Atzori, L., Iera, A., & Morabito, G. (2010). The Internet of Things: A survey. *Computer Networks*, 54(15), 2787–2805. https://doi.org/10.1016/j.comnet.2010.05.010

Espressif Systems. (2023). *ESP32 series datasheet* (Version 4.3). https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf

Infineon Technologies. (2014). *IRLZ44N: HEXFET power MOSFET* [Hoja de datos]. https://www.infineon.com/dgdl/irlz44npbf.pdf

International Organization for Standardization & International Electrotechnical Commission. (2016). *Information technology — Message Queuing Telemetry Transport (MQTT) v3.1.1* (ISO/IEC 20922:2016). https://www.iso.org/standard/69466.html

International Organization for Standardization & International Electrotechnical Commission. (2018). *Internet of Things (IoT) — Reference Architecture* (ISO/IEC 30141:2018). https://www.iso.org/standard/65695.html

International Telecommunication Union. (2012). *Overview of the Internet of things* (Recommendation ITU-T Y.4000/Y.2060). https://www.itu.int/rec/T-REC-Y.2060-201206-I

Boeckl, K., Fagan, M., Fisher, W., Lefkovitz, N., Megas, K., Nadeau, E., Piccarreta, B., O’Rourke, D. G., & Scarfone, K. (2019). *Considerations for managing Internet of Things (IoT) cybersecurity and privacy risks* (NISTIR 8228). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.IR.8228

ROHM Semiconductor. (2011). *BH1750FVI: Digital 16bit serial output type ambient light sensor IC* [Hoja de datos]. https://www.rohm.com/products/sensors-mems/ambient-light-sensor-ics/bh1750fvi-product [ENLACE PRIMARIO POR CONFIRMAR: la página de producto devuelve 404 el 01/12/2026; no se presenta como enlace reparado.]

Sensirion. (2022). *Datasheet SHT3x-DIS: Humidity and temperature sensor* (Version 7). https://sensirion.com/media/documents/213E6A3B/63A5A569/Datasheet_SHT3x_DIS.pdf

Shelby, Z., Hartke, K., & Bormann, C. (2014). *The Constrained Application Protocol (CoAP)* (RFC 7252). Internet Engineering Task Force (IETF). https://doi.org/10.17487/RFC7252

Shi, W., Cao, J., Zhang, Q., Li, Y., & Xu, L. (2016). Edge computing: Vision and challenges. *IEEE Internet of Things Journal*, 3(5), 637–646. https://doi.org/10.1109/JIOT.2016.2579198

SQLite Consortium. (2024). *Write-Ahead Logging*. SQLite Documentation. https://www.sqlite.org/wal.html

Verein Deutscher Ingenieure & Verband der Elektrotechnik Elektronik Informationstechnik. (2021). *Development of mechatronic and cyber-physical systems* (VDI/VDE 2206:2021-11). Beuth Verlag.
