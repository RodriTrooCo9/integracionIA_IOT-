# Mapa de pines (generado desde `config_invernadero.h`)

| Define | GPIO | Comentario del firmware |
|---|---|---|
| `PIN_I2C_SDA` | 21 | Bus I2C para SHT31 y BH1750 |
| `PIN_I2C_SCL` | 22 | Bus I2C para SHT31 y BH1750 |
| `PIN_ONEWIRE_DS18B20` | 4 | Bus OneWire para DS18B20 (Temperatura suelo) |
| `PIN_ADC_SUELO` | 34 | Entrada analógica ADC1_CH6 (Humedad suelo) |
| `PIN_DIGITAL_FLOTADOR` | 35 | Entrada digital con pull-up externa (Nivel agua) |
| `PIN_SSR_CALEFACTOR` | 23 | Salida digital SSR 220V (PWM proporcional a tiempo) |
| `PIN_PWM_EXTRACTOR` | 19 | Salida PWM 25 kHz hacia Gate de MOSFET 12V |
| `PIN_RELE_HUMIDIF` | 18 | Canal 1 módulo relé (Active-LOW) |
| `PIN_RELE_BOMBA` | 26 | Canal 2 módulo relé (Active-LOW) |
| `PIN_LED_ESTADO` | 2 | LED onboard para diagnóstico y heartbeat |
