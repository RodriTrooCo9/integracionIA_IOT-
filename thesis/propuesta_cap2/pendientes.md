# Lista de Datos Faltantes y Decisiones Pendientes (`[DATO FALTANTE]`)

Consolidado tras la auditoría del borrador Word (`TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx`), la Guía Institucional USB (`guia-orientadora-talleres-grado-paneles 2-26.pdf`), `/tesis/*.md` y el código real en `/home/rodrigo/Desktop/IOTtesis/`.

---

## 1. Decisiones Institucionales y de Modalidad (USB)

1. **`[DATO FALTANTE: Modalidad oficial del trabajo de grado]`**  
   - La portada del `.docx` dice `TESIS / TESIS DE GRADO`, pero el contenido (diseñar, desarrollar y evaluar un prototipo tecnológico) corresponde en la Guía PDF (Cuadro 4, pág. 4) a **Proyecto de grado**. Confirmar con el docente guía cuál es la modalidad inscrita en la carrera de Ingeniería de Sistemas (USB).
2. **`[DATO FALTANTE: Título académico exacto del Docente Guía]`**  
   - En la portada del `.docx` figura `Lic. / Ing. Freddy Cosme Garnica Carrasco`. Confirmar si es `Lic.` o `Ing.` (o `M.Sc.` / `Dr.`).
3. **`[DATO FALTANTE: Criterio oficial de formato (APA 7 vs. Guía USB)]`**  
   - Confirmar si las tablas se titularán **`Tabla`** (APA 7, como en el `.docx`) o **`Cuadro`** (como en la Guía PDF USB), y confirmar el interlineado oficial (`2.0` como Cap. I o `1.5` como Cap. II del `.docx`) y alineación (`izquierda` APA 7 vs. `justificado`).
4. **`[DATO FALTANTE: Reubicación de Antecedentes y estructura oficial Cap. II]`**  
   - Decidir si se mueven los `Antecedentes` (`2.1`) desde el Capítulo I al Capítulo II (`2.1.1` y `2.1.2`) y se adopta la numeración exacta de la Guía PDF (`2.1`, `2.2`, `2.3`, incluyendo `2.3.2 Contexto institucional y marco legal`).
5. **`[DATO FALTANTE: Comentarios o correcciones del docente guía]`**  
   - El `.docx` auditado no contiene comentarios ni revisiones del docente guía (`word/comments.xml` solo tiene 1 nota del autor). Si existen observaciones verbales o en otro documento/correo, deben adjuntarse antes de la entrega al primer panel.

---

## 2. Decisiones Técnicas de Coherencia (Borrador `.docx` vs. Código Real)

6. **`[DATO FALTANTE: Especificación oficial de arquitectura de software]`**  
   - Decidir si el Capítulo II se alinea al **código real implementado** (`Mosquitto + Telegraf + InfluxDB v2 + Grafana + FastAPI + Django + SQLite WAL + Telegram Bot`) o si se mantiene la mención del borrador `.docx` (`Node-RED`, `PostgreSQL/TimescaleDB`, `Angular`).
7. **`[DATO FALTANTE: Especificación oficial de sensores, actuadores y lazos PID]`**  
   - Decidir si el Capítulo II describe el **hardware y firmware real** (`SHT31 + BH1750 + DS18B20 + capacitivo v1.2 + flotador`; PID único *split-range* 10 Hz sobre **Calefactor SSR 220V + Extractor PWM 12V**, más relés de humidificador/bomba y lazo supervisor en cascada `worker.py`) o el esquema del `.docx` (`SHT31/DHT22`, dos lazos PID desacoplados con micro-nebulización `AirWet`).
8. **`[DATO FALTANTE: Delimitación oficial de plagas/enfermedades objetivo]`**  
   - El `.docx` delimita a **Tizón tardío (*Phytophthora infestans*)** y **Mosca blanca (*Bemisia tabaci*)**; el código `vision_service.py` define 6 clases (`tizon_tardio`, `tizon_temprano`, `hoja_sana`, `mosca_minadora`, `pulgon`, `polilla_papa` — **sin `mosca_blanca`**), y los pesos reales entrenados en Colab solo cubren **patologías foliares** (`PlantVillage` y `PlantDoc`). Definir qué lista de clases es la oficial para la tesis.
9. **`[DATO FALTANTE: Inclusión de fusión multimodal XGBoost + SHAP y Optuna]`**  
   - Confirmar si el Capítulo II debe fundamentar formalmente el **lazo supervisor en cascada (`XGBoost` calibrado + `SHAP`)** y la **optimización bayesiana (`Optuna` TPE)** ya implementados en `server/app/worker.py` y `scripts/`.
10. **`[DATO FALTANTE: Medición de consumo hídrico / caudalímetro]`**  
    - El `.docx` exige un `Fluxómetro caudalímetro digital` para medir $\text{L/m}^2/\text{semana}$, pero el firmware `ESP32` no tiene ningún sensor de flujo implementado. Definir si se añadirá hardware/código de caudalímetro o se retirará/redefinirá ese indicador.
11. **`[DATO FALTANTE: Errata YOLOv8 vs. YOLO26 en Tabla 1 y citas faltantes]`**  
    - Corregir `YOLOv8` → `YOLO26` en Tabla 1 del Cap. I, eliminar la sección duplicada `BIOGRAFÍAS` e incorporar las 9 citas usadas en texto que faltan en `2.14.1`.

---

## 3. Datos Físicos, Agronómicos y de Campo Pendientes (Confirmados con `/tesis/pendientes.md`)

12. **`[DATO FALTANTE: Ubicación exacta, coordenadas y dimensiones del módulo experimental en La Paz]`**  
    - Dirección/zona exacta, altitud medida (m s. n. m.), dimensiones ($L \times A \times H$), volumen de control $V_g$ y material de cubierta del invernadero a escala.
13. **`[DATO FALTANTE: Variedad específica de papa y diseño físico de bloques]`**  
    - Cultivar de *Solanum tuberosum* empleado (p. ej., Waycha, Sani Imilla, Huayro), tipo de sustrato, densidad aparente $\rho_b$ y número de plantas/réplicas.
14. **`[DATO FALTANTE: Evidencias físicas de laboratorio y campo]`**  
    - Curva empírica de calibración gravimétrica (estufa 105 °C), contraste de SHT31/DS18B20 contra patrón certificado, respuesta al escalón física real (para sustituir los datos simulados FOPDT), dataset propio anotado en La Paz y fotografías reales del prototipo armado.


---

## 4. Fuentes y citas revisadas el 1 de diciembre de 2026

Ver [informe de verificación](verificacion_fuentes.md) y [referencias](referencias_cap2.md). Encontrar un registro no equivale a validar el contenido completo.

15. **Publicaciones institucionales exactas aún POR CONFIRMAR.** CIPCA (2022), INIAF (2023), Ministerio de Desarrollo Productivo y Economía Plural (2022), MDRyT/OAP (2023) y SENASAG (2022): no se recuperaron los títulos exactos. Las alternativas encontradas se registran como obras diferentes, sin completar sus datos por inferencia. No usarlas para respaldar afirmaciones hasta recuperar documento y pasaje. Se retiraron sus atribuciones del cuerpo y los umbrales numéricos de polilla sin respaldo.
16. **Registros universitarios identificados, con límites abiertos.**
    - Aguilar Polit: corregido a UISEK 5442; el 5412 es ajeno al tema. Pendientes: grado específico (registro/portada discrepan), documento completo y datos para recalcular 32,7 %. El resumen disponible declara que no obtuvo tubérculos en aeroponía.
    - Cruz Huanca: UMSS 34974; registro y resumen confirmados. PDF restringido; no hay páginas ni métricas cotejadas, ni ausencia de PID/IA acreditada.
    - Mamani Rivas: UMSS 25048; resumen confirma PID/SIMATIC S7, sin comprobar costos. PDF restringido; grado y año de portada pendientes. La fecha de registro no se convierte en fecha de elaboración.
    - Perez Rojas y Cortes: La Salle, handle 20.500.14625/25016; año **2007** y PDF completo cotejados. Corregido 2018. Solo respalda simulación P/PI/PID, no ensayo físico ni superioridad numérica no reportada.
    - Donaire Eguívar y Garcia: artículo/PDF recuperados; páginas **564–577**, corregidas las 501–518 heredadas. Antecedente de campo en Colomi, no validación del invernadero de tesis.
17. **Pendientes relacionados y correcciones trasladadas.**
    - INE: referencia genérica sustituida por dos cuadros específicos (s. f.-a, s. f.-b), con años agrícolas preliminares, celdas, enlaces y SHA-256. Ya no se usan intervalos de cifras de reportes incompatibles.
    - Mac: autores confirmados y número de artículo corregido a **23887**.
    - Li, Chen: 90,3 % corresponde a **Precision** en tabla 5 del PDF; la terminología discrepante del resumen web queda documentada.
    - NISTIR 8228: final de **2019**, con autores personales; citas actualizadas a **Boeckl et al. (2019)**.
    - Arias Barragán: año 2025 cotejado; Wardihani: páginas 38–43; Wilches Ortiz: título e iniciales corregidos. Las secciones parciales se sincronizan para evitar reintroducir las versiones anteriores.
    - **ROHM: ENLACE PRIMARIO POR CONFIRMAR.** La página que se consideraba reparación devuelve 404. No se presenta como reparada ni se reemplaza por una URL inferida.
    - **Ziegler y Nichols: COTEJO PRIMARIO PENDIENTE.** La referencia está incluida, pero Crossref respondió 429; no se certifican DOI ni paginación en esta consulta.
    - **Umbrales agronómicos:** esta revisión no valida todos los valores de Tabla 3 ni el 5 % como UDE. Precisar fuente, especie/cultivar, comparador y contexto antes de usarlos operativamente.

Los pendientes de los apartados 1–3 siguen abiertos salvo decisión documentada. Su presencia no cambia la modalidad de tesis de investigación indicada por el autor.
