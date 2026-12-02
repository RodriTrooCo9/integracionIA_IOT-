# Esquema y conexiones del prototipo ESP32

Estado: diseño de integración basado en `firmware/esp32_control/include/config_invernadero.h`, pendiente de montaje y verificación eléctrica. Las unidades, corrientes, modelos de las cargas y disponibilidad de componentes reales todavía no se han confirmado. No se han realizado ensayos físicos de este esquema. Véase el inventario y la conciliación de versiones en [hardware del prototipo](../docs/hardware_prototipo_iot_pid_ia_papa.md).

```mermaid
flowchart LR
    SRC["Fuente DC protegida<br/>tensión y corriente por definir"] --> F1["Fusible de cada rama"]
    F1 --> B["Convertidor DC-DC a 5 V<br/>o USB durante banco"]
    B --> E["ESP32 DevKit<br/>lógica a 3,3 V"]
    E -- "GPIO21 SDA / GPIO22 SCL<br/>pull-up a 3,3 V" --> I2C["SHT31 y BH1750"]
    E -- "GPIO4 + pull-up 4,7 kΩ a 3,3 V" --> DS["DS18B20"]
    E -- "GPIO34 ADC1" --> SOIL["Sensor capacitivo de sustrato<br/>salida verificada ≤ 3,3 V"]
    E -- "GPIO35 + pull-up externo a 3,3 V" --> FLOAT["Flotador a GND<br/>cerrado indica agua"]
    E -- "GPIO19 PWM" --> MOS["Driver MOSFET lógico<br/>pull-down de puerta"]
    F1 --> FAN["Extractor DC"]
    MOS --> FAN
    E -- "GPIO23, activo alto" --> HEAT["Etapa de calentador adecuada a la carga"]
    E -- "GPIO18, activo bajo" --> HUM["Interfaz de relé compatible 3,3 V<br/>humidificador"]
    E -- "GPIO26, activo bajo" --> PUMP["Interfaz de relé compatible 3,3 V<br/>bomba"]
    F1 --> HUM
    F1 --> PUMP
    CAM["Cámara USB o de red<br/>modelo por confirmar"] --> SERVER["Servidor de captura e inferencia"]
    E -- "WiFi / MQTT" --> SERVER
```

Las masas de las ramas de control DC deben compartir referencia cuando lo exija su interfaz. La cámara es un periférico del servidor, su conexión y captura están pendientes de integración. El esquema indica señales funcionales y no sustituye un diagrama de cableado con los terminales y especificaciones de los componentes comprados.

| Conexión | Terminal ESP32 | Conexionado y requisito | Estado de control |
|---|---|---|---|
| SHT31, BH1750 | GPIO21 SDA, GPIO22 SCL | Bus I²C con alimentación y resistencias pull-up a 3,3 V. Comprobar que los módulos no incorporen pull-up a 5 V. | Lectura prevista por firmware de ambos. SHT31 es requerido para habilitar control. |
| DS18B20 | GPIO4 | Datos con pull-up de 4,7 kΩ a 3,3 V y alimentación externa a 3,3 V. | Lectura prevista. Verificar la sonda y su conexión. |
| Sensor capacitivo v1.2 | GPIO34 ADC1_CH6 | Alimentar conforme a la unidad elegida; medir la salida en todo el rango y limitarla al rango admisible del ADC. Compartir GND. | Lectura relativa de 0–100 con extremos provisionales. No se ha calibrado % VWC. |
| Flotador | GPIO35 entrada | Resistencia externa pull-up, p. ej. 10 kΩ a 3,3 V; contacto entre GPIO35 y GND. Contacto cerrado corresponde a agua disponible. GPIO35 carece de pull-up interno. | Enclavamiento del humidificador; comprobar polaridad mecánica. |
| Calefactor | GPIO23 | Activo alto; conectar únicamente a una interfaz cuyo umbral de entrada se alcance con 3,3 V y cuya salida corresponda a la tensión, corriente y naturaleza AC/DC de la carga. | PWM lento por ventana. La carga real y su driver están pendientes. |
| Extractor DC | GPIO19 | PWM por MOSFET de nivel lógico especificado a Vgs=3,3 V, resistencia de puerta y pull-down puerta-fuente; dimensionar transistor, disipación, protección y cableado para la carga. Comprobar compatibilidad con PWM de 25 kHz del ventilador elegido. | PID térmico y extracción adicional por humedad. |
| Humidificador | GPIO18 | Salida activa baja; interfaz de relé de entrada compatible con 3,3 V y alimentación especificada para la carga. Añadir protección adecuada si la carga es inductiva. | Histéresis y enclavamiento por flotador y extracción. |
| Bomba | GPIO26 | Salida activa baja; driver/relé dimensionado para corriente de arranque y régimen, con protección de la bobina o motor apropiada. | Permanece apagada en el firmware actual; el control de riego está pendiente. |
| LED de diagnóstico | GPIO2 | LED de placa o circuito compatible; GPIO2 es un pin de configuración de arranque. Evitar cargas externas que alteren su estado de boot. | Diagnóstico. |

## Alimentación y etapas de potencia

- Usar una única fuente a la tensión indicada por cada carga o fuentes separadas adecuadas. Verificar compatibilidad de masa y aislamiento antes de unir circuitos. La entrada USB y la entrada de 5 V de la placa no deben conectarse simultáneamente sin confirmar el esquema de la placa utilizada.
- Calcular la corriente de cada rama a partir de la placa de cada carga y del pico de arranque medido. Dimensionar fusibles, conductores, fuente y convertidor con margen compatible con esas corrientes y su disipación. No existe aún una suma de carga medible ni un valor de fuente confirmado.
- El IRF520 del inventario histórico no debe darse por apto a 3,3 V sin datos de resistencia de conducción a ese Vgs. Seleccionar un MOSFET con RDS(on) especificado para la tensión de puerta disponible y corriente real. Verificar disipación y temperatura.
- Un SSR de salida AC no conmuta correctamente por defecto una carga DC. Elegir etapa AC o DC según la placa del calefactor y verificar tensión mínima de activación y corriente. Para las primeras comprobaciones usar LED con resistencia o carga DC limitada.
- Los relés activos en bajo requieren interfaz con estado inactivo definido durante el arranque, apagado y pérdida de alimentación del ESP32, además de comprobar que 3,3 V produzca niveles válidos. El GPIO en alta impedancia antes del programa no garantiza por sí mismo el estado de la carga. Verificar el circuito con alimentación y cargas de banco desconectadas antes de su uso.
- Instalar protección para cargas inductivas y diodos en polaridad correcta, seleccionados para corriente y energía reales. La resistencia de entrada de un módulo comercial, aislamiento, fuga y necesidad de diodo dependen de su circuito; inspeccionar la hoja de datos concreta.

## Secuencia de montaje y comprobación de banco

1. Registrar fecha, operador, versiones del firmware, modelos, números de serie, tensión nominal, corriente nominal y disponibilidad física; fotografiar componentes antes del montaje. Definir fuente, carga e instrumento con su rango y calibración.
2. Con todo desenergizado comprobar continuidad de alimentación y masa, ausencia de cortocircuitos, polaridad, resistencias, estado de flotador y aislamiento. Comprobar pull-up a 3,3 V en I²C y entradas.
3. Alimentar exclusivamente el ESP32 y sensores con fuente limitada en corriente. Medir rieles y GPIO34 en seco y húmedo. Verificar lectura del SHT31, DS18B20 y BH1750. Comparar temperatura y HR con termohigrómetro de referencia y conservar datos crudos y sus marcas de tiempo.
4. Sustituir actuadores por indicadores LED y resistencias compatibles. Medir GPIO23, GPIO19, GPIO18 y GPIO26 durante encendido, reset, desconexión del SHT31 y reconexión. Comprobar que el circuito externo mantenga las cargas desactivadas antes de que el programa configure las salidas. Registrar trazas, niveles y duración de cualquier impulso.
5. Con cargas DC de banco y protección por rama, comprobar calefacción y extracción de forma independiente, incluyendo saturación, cambio de consigna, umbral por temperatura, histéresis de humedad, extracción simultánea, apertura del flotador y estado de bomba. Medir corriente de arranque y régimen con instrumento adecuado.
6. Desconectar red y broker durante el funcionamiento local y restablecerlos. Registrar lecturas, referencias solicitadas y confirmadas y salidas observadas; comprobar el estado tras reiniciar el ESP32. La confirmación de publicación al broker no acredita por sí sola aplicación física.
7. Calibrar el sensor de sustrato por muestras y gravimetría, con masa húmeda y seca, volumen conocido del sustrato y registros ADC. Ajustar y validar en muestras independientes antes de expresar % VWC. Hasta entonces usar porcentaje relativo.
8. Tras identificar las cargas definitivas y documentar los resultados de banco, instalar el módulo físico y repetir los ensayos con el sistema desconectable y las protecciones seleccionadas. Los detalles de tensión de red, aislamiento y gabinete requieren revisión y ejecución competente.

## Registro previsto de comprobaciones

Los ensayos siguientes están pendientes de ejecución física. Instrumentos, precisión, carga y límites deben anotarse en cada ficha antes de comenzar.

| ID | Variable e instrumento | Procedimiento | Criterio de aceptación | Evidencia esperada |
|---|---|---|---|---|
| BAN-01 | Continuidad y resistencia, multímetro | Con fuentes desconectadas, medir polaridad, continuidad y cortocircuitos de cada rama. | El cableado coincide con la tabla; ausencia de cortocircuito entre alimentación y GND. | Croquis anotado y lecturas. |
| BAN-02 | Tensión y corriente, multímetro y fuente limitada | Alimentar ESP32 y sensores sin actuadores; medir rieles, GPIO34 y corriente. | Señales dentro de los límites de las piezas concretas y ausencia de disparo de la limitación de corriente. | Registro de tensiones y corriente, modelos y límites aplicados. |
| BAN-03 | T y HR, termohigrómetro de referencia | Registrar lecturas simultáneas del SHT31 y del patrón en varios puntos estables. | Diferencias dentro de la tolerancia acordada con el asesor antes del ensayo. | Serie cruda, instrumento, incertidumbre, comparación y conclusión. |
| BAN-04 | Nivel de salida, multímetro u osciloscopio y LED de prueba | Observar las cuatro salidas al energizar, reiniciar y fallar el SHT31. | Las etapas externas mantienen las cargas en reposo durante el arranque y tras fallo del sensor. | Trazas o video con tiempos y conexión. |
| BAN-05 | PWM y corriente, osciloscopio y amperímetro | Aplicar consignas y perturbaciones con cargas DC de banco; abrir el flotador. | Extracción y calefacción siguen sus órdenes; humidificador se apaga al abrir el flotador; bomba permanece apagada. | Series de consignas, salidas, corriente y estado del flotador. |
| BAN-06 | ADC y % VWC, balanza, recipiente y estufa | Preparar muestras con diferentes humedades, medir ADC, masa húmeda, masa seca y volumen; validar la curva con muestras independientes. | Curva y error de validación documentados contra criterio fijado previamente. | Tabla cruda, modelo de calibración y resultados de validación. |
| BAN-07 | Estado y secuencia de mensajes, monitor MQTT y registro de salida | Interrumpir red y broker, restablecerlos y reiniciar el nodo bajo carga de prueba. | Control local y estado observado coinciden con lo definido para cada fallo; una orden solo se considera aplicada cuando existe confirmación del nodo. | Cronología MQTT, registro local y observación de salida. |
| BAN-08 | Imagen, clase y tiempo, cámara e historial del servidor | Capturar y enviar imágenes de referencia etiquetadas, con el modelo y versión registrados. | Detectar y registrar clases configuradas con evidencia de inferencia real y alerta si se cumple su regla; criterios mAP/F1 y latencia según tesis se evalúan con conjunto independiente. | Imágenes originales, etiquetas, pesos, inferencia, marcas de tiempo y alerta. |

## Fuentes técnicas

- [Espressif, guía de GPIO ESP32](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/peripherals/gpio.html), GPIO34–39 solo entrada y sin pull-up/pull-down por software.
- [Espressif, guía de diseño ESP32](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/schematic-checklist.html), pines de configuración de arranque.
- [Sensirion, ficha SHT3x-DIS](https://sensirion.com/media/documents/213E6A3B/63A5A569/Datasheet_SHT3x_DIS.pdf), alimentación del sensor. La placa comercial puede incorporar componentes adicionales.
