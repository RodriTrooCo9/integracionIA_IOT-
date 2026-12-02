# Alcance de los diagramas del repositorio

Los archivos de este directorio documentan diseño y simulación. No acreditan montaje, inventario, calibración ni resultados. El ensayo vigente compara manejo manual y PID con referencia común fija por bloque, con IA observacional y salidas ocultas al operador hasta terminar todos los bloques. El ajuste supervisor de consignas queda fuera de la comparación.

| Archivo | Alcance y límite |
| --- | --- |
| `DIAisoflow.json` y `DIAisoflow.isoflow` | Arquitectura conceptual histórica. Incluye alternativas, trampas y un lazo supervisor que no forman parte de la comparación vigente. Streamlit, Colab y Drive no acreditan servicios desplegados. La interfaz inspeccionada utiliza Django; YOLO26n es la selección prevista y la configuración de pesos heredada corresponde a YOLO11n. |
| `circuito_esp32_invernadero.json` | Especificación propuesta para un nodo. Magnitudes, cantidades y parámetros deben contrastarse con el montaje. La sonda capacitiva aporta un índice relativo antes de calibración específica y el BH1750 mide lux. La presencia de una bomba en el esquema no significa que el firmware la gobierne: su salida permanece apagada. |
| `diagrama_conexiones_hardware.md` | Conexiones propuestas de un nodo, sin acreditar dos módulos ni instalación física. Sus opciones de potencia y cableado no constituyen un montaje inspeccionado. |
| `wokwi_diagram.json` y `../firmware/wokwi/diagram.json` | Copias iguales de una simulación parcial: ESP32, DS18B20, potenciómetro, luces y relé. Las luces sustituyen cargas y el potenciómetro no valida una sonda de suelo. No incluye una representación física completa de todos los sensores propuestos. |

Para interpretar las funciones actuales y las pendientes, consultar el [estado de investigación y evidencia](../docs/estado_investigacion_y_evidencia.md). Los esquemas del Word revisado representan el lazo térmico y la rama observacional previstos para el ensayo; no son resultados de implementación.
