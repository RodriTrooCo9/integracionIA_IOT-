# Pendientes y `[DATO FALTANTE]` Detectados en FASE 1 (`pendientes.md`)

1. **`[DATO FALTANTE: Documento objetivo exacto del Capítulo II a auditar]`**  
   En el repositorio coexisten **tres versiones** del Capítulo II:
   - **A.** El borrador maestro original `thesis/borrador/TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx` (`P343`–`P723`, ~69 págs., con estructura `2.1`–`2.14.1`, sin Marco Legal, con `Node-RED`/`AirWet`/`YOLOv8` en Tabla 1).
   - **B.** La propuesta unificada reciente en `thesis/propuesta_cap2/TG-I_Tesis_alvaro_rodrigo_PROPUESTA_UNIFICADA.docx` (o `capitulo_02_marco_teorico_PROPUESTA.docx`, `22` págs. de cuerpo + `12` págs. de Referencias, alineada al código real y a la guía USB `2.1`–`2.3.2`, aunque con encabezados en estilo `normal` y `11` fuentes marcadas `POR CONFIRMAR`).
   - **C.** La versión en `/home/rodrigo/Desktop/IOTtesis/tesis/cap2_marco_teorico.md` (`Tesis_Capitulos_I_II_III_APA7.docx`, estructura `2.1`–`2.8`).
   Se requiere confirmar sobre cuál archivo ejecutará su dictamen el equipo revisor en las Fases 2–4 (o si se audita **B** por ser la propuesta que ya aplica la Guía USB).

2. **`[DATO FALTANTE: Nivel de exigencia de la revisión]`**  
   Confirmar si se aplica nivel **Estándar** o **Estricto (simulación de tribunal)** (marcado sin elegir en la plantilla de datos).

3. **`[DATO FALTANTE: Modalidad oficial y alcance de coherencia con Cap. III]`**  
   - En portada de `1.2.docx` figura `TESIS / TESIS DE GRADO`, mientras la Guía PDF USB (Cuadro 4, pág. 4) distingue *Tesis* vs. *Proyecto de grado* (prototipo aplicado).
   - Además, `thesis/borrador/1.2.docx` solo contiene Cap. I (`OE1`–`OE3`) y Cap. II (no tiene Cap. III–VI dentro de ese `.docx`), mientras `/tesis/` contiene Cap. I (`OE1`–`OE5`), Cap. II y Cap. III (`E1`–`E8`, `XGBoost + SHAP`, `Optuna`). Confirmar si se contrasta coherencia contra **Cap. I de `1.2.docx` + código real**, o también contra **`/tesis/cap3_diseno_metodologico.md`**.

4. **`[DATO FALTANTE: Convención de tablas y formato institucional USB]`**  
   - Confirmar si existe una **norma institucional extra** de la Universidad Salesiana de Bolivia (márgenes, papel Carta vs. A4, uso obligatorio de **`Cuadro N`** como en la Guía PDF vs. **`Tabla N`** de APA 7 presente en el `.docx`).
   - Confirmar grado académico exacto del docente guía (`Lic. / Ing. Freddy Cosme Garnica Carrasco`) y si existen **observaciones previas del docente** fuera del archivo Word (ya que `word/comments.xml` tiene `0` comentarios del docente).

5. **`[DATO FALTANTE: Datos físicos y agronómicos ausentes en el borrador]`**  
   Ubicación/coordenadas exactas del predio en La Paz, variedad específica de *Solanum tuberosum*, y confirmación sobre el uso del caudalímetro digital ($\text{L/m}^2/\text{semana}$) o del set de plagas oficial (*Bemisia tabaci* vs. `CLASES_PAPA`).

6. **`[DATO FALTANTE: Solicitud previa en cola sobre Google Slides / `infra-scripts`]`**  
   El mensaje previo del 16/11 solicitaba una presentación en Google Slides de Kubernetes/Observabilidad basada en el repositorio `infra-scripts` (nodo 306, VictoriaMetrics, Loki, Tempo, Coroot). Dicho repositorio **no existe** dentro de `/home/rodrigo/Desktop` (`find /home/rodrigo/Desktop -maxdepth 2 -iname "*infra-scripts*"` devolvió vacío). Pendiente confirmar si se deja en pausa hasta entregar la ruta o se omite para priorizar esta revisión del Cap. II.


---

## Consolidación de Fuentes y Elementos Pendientes (FASE 2–4: Agentes 2, 4 y 5)

### A. `[POSIBLE REFERENCIA FABRICADA]` en `1.2.docx` (`7` fuentes, `54` citas en texto)

7. **`[POSIBLE REFERENCIA FABRICADA: Mejía Ugalde, I. (2019)]`** (`2.14.1: P680`; `BIOGRAFÍAS: P731`; `Cap. I 2.1.2: P161–P167`; `P215`, `P361`, `P418`, `P502`, `P579`, `P586`, `Tabla 8`)  
   Conflicto institucional insoluble entre **UAQ** (`P162`, `P680`) y **CINVESTAV** (`P731`), sin registro en ninguno de los dos repositorios ni en catálogos nacionales. El hardware específico (`PIC18F4550`, `RHT03`, `SEN-DS18B20`, `P167`) y las exactitudes reportadas (`±0,2 °C`, `±2,5 % a 3,0 %` HR, `P502`) son **`[NO VERIFICABLE]`**.

8. **`[POSIBLE REFERENCIA FABRICADA: Romero Molano, C. A., & Orduz Pérez, A. F. (2026)]`** (`2.14.1: P691`; `BIOGRAFÍAS: P735`; `17` menciones en `P215–P607`, `Tabla 8`)  
   El año `2026`, la revista *Revista Colombiana de Computación*, volumen `27(1)` y páginas `45–59` son ficticios. El artículo real se publicó el **21/11/2025** en *INGENIERÍA INVESTIGA*, Vol. 8, `e1332` (`https://doi.org/10.47796/ing.v8i00.1332`) y opera en nube DigitalOcean (`ESP32 + DHT11 + Node-RED + Mosquitto + MySQL`), no como arquitectura Edge AI/PID.

9. **`[POSIBLE REFERENCIA FABRICADA: Pérez Rojas, H., & Cortés, M. d. P. (2018)]`** (`2.14.1: P688`; `BIOGRAFÍAS: P732`; `13` menciones en `P360–P594`, `Tabla 8`)  
   La revista *Ciencia e Ingeniería Neogranadina*, `28(1)`, `157–175` y el año `2018` son fabricados (confirmado en Crossref). El documento real es una **tesis de pregrado de 2007** de la Universidad de La Salle (sin enlace directo confirmado en `ciencia.lasalle.edu.co`; además sigue presente con año `2018` errado en `PROPUESTA_UNIFICADA.docx` `P294`, `P477`).

10. **`[POSIBLE REFERENCIA FABRICADA: Kushner, D., et al. (2024)]`** (`2.14.1: P674`; `7` menciones en `P353–P610`, `Tabla 8`)  
    Cita quimérica en *Letras ConCiencia TecnoLógica* N.º 23 (2024): los autores reales son **Elías Buitrago Bolívar, Jhon Alexánder Rico Franco y Sócrates Rojas Amador** (*D. Kushner* era solo una referencia citada dentro de su bibliografía) y usa `et al.` prohibido en lista APA 7.

11. **`[POSIBLE REFERENCIA FABRICADA: Huamán, J. (2017)]`** (`2.14.1: P669`; `P502`, `P503`, `P578`, `Tabla 8`)  
    Fusión quimérica de dos tesis distintas de Pirhua (Universidad de Piura): autor **J. J. Huamán Rojas (2017)** (iluminación en edificios) empalmado con título truncado de **D. A. Albújar Pacheco** (climatización HVAC *en edificaciones*).

12. **`[POSIBLE REFERENCIA FABRICADA: Yeerjiang, A., et al. (2024)]`** (`2.14.1: P705`; `P516`, `P517`, `P528`)  
    Fusión quimérica entre **A. Yeerjiang et al. (2024)** (*YOLOv1 to YOLOv10* en imagen médica, *J. AI Practice*) y el preprint arXiv de **Kotthapalli, Ravipati & Bhatia (2025)** (*YOLOv1 to YOLOv11*, `arXiv:2508.02067`).

13. **`[POSIBLE REFERENCIA FABRICADA: Gordillo-Gaitán, L. (2024)]`** (`2.14.1: P664`; `P475`, `P581`)  
    Inicial `L.`, año `2024` y `"Repositorio Institucional"` genérico ficticios. El artículo real es de **Alexander Gordillo-Gaitán, D. C. Suárez-Quintero y M. C. Castillo-Fernández (2025)** en *European Public & Social Innovation Review (EPSIR)*, Vol. 10, `https://doi.org/10.31637/epsir-2025-1374`.

---

### B. `[NO VERIFICABLE]` / `NO ENCONTRADA` y Cifras No Corroboradas en `1.2.docx`

14. **`[NO VERIFICABLE: Escuela Politécnica Nacional (EPN, 2022) — Trabajo de titulación CD 14459]`** (`2.14.1: P655`; `13` menciones en `P388–P614`, `Tabla 8`)  
    Inexistente en `bibdigital.epn.edu.ec` ni en índices web bajo el código `CD 14459` o el título citado; además atribuye autoría a la institución en lugar de persona física.

15. **`[NO VERIFICABLE: Tres citas huérfanas ilocalizables en 2.14.1 y literatura]`**  
    - **`Barreto (2022)`** (`P513`, retropropagación/SGD): sin ficha en `2.14.1` ni identificación unívoca.  
    - **`Villota (2020)`** (`P492`, modelado FOPDT en invernaderos): sin ficha en `2.14.1` e ilocalizable en Crossref/web.  
    - **`Zhao & Sheng (2025)`** (`P508`, operadores CNN): sin ficha en `2.14.1` e inexistente en 2025 (revisión cercana: Zhao et al., 2024 en *Artificial Intelligence Review*, sin Sheng).

16. **`[NO VERIFICABLE: Cifras puntuales sin respaldo en fuente primaria]`**  
    - **`P447` (`CABI BioProtection Portal, 2023`):** Atribución de pérdida de productividad de hasta `50 %` por fitovirus (`PYMV`/`PYVV`) no corroborada en el portal general de CABI.  
    - **`P584` (`Mohanty et al., 2016` / `Roa Delgado, 2022`):** Afirmación genérica de caída `"por debajo del 40 %"` en escenas reales no corresponde a una cifra unificada atribuible a dichas fuentes.  
    - **`Tabla 7` (`P525–P528`):** Latencia CPU ONNX estimada de `YOLOv5n/s` (`~75–180 ms`) sin tabla homogénea oficial única de Ultralytics e intervalos `±` de `YOLO26n/s/m` sin fuente experimental declarada.

---

### C. `[FUENTE POR CONFIRMAR]` en `1.2.docx`, Marco Legal (`2.3.2`) y `PROPUESTA_UNIFICADA.docx`

17. **`[FUENTE POR CONFIRMAR: Enlaces/repositorios, autorías y alcance real en 1.2.docx]`**  
    - **`Aguilar Polit (2025)`** (`P637`, `P724`): URL `.../5412` abre una tesis de **baterías de litio**; confirmar actualización a `https://repositorio.uisek.edu.ec/handle/123456789/5442`, inclusión de coautora/directora **Diana Belén Peralta Zurita** y aclaración explícita de que en aeroponía **no obtuvo tubérculos**.  
    - **Tesis bolivianas UMSA sin acceso público en `repositorio.umsa.bo`:** **`Flores Vargas (2020)`** (`#29`, `P660`, lechuga aeropónica — retirar su uso en `P366` para economía de papa), **`Medina Corini (2024)`** (`#48`, `P679`, registrada en SENAPI con 8 coautores, lechuga) y **`Villazante Choque (2022)`** (`#70`, `P701`, corroborada solo en cita secundaria `uagraria.edu.ec`). Confirmar si cuentan con *handle* público UMSA o sustituir por estudios bolivianos verificados de papa (`Figueredo Fernández et al., 2018`).  
    - **Fuentes sin URL directa, fecha verificable o páginas confirmadas en `1.2.docx`:** `A1 Digital (2026)` (`#1`, guías en inglés s/f), `Acuña et al. (2023)` (`#2`, URL directa PDF Producto 1), `AGROPERÚ Informa (2022)` / `Sarmiento (2023)` (`#4`), `AgroTech Campus (2024)` / `Sanhueza G. (2024)` (`#5`), `Blas Lozano et al. (2024)` (`#16`, handle UPN; estudio en tomate), `CABI BioProtection Portal (2023)` (`#18`), `FAO (2021)` (`#54`), `FAPI (2020)` (`#28`, Paraguay), `Grupo Garatu (2017)` (`#34`), `Gutiérrez (2020)` (`#35`, Chapingo PIAUIA), `Kokalj (2026)` (`#41`, Roboflow Blog), `Koppert México (2023)` (`#42`), `Medicina Buenos Aires (2018)` (`#47`, confirmar páginas en `78(5)`), `Roa Delgado (2022/2023)` (`#59`, unificar año de defensa `2022` vs. repositorio UNAD `2023`), y las huérfanas reales `IPM Decisions (2023)` (`#78`), `Sensio (2020)` (`#80`), `Smelpro (2023)` (`#81`), `UConn (2021)` (`#82`).

18. **`[FUENTE POR CONFIRMAR: Consultas normativas/legales e institucionales USB con docente guía o especialista (`04_conceptual_legal.md` §6.2)]`**  
    - **Ley N.º 2061 (Arts. 2–4) vs. Ley N.º 830 (`Disposición Transitoria Quinta`):** Confirmar con especialista jurídico el alcance exacto de vigencia transitoria de los Arts. 2–4 ante la reglamentación por decretos sectoriales (`DS 3022`, `DS 3081`, `DS 4166`, `DS 4239`) sin un único DS reglamentario general.  
    - **Normativa interna USB, seguridad eléctrica (`NB 777:2024`), homologación ATT (`Ley 164`) y privacidad (`Telegram`):** Confirmar con el docente guía si la Carrera de Ingeniería de Sistemas exige citar reglamentos internos de modalidad de graduación/ética USB, qué nivel de verificación eléctrica se requerirá en Taller II (manteniendo prohibición estricta de alegar certificación NB 777 sin ensayos físicos) y si aplicará consentimiento informado en eventual uso con productores.

19. **`[FUENTE POR CONFIRMAR: 11 fuentes pendientes trazadas en `PROPUESTA_UNIFICADA.docx` (`08_tribunal.md` P15 y `propuesta_cap2/pendientes.md`)]`**  
    - `6` informes bolivianos con URLs genéricas de portada: `CIPCA (2022)`, `INE (2023)`, `INIAF (2023)`, `MDRyT (2023)`, `MDPyEP (2022)` y `SENASAG (2022)`.  
    - `5` tesis/artículos sin *handle* directo, enlace SSL confirmado o año corregido: `Cruz Huanca (2022)` (`ddigital.umss.edu.bo`), `Mamani Rivas (2021)` (`ddigital.umss.edu.bo`), `Pérez Rojas & Cortés (2018)` (confirmar tesis real `2007` en `ciencia.lasalle.edu.co`), `Donaire Eguívar & Garcia (2006)` (*Acta Nova*/SciELO) y `Aguilar Polit (2025)` (aún conserva URL errónea `.../5412` de baterías de litio en `P416`).
