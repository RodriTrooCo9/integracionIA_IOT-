# 05 · Verificación Estricta de Fuentes Bibliográficas y Cifras Citadas (`05_verificacion_fuentes.md`)

**Agente:** AGENTE 5 – VERIFICADOR DE FUENTES (anti-alucinación, nivel ESTRICTO / simulación de tribunal)  
**Documento auditado:** `thesis/borrador/TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx` (Sección `2.14.1` `P632`–`P707`, Sección `BIOGRAFÍAS` `P723`–`P737`, y citas/cifras en Cap. I `P148`–`P215` y Cap. II `P343`–`P630` + `Tabla 1`–`Tabla 8`)  
**Fecha de auditoría:** 2026-11-18  
**Archivos de salida:**
- Reporte completo: `revision_cap2/05_verificacion_fuentes.md`
- Base tabular CSV (87 filas): `revision_cap2/tabla_referencias_verificadas.csv`

---

## 1. Alcance y Metodología de Verificación

Se ejecutó una auditoría forense de **tolerancia cero a la alucinación** sobre **87 fuentes bibliográficas**, compuestas por:
1. Las **76 entradas** de la sección `2.14.1. Referencias bibliográficas complementarias del Marco Teórico` (`P632`–`P707`; `núm. 1–76`).
2. **11 citas autor–año presentes en el cuerpo del texto que carecen de entrada en `2.14.1`** (`núm. 77–87`): `Barreto (2022)` (`P513`), `IPM Decisions (2023)` (`P438`), `Redmon et al. (2016)` (`P516`), `Sensio (2020)` (`P507`), `Smelpro (2023)` (`P459`), `Universidad de Connecticut [UConn] (2021)` (`P428`), `Villota (2020)` (`P492`), `Way & Oren (2010)` (`P376`), `Wiener (1948)` (`P361`), `Yamori et al. (2014)` (`P376`) y `Zhao & Sheng (2025)` (`P508`).

Adicionalmente, se auditaron de forma separada:
- Las **14 entradas duplicadas** en la sección residual `BIOGRAFÍAS` (`P723`–`P737`), contrastándolas línea por línea contra `2.14.1`.
- **9 códigos normativos/técnicos** y **4 menciones históricas o secundarias** citadas en el cuerpo sin ficha en `2.14.1`.
- La **coincidencia numérica** de las cifras experimentales, agronómicas y de métricas YOLO (`Tabla 7` / `Table[6]`) atribuidas a fuentes en el texto.

Cada fuente se contrastó directamente contra **Crossref REST API**, **Handle System (`doi.org`)**, **OpenAlex**, páginas OJS/DSpace institucionales, documentación oficial de **Ultralytics** y búsquedas web directas (`search_web`). Toda fuente no comprobable o con mezcla/invención de revista, autoría o datos se clasificó estrictamente como `NO ENCONTRADA` o `POSIBLE REFERENCIA FABRICADA`.

---

## 2. Resumen Cuantitativo Exacto

### 2.1. Distribución por Estado de Verificación

| Estado de verificación | En `2.14.1` (`N = 76`) | % sobre `76` | Total auditadas (`N = 87`, inc. 11 faltantes) | % sobre `87` |
| :--- | :---: | :---: | :---: | :---: |
| **`VERIFICADA`** | **30** | 39,47 % | **30** | 34,48 % |
| **`VERIFICADA CON ERRORES`** | **38** | 50,00 % | **46** *(38 + 8 faltantes reales)* | 52,87 % |
| **`NO ENCONTRADA`** | **1** | 1,32 % | **4** *(1 + 3 faltantes)* | 4,60 % |
| **`POSIBLE REFERENCIA FABRICADA`** | **7** | 9,21 % | **7** | 8,05 % |
| **TOTAL** | **76** | **100,00 %** | **87** | **100,00 %** |

> **Lectura de tribunal:** Apenas **30 de 76** entradas de `2.14.1` (**39,47 %**) —y **30 de 87** fuentes totales (**34,48 %**)— están limpias y plenamente verificadas. Las **11 fuentes graves** (`7` `POSIBLE REFERENCIA FABRICADA` + `4` `NO ENCONTRADA`) representan el **12,64 %** del universo auditado (`10,53 %` de `2.14.1`), pero acumulan **71 menciones en el cuerpo y tablas** del borrador (p. ej., `Romero Molano & Orduz Pérez 2026` citada 17 veces; `EPN 2022` 13 veces; `Pérez Rojas & Cortés 2018` 13 veces; `Mejía Ugalde 2019` 8 veces; `Kushner et al. 2024` 7 veces).

---

### 2.2. Actualidad Bibliográfica (Últimos 5–8 años: 2018–2026 vs. < 2018)

| Corte temporal | Nominal sobre `2.14.1` (`N = 76`) | Nominal sobre total (`N = 87`) | Real comprobado sobre `2.14.1` (`N = 76`)* | Real comprobado sobre total (`N = 87`)* | Real entre fuentes válidas (`N = 76` `V+VCE`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Últimos 8 años (`2018–2026`)** | 51 / 76 (**67,11 %**) | 58 / 87 (**66,67 %**) | **44 / 76 (57,89 %)** | **48 / 87 (55,17 %)** | **48 / 76 (63,16 %)** |
| **Últimos 5 años (`2022–2026`)** | 29 / 76 (**38,16 %**) | 33 / 87 (**37,93 %**) | **24 / 76 (31,58 %)** | **26 / 87 (29,89 %)** | **26 / 76 (34,21 %)** |
| **Clásicas / anteriores a 2018 (`< 2018`)** | 25 / 76 (**32,89 %**) | 29 / 87 (**33,33 %**) | **24 / 76 (31,58 %)** | **28 / 87 (32,18 %)** | **28 / 76 (36,84 %)** |
| **No comprobables / fabricadas (excluidas)** | — | — | 8 / 76 (**10,53 %**) | 11 / 87 (**12,64 %**) | — |

*\*Nota metodológica:* En el cálculo real depurado se excluyen las 11 fuentes `NO ENCONTRADA` / `POSIBLE REFERENCIA FABRICADA` (donde 10 declaraban años `2018–2026` —incluyendo `Pérez Rojas & Cortés 2018` cuyo original es de `2007`— y 1 declaraba `2017`, `Huamán`) y se aplican los años reales verificados (`AGROPERÚ Informa` `2023`, `Alfaro Ruíz` `2002`, `Arias Barragán` `2025`, `Bequette` `2003`, `NIST` `2019`).

---

### 2.3. Tipología y Calidad Académica (Fuentes Primarias/Indexadas vs. Fuentes Débiles)

| Categoría documental (clasificación real comprobada) | En `2.14.1` (`N = 76`) | % sobre `76` | Total auditadas (`N = 87`) | % sobre `87` |
| :--- | :---: | :---: | :---: | :---: |
| **Artículos científicos indexados reales** *(revistas / actas IEEE–ACM)* | 31 | 40,79 % | **34** | 39,08 % |
| **Preprint científico no arbitrado** *(`Preprints.org`, #56)* | 1 | 1,32 % | **1** | 1,15 % |
| **Libros y capítulos académicos reales** *(Elsevier, Springer, CRC, MIT, ISA, Pearson, etc.)* | 12 | 15,79 % | **13** | 14,94 % |
| **Tesis universitarias reales comprobables** *(excluye #57 con revista falsa)* | 9 | 11,84 % | **9** | 10,34 % |
| **Informes y documentos técnicos institucionales** *(FAO, NIST, FONTAGRO/INIA, AHDB, ISPA, CABI, FAPI, IPM Decisions, UConn)* | 7 | 9,21 % | **9** | 10,34 % |
| **Subtotal: fuentes primarias/académicas/institucionales reales (sin preprint)** | **59** | **77,63 %** | **65** | **74,71 %** |
| **Subtotal: con preprint científico (`#56`)** | **60** | **78,95 %** | **66** | **75,86 %** |
| **Subtotal estricto: solo revistas indexadas + libros académicos arbitrados** | **43** | **56,58 %** | **47** | **54,02 %** |
| **Fuentes débiles** *(blogs, sitios comerciales, notas de prensa, notas sin autor, docs de fabricante)* | **8** | **10,53 %** | **10** | **11,49 %** |
| **No verificables / metadatos fabricados o mezclados** *(`7 PRF + 4 NE`)* | **8** | **10,53 %** | **11** | **12,64 %** |

---

### 2.4. Lista Completa de Fuentes Débiles Detectadas (`10` en total; `8` en `2.14.1` + `2` faltantes en texto)

1. **`#1` `A1 Digital (2026)`** (`P632`; citada 6 veces: `P459, P463, P464, P467, P472, P594`) — Sitio comercial de A1 Telekom Austria Group (`a1.digital`); guías comerciales en inglés sobre conectividad/protocolos IoT sin fecha 2026 confirmable ni URL.
2. **`#4` `AGROPERÚ Informa (2022)`** (`P635`; citada en `P350`) — Nota periodística/portal agropecuario digital (`agroperu.pe`, 21/05/2023, Ing. César Sarmiento), presentada impropiamente como `[Informe técnico]`.
3. **`#5` `AgroTech Campus (2024)`** (`P636`; citada en `P354, P358`) — Blog/portal divulgativo (`agroconectados.com`, artículo de Felipe Sanhueza G.) usado como fuente principal para definir la "Agricultura 5.0" y la `Tabla 2`.
4. **`#34` `Grupo Garatu (2017)`** (`P665`; citada en `P456, P474`) — Blog corporativo comercial de TI (`grupogaratu.com`) citado para el origen de IoT y modelo de las "3C" de CPS.
5. **`#41` `Kokalj (2026)`** (`P672`; citada 8 veces: `P517, P518, P523, P528, P538, P594, P628, Tabla 8`) — Entrada de blog corporativo (`blog.roboflow.com`, 14/01/2026), no artículo arbitrado; además usada con título alterado y sin URL.
6. **`#42` `Koppert México (2023)`** (`P673`; citada 5 veces: `P415, P443, P444, P452, P622`) — Sitio comercial de fabricante/distribuidor de insumos biológicos (`koppert.mx`) sin URL ni fecha verificable; usada como base única de ciclo biológico y umbrales de *B. tabaci* en `P444`.
7. **`#47` `Medicina Buenos Aires (2018)`** (`P678`; citada en `P508`) — Nota breve de divulgación sin autor firmado en sección *Novedades* de revista biomédica (título alterado), citada para fundamentar operadores matemáticos de CNN.
8. **`#66` `Ultralytics (2026)`** (`P697`; citada 11 veces: `P511, P515, P517, P518, P528, P530, P531, P562, P608, P623, P628`) — Documentación técnica de fabricante/software (`docs.ultralytics.com`), no literatura científica arbitrada (aunque válida como fuente primaria del software YOLO26).
9. **`#80` `Sensio (2020)`** *(falta en `2.14.1`; citada en `P507`)* — Blog personal de tutoriales de IA (`juansensio.com`) citado para definir tensores RGB `H × W × C`.
10. **`#81` `Smelpro (2023)`** *(falta en `2.14.1`; citada en `P459`)* — Sitio web comercial peruano de soluciones IoT (`smelpro.com`).

*(Observación complementaria sobre fuentes institucionales/grises de baja solidez arbitrada: `#28 FAPI (2020)` es un folleto de ONG de Paraguay extrapolado al Altiplano andino; `#18 CABI BioProtection Portal (2023)` es un portal web institucional no arbitrado; `#56 Pereira de Freitas Neto et al. (2026)` es un preprint en `Preprints.org` aún sin revisión por pares.)*

---

## 3. Hallazgos Críticos de Auditoría (Simulación de Tribunal)

### 3.1. Referencias Clasificadas como `POSIBLE REFERENCIA FABRICADA` (`7` entradas)

1. **`#43` `Kushner, D., et al. (2024)` (`P674`, citada 7 veces: `P353, P354, P358, P538, P581, P610, Tabla 8`) — Cita quimérica comprobada:**  
   El artículo real publicado en *Letras ConCiencia TecnoLógica* (N.º 23, 2024) se titula *"Viabilidad de la agricultura 4.0 en la Colombia rural: un análisis reflexivo"* y sus autores reales son **Elías Buitrago Bolívar, Jhon Alexánder Rico Franco y Sócrates Rojas Amador**. **`D. Kushner` no es autor de ese artículo**: corresponde a una referencia citada en su bibliografía (*Kushner, D., 2011, "The making of Arduino", IEEE Spectrum*). El borrador extrajo un apellido de la lista de referencias y fabricó `Kushner, D., et al. (2024)` con un título modificado.

2. **`#38` `Huamán, J. (2017)` (`P669`, citada 4 veces: `P502, P503, P578, Tabla 8`) — Empalme quimérico de dos tesis de UDEP Pirhua:**  
   En el repositorio institucional Pirhua (Universidad de Piura), **Jezzy James Huamán Rojas (2017)** publicó *"Control inteligente de sistemas de iluminación en edificios"*, mientras que el título *"Diseño de control predictivo e implementación en simulador de sistemas de climatización para la mejora de la eficiencia energética **en edificaciones**"* pertenece a **Daniel Alejandro Albújar Pacheco** (y versa sobre equipos *split* HVAC en aulas, no invernaderos). El borrador fusionó al autor `Huamán` con el título de Albújar Pacheco y recortó `"en edificaciones"`.

3. **`#74` `Yeerjiang, A., et al. (2024)` (`P705`, citada 3 veces: `P516, P517, P528`) — Empalme quimérico de dos artículos YOLO:**  
   **Ahealisi Yeerjiang et al. (2024)** publicaron *"YOLOv1 to YOLOv10: A Comprehensive Review of YOLO Variants and Their Application in Medical Image Detection"* en *Journal of Artificial Intelligence Practice* (Clausius Press). En cambio, el *preprint* de arXiv *"YOLOv1 to YOLOv11: A Comprehensive Survey of Real-Time Object Detection Innovations and Challenges"* (`arXiv:2508.02067`, publicado en 2025) pertenece a **Manikanta Kotthapalli, Deepika Ravipati y Reshma Bhatia**. El borrador mezcló ambos trabajos en una entrada inexistente y violó APA 7 usando `et al.` en la lista final.

4. **`#60` `Romero Molano, C. A., & Orduz Pérez, A. F. (2026)` (`P691` y `BIOGRAFÍAS P735`, citada 17 veces: `P215, P353, P456–P458, P460, P461, P463, P464, P467, P472, P537, P540, P541, P594, P607, Tabla 8`) — Revista, año, volumen y páginas fabricados:**  
   El artículo *"Arquitectura IoT basada en Node-RED y MQTT para el monitoreo ambiental en entornos agrícolas"* de estos autores **sí existe**, pero fue publicado el **21 de noviembre de 2025** en ***INGENIERÍA INVESTIGA*** (`Vol. 8, e1332`, `DOI: 10.47796/ing.v8i00.1332`). La atribución a ***Revista Colombiana de Computación, 27(1), 45–59*** del año **`2026`** es completamente ficticia y se repite idéntica en `BIOGRAFÍAS` (`P735`).

5. **`#57` `Pérez Rojas, H., & Cortés, M. d. P. (2018)` (`P688` y `BIOGRAFÍAS P732`, citada 13 veces: `P360, P371, P376, P385, P387, P388, P392, P400, P492, P500, P579, P594, Tabla 8`) — Revista, volumen, páginas y año fabricados:**  
   El documento *"Simulación y control de la temperatura dentro de un invernadero"* (Hernando Pérez Rojas y Martín de Paúl Cortés) es en realidad un **trabajo de grado de pregrado de 2007** de la **Universidad de La Salle** (Bogotá). Crossref confirma que *Ciencia e Ingeniería Neogranadina* (ISSN `0124-8170`, Vol. 28, 2018) **nunca publicó** ese artículo en las páginas `157–175`. Además, `BIOGRAFÍAS` (`P732`) elimina `"Universidad de La Salle"` y deja únicamente la revista fabricada.

6. **`#49` `Mejía Ugalde, I. (2019)` (`P680` y `BIOGRAFÍAS P731`, citada 8 veces: `P167, P215, P361, P418, P502, P579, P586, Tabla 8`) — Conflicto institucional grave y ausencia en repositorios:**  
   Cap. I (`P162`) y `2.14.1` (`P680`) atribuyen la tesis a la **Universidad Autónoma de Querétaro (UAQ)** (`[Tesis de licenciatura/maestría]`), mientras `BIOGRAFÍAS` (`P731`) la atribuye al **CINVESTAV** (`[Tesis de maestría, Centro de Investigación y de Estudios Avanzados del Instituto Politécnico Nacional]. Repositorio CINVESTAV`). Aunque Ignacio Mejía Ugalde existe como coautor de un artículo de 2020 en la UAQ sobre eficiencia hídrica en policultivos, **no existe ninguna tesis suya de 2019 con ese título en UAQ, CINVESTAV ni catálogos nacionales**, ni respaldo comprobable para el hardware específico (`PIC18F4550`, `RHT03`, `SEN-DS18B20`, `P167`) ni las métricas (`±0,2 °C`, `±2,5 % a 3,0 %`, `P502`).

7. **`#33` `Gordillo-Gaitán, L. (2024)` (`P664`, citada en `P475, P581`) — Autor, año y sede ficticios sobre artículo real de 2025:**  
   No existe ninguna tesis o documento de `L. Gordillo-Gaitán (2024)` en `"Repositorio Institucional"` con ese título. El artículo real es *"Estrategias de seguridad informática para mitigar vulnerabilidades en la red de en un sistema IoT agrícola en la provincia del Sumapaz en Colombia"*, publicado en **2025** en *European Public & Social Innovation Review* (Vol. 10, pp. 1–17, `DOI: 10.31637/epsir-2025-1374`) por **Alexander Gordillo-Gaitán, Dayana Carolina Suárez-Quintero y María Camila Castillo-Fernández** (confundiéndose además el año con otro artículo de A. Gordillo-Gaitán de 2024 sobre MiPymes).

---

### 3.2. Referencias Clasificadas como `NO ENCONTRADA` (`4` entradas)

1. **`#24` `Escuela Politécnica Nacional [EPN] (2022)`** (`P655`, citada **13 veces**: `P388, P402, P408, P409, P413, P414, P416, P502, P554, P558, P579, P614, Tabla 8`): Inexistente en `bibdigital.epn.edu.ec` y en índices web bajo el código `CD 14459` o el título citado; además viola APA al atribuir autoría a la universidad en vez del tesista.
2. **`#77` `Barreto (2022)`** (`P513`, falta en `2.14.1`): Cita genérica sin nombre de pila ni título para sustentar retropropagación y SGD; no localizable unívocamente.
3. **`#83` `Villota (2020)`** (`P492`, falta en `2.14.1`): Citada junto a Pérez Rojas y Skogestad sobre modelado FOPDT en invernaderos; inexistente en `2.14.1` e ilocalizable en Crossref/web.
4. **`#87` `Zhao & Sheng (2025)`** (`P508`, falta en `2.14.1`): Citada sobre operadores fundamentales de CNN; inexistente en `2.14.1` y sin coincidencia de 2025 en Crossref/web (la revisión de referencia de CNN es `Zhao, Wang, Zhang, Han, Deveci & Parmar, 2024`, *Artificial Intelligence Review*, sin `Sheng`).

---

### 3.3. Auditoría Específica de las 7 Referencias Sospechosas de **2026**

Dado que el documento está fechado en 2026, se verificó individualmente si las 7 citas de 2026 eran reales o anacrónicas/alucinadas:

| # | Cita `2026` en `1.2.docx` | ¿Existe realmente en 2026? | Estado asignado | Veredicto forense exacto |
| :---: | :--- | :---: | :--- | :--- |
| `1` | `A1 Digital (2026)` | Parcial (sitio sin fecha 2026) | `VERIFICADA CON ERRORES` | El sitio `a1.digital` existe con guías de protocolos IoT en inglés, pero el título español y el año `2026` carecen de respaldo y URL. Fuente comercial débil. |
| `41` | `Kokalj (2026)` | **Sí** (enero 2026) | `VERIFICADA CON ERRORES` | **Erik Kokalj** publicó en Roboflow Blog (`14/01/2026`) *"What Is YOLO26? An Introduction"* y tutoriales. Título en `2.14.1` no coincide literalmente y omite URL. Fuente blog corporativo. |
| `51` | `Muñoz-Mendoza & Chancay-Garcia (2026)` | **Sí** (febrero 2026) | `VERIFICADA CON ERRORES` | Publicado el 26/02/2026 en *Revista Científica de Informática ENCRIPTAR*, `9(17)`, 147 (`10.56124/encriptar.v9i17.008`). `2.14.1` alteró el título y omitió revista/vol./págs./DOI. |
| `56` | `Pereira de Freitas Neto et al. (2026)` | **Sí** (sept./oct. 2026) | `VERIFICADA CON ERRORES` | *Preprint* real (`10.20944/preprints202609.1035.v1`/`.v2`), pero autor es **R.** Pereira de Freitas Neto (no `J.`), omite 5 coautores con `et al.`, altera título, cita erróneamente `Research Square` y no es aún artículo arbitrado. |
| `60` | `Romero Molano & Orduz Pérez (2026)` | **No en 2026** (real: nov. 2025) | **`POSIBLE REFERENCIA FABRICADA`** | El artículo real es de **noviembre de 2025** en *INGENIERÍA INVESTIGA*, `8`, `e1332` (`10.47796/ing.v8i00.1332`). Tanto `2026` como *Revista Colombiana de Computación, 27(1), 45–59* fueron fabricados. |
| `66` | `Ultralytics (2026)` | **Sí** (2026) | `VERIFICADA CON ERRORES` | Documentación oficial real de YOLO26 en `docs.ultralytics.com/models/yolo26/`, pero el título en `2.14.1` es inventado/compuesto y `Tabla 7` contiene discrepancias numéricas (ver §4.2). |
| `69` | `Vargas Díaz et al. (2026)` | **Sí** (2026) | `VERIFICADA CON ERRORES` | Real en *Ciencia e Ingeniería*, `13(1)`, `e17773055` (`10.5281/zenodo.17773055`), pero omite a la 4.ª coautora (**Clara Viviana Franco Flórez**), altera el título y omite el DOI. |

---

### 3.4. Conflictos Internos entre `2.14.1`, Cuerpo del Texto y `BIOGRAFÍAS` (`P723`–`P737`)

La sección final `BIOGRAFÍAS` (`P723`–`P737`, término erróneo para bibliografía) duplica **14 entradas** de `2.14.1` sin aportar ninguna fuente nueva: **9 son copias idénticas** (arrastrando incluso los mismos errores en `Chanchí-Golondrino`, `García Cortes`, `Pineda Medina` y `Romero Molano`) y **5 presentan contradicciones graves**:

1. **`Tangarife et al. (2020)` (`P696` vs. `P736`) — Contradicción crítica:** `2.14.1` (`P696`) cita el artículo real en *Entre Ciencia e Ingeniería*, `14(27)`, `91–98` (`https://doi.org/10.31908/19098367.1796`, 200 OK). `BIOGRAFÍAS` (`P736`) cambia la revista a *Revista de Investigación Agraria y Ambiental*, `11(2)`, `115–130` e inserta un **DOI inexistente que devuelve 404** (`10.22490/21456453.3150`).
2. **`Mejía Ugalde (2019)` (`P680` vs. `P731`) — Contradicción de universidad y grado:** `2.14.1` (`P680`) y Cap. I (`P162`) dicen `Universidad Autónoma de Querétaro` (`[Tesis de licenciatura/maestría]`); `BIOGRAFÍAS` (`P731`) dice `Centro de Investigación y de Estudios Avanzados del Instituto Politécnico Nacional. Repositorio CINVESTAV` (`[Tesis de maestría]`). No existe en ninguna de las dos.
3. **`Roa Delgado (2022)` (`P690` vs. `P734`) — Universidad errónea:** La tesis real es de la **UNAD**. `2.14.1` pone `UNAD / Universidad Distrital`; `BIOGRAFÍAS` (`P734`) la atribuye exclusivamente a `Universidad Distrital Francisco José de Caldas`.
4. **`Pérez Rojas & Cortés (2018)` (`P688` vs. `P732`) — Supresión de institución:** `2.14.1` mezcla `Ciencia e Ingeniería Neogranadina / Universidad de La Salle`; `BIOGRAFÍAS` (`P732`) suprime `Universidad de La Salle` dejando únicamente la revista falsa.
5. **`Aguilar Polit (2025)` (`P637` vs. `P724`) — Formato inconsistente + URL errónea compartida:** Difiere tipo (`Trabajo de titulación` vs. `Tesis de grado`) y repositorio, pero ambas mantienen la URL equivocada `.../5412` (tesis de baterías de litio) en lugar de `.../5442`.
6. **Contradicción Cap. I (`P180`) vs. `2.14.1` (`P689`) en `Pineda Medina et al. (2023)`:** `P180` lista correctamente **7 autores** (*Pineda Medina, Miranda Cabrera, Alfonso de la Cruz, Guerra Arzuaga, Canales Becerra, Gonzáles Torres, Amari*), mientras `2.14.1` (`P689`) y `BIOGRAFÍAS` (`P733`) amputan los últimos **3 coautores** y escriben `e08` en lugar de `v38e16`.

### 3.5. DOIs y URLs Rotos o Que Resuelven a Otro Documento (`4` fallos verificados)

| Referencia | Identificador en `1.2.docx` | Resultado de comprobación HTTP/Crossref | Identificador real verificado |
| :--- | :--- | :--- | :--- |
| `Aguilar Polit (2025)` (`P637`, `P724`) | `https://repositorio.uisek.edu.ec/handle/123456789/5412` | HTTP 200 → **tesis ajena sobre baterías de litio** | `https://repositorio.uisek.edu.ec/handle/123456789/5442` |
| `Chanchí-Golondrino et al. (2022)` (`P651`, `P726`) | `https://doi.org/10.14483/23448350.19159` | **HTTP 404 Not Found** (`doi.org` y Crossref) | `https://doi.org/10.14483/23448350.18470` |
| `Farooq & Akram (2021)` (`P656`) | `https://doi.org/10.58475/zh2jfe53` | **HTTP 404 Not Found** (`doi.org` y Crossref) | PDF oficial en `apply.jar.punjab.gov.pk` |
| `Tangarife et al. (2020)` (`BIOGRAFÍAS P736`) | `https://doi.org/10.22490/21456453.3150` | **HTTP 404 Not Found** (`doi.org` y Crossref) | `https://doi.org/10.31908/19098367.1796` (en `P696`) |

### 3.6. Normas Técnicas y Menciones Sin Ficha Bibliográfica en `2.14.1`

Además de las **11 citas autor–año faltantes** (`núm. 77–87`), el texto invoca sin entrada bibliográfica en `2.14.1`:
- **9 estándares/protocolos:** `VDI 2206` (`P346, P543`), `IEC 61508` (`P346, P543`), `ISO/IEC 30141` (`P456`), `ITU-T Y.4000` (`P456`), `IEEE P2413` (`P457`), `ISO/IEC 20922` (`P464, Tabla 5`), `RFC 7252` (`Tabla 5`), `ISO 8601` (`P541`), `ISO/IEC 25010` (`P599`).
- **4 menciones históricas o secundarias sin entrada:** `Naciones Unidas` (`P150`: 9.700 millones de habitantes para 2050 — dato real de UN World Population Prospects, sin año/ficha), `Ludwig von Bertalanffy` (`P360`), `Kevin Ashton en 1999` (`P456`), y `Liu et al. (citados en Pereira de Freitas Neto et al., 2026)` (`P532`).

---

## 4. Verificación de Cifras Numéricas en Texto y `Tabla 7` (YOLO)

### 4.1. Cifras de Antecedentes (`2.1.2`/`2.1.3`), Agronomía y Visión

| Ubicación | Cita y cifra declarada en `1.2.docx` | Verificación frente a la fuente real | Dictamen |
| :--- | :--- | :--- | :---: |
| `P150` | ONU: población mundial ~`9.700 millones` en 2050 | Proyección media estándar de UN World Population Prospects (falta cita formal año/informe). | **COINCIDE (sin cita APA)** |
| `P167`, `P502` | `Mejía Ugalde (2019)`: PIC18F4550, RHT03, `±0,2 °C` y `±2,5 % a 3,0 %` HR | Tesis inexistente en UAQ y CINVESTAV; cifras **no comprobables** en ninguna publicación. | **NO VERIFICABLE** |
| `P175`, `P367` | `Aguilar Polit (2025)`: ahorro hídrico de `32,7 %` en *Solanum phureja* | Resumen real en UISEK `5442`: `"water saving of 32.7%"` (en **aeroponía**, aunque *no obtuvo tubérculos* y en `P175` describe suelo/hidroponía mezclados). | **COINCIDE CON MATIZ** |
| `P183`, `P601` | `Pineda Medina et al. (2023)`: `94,6 %` de efectividad diagnóstica | Artículo real (`v38e16`): `"precisión de 94,6 %"` con RNA en Flask para *A. solani* y *P. infestans*. | **COINCIDE** |
| `P601` | `Roa Delgado (2022)`: `>90 %` | Tesis real (UNAD): **`98,11 %`** de precisión (hoja binaria `"gota"` vs. `"sana"`). | **COINCIDE** |
| `P438`–`P440`, `P613` | `AHDB Horticulture (2020)`: Criterios de Hutton (`>= 10 °C` y `>= 6 h/día` con `HR >= 90 %` en 2 días consecutivos) vs. Smith (`>= 11 h`) | Definición exacta del sistema oficial británico Hutton Criteria (2017/2020). | **COINCIDE** |
| `P441` | `Vargas Díaz et al. (2026)` y `Wilches-Ortiz et al. (2023)`: `> 50 %` reducción de fungicidas, abatimiento EIQ, rendimiento sin pérdida estadística (`p > 0,05`); `Acuña et al. (2023)`: `2,5 t/ha a 22,0 t/ha` | Consistente con estudios AGROSAVIA (`Diacol Capiro, Ica Única, Pastusa Suprema`) y documentos de línea base/rendimiento FONTAGRO `ATN/RF-16678-RG` (Cerro Punta, Panamá). | **COINCIDE** |
| `P447` | `CABI BioProtection Portal (2023)`: virus (PYMV/PYVV) degeneran productividad hasta en `50 %` | El portal general de CABI BioProtection no respalda esa cifra específica de `50 %` atribuida a `PYMV`/`PYVV` en papa. | **NO CORROBORADA EN PORTAL** |
| `P513`, `P584` | `Mohanty et al. (2016)`: `99,35 %` de exactitud sobre `54.306` imágenes de `PlantVillage` | Cifras exactas del artículo en *Frontiers in Plant Science* (`99.35%` en `54,306` imágenes). *(Nota: caída `"< 40 %"` en `P584` no corresponde a una cifra unificada de Mohanty/Roa).* | **COINCIDE (con reserva en `<40%`)** |
| `P517`, `Tabla 7` | `Blas Lozano et al. (2024)`: `24 FPS` en conteo de mosca blanca con YOLOv8 | Artículo CISCI 2025 confirma `24 FPS` con YOLOv8n en *B. tabaci*, pero validado en **tomate**, no en papa. | **COINCIDE (especie distinta)** |
| `P532` | `Pereira de Freitas Neto et al. (2026)`: `INSECT-SOYBEAN-DET-1C`; YOLOv8n base `mAP@50-95 = 0,128 ± 0,009`, Recall `0,476 ± 0,060`; ASAHI-AR F1 `0,627 ± 0,020`, mAP@50 `0,551 ± 0,023` (`+57 %`), Recall `0,697 ± 0,016` (`+46,4 %`) | Resumen oficial en OpenAlex (`10.20944/preprints202609.1035.v1`) confirma exactamente `INSECT-SOYBEAN-DET-1C`, `0.128 ± 0.009`, `0.627 ± 0.020` (SAHI recall `0.674 ± 0.037`; métricas ASAHI-AR en soya). | **COINCIDE (cultivo soya)** |

> **Alerta de extrapolación de dominio no declarada:** El texto presenta como directamente aplicables a papa en invernadero estudios realizados en **tomate** (`Blas Lozano et al., 2024/2025`), **soya** (`Pereira de Freitas Neto et al., 2026`), **lechuga** (`Flores Vargas, 2020`, `Medina Corini, 2024`), **pinos y robles** (`Gallego, 2022`), **árboles *Nothofagus*** (`Brodribb & Jordan, 2011`) y **aulas/edificaciones** (`Huamán` / Albújar Pacheco). Además, `García Cortes et al. (2018)` (primer autor omitido: Cárdenas Peregrino) es la fuente real de donde el borrador heredó erróneamente `DHT22` y el humidificador `AirWet`, ausentes del prototipo real del repositorio.

---

### 4.2. Verificación Celda por Celda de `Tabla 7` (`Table[6]`, `P525–P528`) vs. Ultralytics Oficial

| Modelo en `Tabla 7` | Parámetros (M) `1.2.docx` vs. Oficial | FLOPs (B) `1.2.docx` vs. Oficial | COCO `mAP@50-95 (%)` `1.2.docx` vs. Oficial | Latencia CPU ONNX (ms) `1.2.docx` vs. Oficial | Diagnóstico |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **YOLOv5n / v5s** *(v6/v7 anclas)* | `1,9 – 7,2` vs. `1,9 – 7,2` | `4,5 – 16,5` vs. `4,5 – 16,5` | `28,0 – 37,4` vs. `28,0 – 37,4` | `~75 – 180` *(estimado)* | **Coincide** con YOLOv5n/s clásico (distinto de `YOLOv5nu/su`). |
| **YOLOv8n** | `3,2` vs. `3,2` | `8,7` vs. `8,7` | `37,3` vs. `37,3` | `~80,4` vs. `80,4` | **EXACTO** (`docs.ultralytics.com/models/yolov8/`). |
| **YOLO11n** | `2,6` vs. `2,6` | `6,5` vs. `6,5` | `39,5` vs. `39,5` | **`~68,2` vs. `56,1 ± 0,8`** | **DISCREPANCIA EN LATENCIA:** Docs oficiales reportan `56,1 ± 0,8 ms`, no `68,2 ms` (ese valor parece ajustado para cuadrar `(68,2-38,9)/68,2 = 43 %`). |
| **YOLO26n (Nano)** | `2,4` vs. `2,4` | **`5,4` vs. `5,5`** | `40,9` *(e2e: `40,1`)* | `38,9 ± 0,7` vs. `38,9 ± 0,7` | **Discrepancia menor** en FLOPs (`5,4` vs. `5,5 B`); usa mAP *one-to-many* (`40,9`) en lugar del modo *e2e* sin NMS (`40,1`). Latencia T4 `1,7 ms` (`P523`) y `+43 %` CPU vs. YOLO11n coinciden con el texto oficial. |
| **YOLO26s (Small)** | `9,5` vs. `9,5` | **`20,7` vs. `20,9`** | `48,6` *(e2e: `47,8`)* | `87,2 ± 0,9` vs. `87,2 ± 0,9` | **Discrepancia menor** en FLOPs (`20,7` vs. `20,9 B`); omite distinción *e2e* (`47,8`). |
| **YOLO26m (Medium)** | `20,4` vs. `20,4` | **`68,2` vs. `68,4`** | `53,1` *(e2e: `52,5`)* | `220,0 ± 1,4` vs. `220,0 ± 1,4` | **Discrepancia menor** en FLOPs (`68,2` vs. `68,4 B`); omite distinción *e2e* (`52,5`). |

---

## 5. Tabla Completa de Verificación de las 87 Fuentes

*(El detalle completo con el texto original íntegro de cada entrada figura en `revision_cap2/tabla_referencias_verificadas.csv`.)*

| # | Ubicación (`P###`) | Cita en texto | Año (Real) | Tipo de fuente | Últ. 8 a. | Estado | DOI / URL verificado | Nota / discrepancia principal |
| :---: | :--- | :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| 1 | `P632` \| `P459..594` | `A1 Digital (2026)` | 2026 (s/f) | Fuente débil (sitio comercial) | Sí | `VERIFICADA CON ERRORES` | `a1.digital/knowledge-hub/` | Guías en inglés sin fecha 2026 ni título español exacto; sin URL. |
| 2 | `P633` \| `P433..T8` | `Acuña et al. (2023)` | 2023 | Informe técnico institucional | Sí | `VERIFICADA CON ERRORES` | `fontagro.org/` | Usa nombre del proyecto en vez de Producto 1; sin URL. `2,5–22 t/ha` consistente. |
| 3 | `P634` \| `P427` | `Agrios (2005)` | 2005 | Libro / Capítulo académico | No | `VERIFICADA` | ISBN `978-0120445653` | 5.ª ed. Elsevier Academic Press correcta. |
| 4 | `P635` \| `P350` | `AGROPERÚ Informa (2022)` | 2022 (2023) | Fuente débil (nota de prensa) | Sí | `VERIFICADA CON ERRORES` | `agroperu.pe/` | Fecha real `21/05/2023`, autor César Sarmiento; no es informe técnico; sin URL. |
| 5 | `P636` \| `P354,P358` | `AgroTech Campus (2024)` | 2024 | Fuente débil (blog/portal) | Sí | `VERIFICADA CON ERRORES` | `agroconectados.com/` | Autor real Felipe Sanhueza G.; añade `"en 2026"` al título; sin URL. |
| 6 | `P637/724` \| `P175..586` | `Aguilar Polit (2025)` | 2025 | Tesis universitaria | Sí | `VERIFICADA CON ERRORES` | `uisek.edu.ec/.../5442` | URL `.../5412` apunta a tesis de baterías; falta coautora; conflicto `BIOGRAFÍAS`. |
| 7 | `P638` \| `P438,594,613` | `AHDB Horticulture (2020)` | 2020 | Informe técnico institucional | Sí | `VERIFICADA` | `horticulture.ahdb.org.uk/` | Criterios de Hutton exactos; falta URL en lista. |
| 8 | `P639` \| `P530,531,617` | `Akyon et al. (2022)` | 2022 | Artículo científico indexado | Sí | `VERIFICADA` | `10.1109/ICIP46576.2022.9897990` | Crossref 200 OK exacto. |
| 9 | `P640` \| `P483..560` | `Alfaro Ruíz (2001)` | 2001 (2002) | Artículo científico indexado | No | `VERIFICADA CON ERRORES` | `10.15517/ring.v12i1-2.6430` | Real es Vol. `12(1-2)` de **2002** (no `11(1-2)` 2001); omite DOI. |
| 10 | `P641` \| `P507..584` | `Amjoud & Amrouch (2023)` | 2023 | Artículo científico indexado | Sí | `VERIFICADA` | `10.1109/ACCESS.2023.3266093` | Crossref 200 OK exacto. |
| 11 | `P642/725` \| `P378..T8` | `Andrade-Piedra et al. (2005)` | 2005 | Artículo científico indexado | No | `VERIFICADA` | `10.1094/PHYTO-95-1191` | Crossref 200 OK exacto. |
| 12 | `P643` \| `P361` | `Arias Barragán et al. (2022)` | 2022 (2025) | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `10.26507/paper.4274` | DOI real, pero fecha oficial es **`2025`** (`08/09/2025`), no `2022`. |
| 13 | `P644` \| `P479..579` | `Åström & Hägglund (1995)` | 1995 | Libro / Capítulo académico | No | `VERIFICADA` | ISBN `1-55617-516-7` | Obra estándar ISA 2.ª ed. correcta. |
| 14 | `P645` \| `P456` | `Atzori et al. (2010)` | 2010 | Artículo científico indexado | No | `VERIFICADA` | `10.1016/j.comnet.2010.05.010` | Crossref 200 OK exacto. |
| 15 | `P646` \| `P481,P487` | `Bequette (2010)` | 2010 (2003) | Libro / Capítulo académico | No | `VERIFICADA CON ERRORES` | ISBN `0-13-353640-8` | 1.ª ed. Prentice Hall publicada en **2003** (2010 es reimpresión). |
| 16 | `P647` \| `P443..T8` | `Blas Lozano et al. (2024)` | 2024 | Tesis universitaria | Sí | `VERIFICADA CON ERRORES` | `iiis.org/` (CISCI 2025) | Trunca `"de tomate"` del título; `24 FPS` probado en tomate, no papa. |
| 17 | `P648` \| `P378,P413` | `Brodribb & Jordan (2011)` | 2011 | Artículo científico indexado | No | `VERIFICADA` | `10.1111/j.1469-8137.2011.03795.x` | Crossref 200 OK (omite DOI en lista; estudio en *Nothofagus*). |
| 18 | `P649` \| `P428..620` | `CABI BioProtection Portal (2023)` | 2023 | Informe técnico institucional | Sí | `VERIFICADA CON ERRORES` | `bioprotectionportal.com/` | Portal web institucional real; omite URL y cifra `50 %` (`P447`) no corroborada. |
| 19 | `P650` \| `P502,P579` | `Camacho et al. (2020)` | 2020 | Libro / Capítulo académico | Sí | `VERIFICADA CON ERRORES` | EPN Editorial (2020) | Título real es *Control de Procesos* (no el título citado). |
| 20 | `P651/726` \| `P215,P456` | `Chanchí-Golondrino et al. (2022)` | 2022 | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `10.14483/23448350.18470` | DOI citado (`.19159`) da **HTTP 404**; DOI real es `.18470`. |
| 21 | `P652` \| `P507` | `Chen & Guestrin (2016)` | 2016 | Artículo científico indexado | No | `VERIFICADA` | `10.1145/2939672.2939785` | Crossref 200 OK exacto. |
| 22 | `P653/727` \| `P428,P433` | `Cruz-Trujillo et al. (2021)` | 2021 | Artículo científico indexado | Sí | `VERIFICADA` | `10.22490/24629448.5287` | Crossref 200 OK exacto. |
| 23 | `P654` \| `P366..383` | `Devaux et al. (2020)` | 2020 | Libro / Capítulo académico | Sí | `VERIFICADA` | `10.1007/978-3-030-28683-5_1` | Crossref 200 OK exacto. |
| 24 | `P655` \| `P388..T8` (13×) | `EPN (2022)` | 2022 | No verificable / Mixta | Sí | **`NO ENCONTRADA`** | `NO ENCONTRADA` | Ausente en `bibdigital.epn.edu.ec` (`CD 14459`); cita ente como autor. |
| 25 | `P656` \| `P457` | `Farooq & Akram (2021)` | 2021 | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `apply.jar.punjab.gov.pk/...` | Artículo real en *JAR* 59(1):63–87, pero DOI `10.58475/zh2jfe53` da **404**. |
| 26 | `P657` \| `P456,P472` | `Farooq et al. (2020)` | 2020 | Artículo científico indexado | Sí | `VERIFICADA` | `10.3390/electronics9020319` | Crossref 200 OK exacto. |
| 27 | `P658` \| `P562` | `Fawcett (2006)` | 2006 | Artículo científico indexado | No | `VERIFICADA` | `10.1016/j.patrec.2005.10.010` | Crossref 200 OK exacto. |
| 28 | `P659` \| `P350,P367` | `FAPI (2020)` | 2020 | Informe técnico institucional | Sí | `VERIFICADA CON ERRORES` | `fapi.org.py/` | Título alterado; sin URL; ONG paraguaya usada en tema de papa andina. |
| 29 | `P660/728` \| `P192,366,586` | `Flores Vargas (2020)` | 2020 | Tesis universitaria | Sí | `VERIFICADA` | Índices secundarios | Tesis real UMSA (C. M. Flores Vargas); cita forzada sobre economía de papa (`P366`). |
| 30 | `P661` \| `P474` | `Gallego (2022)` | 2022 | Tesis universitaria | Sí | `VERIFICADA CON ERRORES` | `hdl.handle.net/20.500.12008/39541` | Autor es **Agustín** (`A.`, no `J.`), tesis de **grado** (no posgrado), título real `...aplicación a smart farming`. |
| 31 | `P662/729` \| `P378..579` | `García Cortes et al. (2018)` | 2018 | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `pistaseducativas.celaya.tecnm.mx/` | **Omite 1.er autor real** (`L. J. Cárdenas Peregrino`); págs. reales `1440–1454` (no `450–467`). |
| 32 | `P663` \| `P508` | `Goodfellow et al. (2016)` | 2016 | Libro / Capítulo académico | No | `VERIFICADA` | `deeplearningbook.org/` | Libro MIT Press verificado. |
| 33 | `P664` \| `P475,P581` | `Gordillo-Gaitán (2024)` | 2024 (2025) | No verificable / Mixta | Sí | **`POSIBLE REFERENCIA FABRICADA`** | Real: `10.31637/epsir-2025-1374` | Inventa inicial `L.`, año `2024` y `"Repositorio Institucional"`; real es Alexander Gordillo-Gaitán et al. (2025) en *EPSIR*. |
| 34 | `P665` \| `P456,P474` | `Grupo Garatu (2017)` | 2017 | Fuente débil (blog comercial) | No | `VERIFICADA CON ERRORES` | `grupogaratu.com/` | Entradas de abril 2017 sobre IIoT/CPS; título artificial y sin URL. |
| 35 | `P666` \| `P408..T8` | `Gutiérrez (2020)` | 2020 | Tesis universitaria | Sí | `VERIFICADA CON ERRORES` | Chapingo PIAUIA (dic. 2020) | Autor José Orbelin Gutiérrez Hernández; tesis de **maestría/posgrado** (no grado); sin URL. |
| 36 | `P667` \| `P369,P372` | `Haverkort (2018)` | 2018 | Libro / Capítulo académico | Sí | `VERIFICADA` | PotatoWorld (2018) | Manual *Potato Handbook* verificado. |
| 37 | `P668` \| `P592` | `Hernández-Sampieri & Mendoza (2018)` | 2018 | Libro / Capítulo académico | Sí | `VERIFICADA` | McGraw-Hill Education (2018) | Obra estándar verificada. |
| 38 | `P669` \| `P502,503,578,T8` | `Huamán (2017)` | 2017 | No verificable / Mixta | No | **`POSIBLE REFERENCIA FABRICADA`** | Mezcla de tesis Pirhua UDEP | Fusión quimérica: autor `J. Huamán` (iluminación) + título truncado de `D. A. Albújar Pacheco` (climatización *en edificaciones*). |
| 39 | `P670` \| `P351,P605` | `ISPA (2021)` | 2021 | Informe técnico institucional | Sí | `VERIFICADA` | `ispag.org/about/definition` | URL resuelve HTTP 200 exacto. |
| 40 | `P671` \| `P408` | `Kläring (2001)` | 2001 | Artículo científico indexado | No | `VERIFICADA CON ERRORES` | `10.1051/agro:2001126` | *Agronomie* `21(4):311-321` real; omite `": A review"` y DOI. |
| 41 | `P672` \| `P517..T8` | `Kokalj (2026)` | 2026 | Fuente débil (blog corporativo) | Sí | `VERIFICADA CON ERRORES` | `blog.roboflow.com/` | Título en `2.14.1` no coincide literalmente (*"What Is YOLO26? An Introduction"*); omite URL. |
| 42 | `P673` \| `P415..622` | `Koppert México (2023)` | 2023 | Fuente débil (sitio comercial) | Sí | `VERIFICADA CON ERRORES` | `koppert.mx/` | Sitio comercial real; título adaptado sin fecha 2023 confirmable ni URL. |
| 43 | `P674` \| `P353..610` | `Kushner et al. (2024)` | 2024 | No verificable / Mixta | Sí | **`POSIBLE REFERENCIA FABRICADA`** | Real: Buitrago Bolívar et al. (2024) | Cita quimérica: *Letras ConCiencia TecnoLógica* N.º 23 (2024) es de **Buitrago Bolívar, Rico Franco & Rojas Amador**; `Kushner` solo aparece citado en su bibliografía. |
| 44 | `P675` \| `P508,P624` | `LeCun et al. (2015)` | 2015 | Artículo científico indexado | No | `VERIFICADA` | `10.1038/nature14539` | Crossref 200 OK exacto. |
| 45 | `P676` \| `P350..604` | `Liu et al. (2021)` | 2021 | Artículo científico indexado | Sí | `VERIFICADA` | `10.1109/TII.2020.3003910` | Crossref 200 OK exacto. |
| 46 | `P677` \| `P540` | `Martin (2017)` | 2017 | Libro / Capítulo académico | No | `VERIFICADA` | Prentice Hall / Pearson (2017) | *Clean Architecture* verificado. |
| 47 | `P678` \| `P508` | `Medicina Buenos Aires (2018)` | 2018 | Fuente débil (nota sin autor) | Sí | `VERIFICADA CON ERRORES` | `medicinabuenosaires.com/` | Título real es *"...en imágenes"* (no *"...aplicada al análisis de imágenes"*); nota sin autor; págs. no confirmadas; sin URL. |
| 48 | `P679/730` \| `P211..586` | `Medina Corini (2024)` | 2024 | Tesis universitaria | Sí | `VERIFICADA CON ERRORES` | Gaceta SENAPI Bolivia (oct. 2024) | Registrada en SENAPI Bolivia, pero ausente en `repositorio.umsa.bo` y sin URL. |
| 49 | `P680/731` \| `P167..T8` | `Mejía Ugalde (2019)` | 2019 | No verificable / Mixta | Sí | **`POSIBLE REFERENCIA FABRICADA`** | No hallada en UAQ ni CINVESTAV | Conflicto `2.14.1` (UAQ) vs. `BIOGRAFÍAS` (CINVESTAV); inexistente en ambos repositorios y sin respaldo para `±0,2 °C` (`P502`) ni hardware (`P167`). |
| 50 | `P681` \| `P513,584,T8` | `Mohanty et al. (2016)` | 2016 | Artículo científico indexado | No | `VERIFICADA` | `10.3389/fpls.2016.01419` | Crossref 200 OK; `99,35 %` y `54.306` imágenes exactas. |
| 51 | `P682` \| `P475,P581` | `Muñoz-Mendoza & Chancay-Garcia (2026)` | 2026 | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `10.56124/encriptar.v9i17.008` | Real (feb. 2026, *ENCRIPTAR* `9(17):147`); añade `"y conectividad"` al título y omite revista/vol./DOI. |
| 52 | `P683` \| `P474..625` | `NIST (2018)` | 2018 (2019) | Informe técnico institucional | Sí | `VERIFICADA CON ERRORES` | `10.6028/NIST.SP.1900-202` | Publicada en **marzo de 2019** (Greer et al.), no `2018`; omite autores y DOI. |
| 53 | `P684` \| `P361..T8` | `Ogata (2010)` | 2010 | Libro / Capítulo académico | No | `VERIFICADA` | ISBN `978-84-8322-660-5` | 5.ª ed. Pearson verificada. |
| 54 | `P685` \| `P366` | `FAO (2021)` | 2021 | Informe técnico institucional | Sí | `VERIFICADA CON ERRORES` | `fao.org/` | Omite `"2021"` y `"a las perturbaciones y tensiones"` del título y omite URL. |
| 55 | `P686` \| `P562,P619` | `Padilla et al. (2020)` | 2020 | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `10.1109/IWSSIP48289.2020.9145130` | Real en IEEE IWSSIP 2020 (`237–242`); omite `B.` de da Silva y DOI. |
| 56 | `P687` \| `P448..T8` | `Pereira de Freitas Neto et al. (2026)` | 2026 | Preprint científico | Sí | `VERIFICADA CON ERRORES` | `10.20944/preprints202609.1035.v1` | Inicial real **`R.`** (no `J.`), usa `et al.`, altera título, añade `Research Square`, omite DOI. Cifras `0,128` y `0,627` exactas. |
| 57 | `P688/732` \| `P360..T8` | `Pérez Rojas & Cortés (2018)` | 2018 (2007) | Tesis universitaria (revista falsa) | Sí | **`POSIBLE REFERENCIA FABRICADA`** | Real (2007): `ciencia.lasalle.edu.co/` | Real es tesis de pregrado de **2007** (U. La Salle); *Ciencia e Ingeniería Neogranadina* `28(1):157–175` (2018) es **fabricada**. |
| 58 | `P689/733` \| `P183..T8` | `Pineda Medina et al. (2023)` | 2023 | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `censa.edicionescervantes.com/.../1298` | Omite 3 de 7 autores (presentes en `P180`) y cita `e08` en lugar de `v38e16`. `94,6 %` exacto. |
| 59 | `P690/734` \| `P215..601` | `Roa Delgado (2022)` | 2022 | Tesis universitaria | Sí | `VERIFICADA CON ERRORES` | `repository.unad.edu.co/` | Tesis real de la **UNAD** (`98,11 %`); `2.14.1` mezcla `UNAD / Distrital` y `BIOGRAFÍAS` pone solo `Distrital`. |
| 60 | `P691/735` \| `P215..T8` (17×) | `Romero Molano & Orduz Pérez (2026)` | 2026 (2025) | Artículo científico (revista falsa) | Sí | **`POSIBLE REFERENCIA FABRICADA`** | Real (2025): `10.47796/ing.v8i00.1332` | Real es nov. **2025** en *INGENIERÍA INVESTIGA* `8, e1332`. Año `2026` y *Rev. Col. de Computación, 27(1), 45–59* son **fabricados**. |
| 61 | `P692` \| `P388..T8` | `Seginer (2002)` | 2002 | Artículo científico indexado | No | `VERIFICADA CON ERRORES` | `10.1006/bioe.2002.0086` | Título real termina en `"ventilation design"` (no `"control"`); omite DOI. |
| 62 | `P693` \| `P492..618` | `Skogestad (2003)` | 2003 | Artículo científico indexado | No | `VERIFICADA` | `10.1016/S0959-1524(02)00062-8` | Crossref 200 OK exacto. |
| 63 | `P694` \| `P495..579` | `Skogestad (2004)` | 2004 | Artículo científico indexado | No | `VERIFICADA` | `10.4173/mic.2004.2.2` | Crossref 200 OK exacto (omite DOI). |
| 64 | `P695` \| `P364..616` | `Struik (2007)` | 2007 | Libro / Capítulo académico | No | `VERIFICADA` | `10.1016/B978-044451018-1/50060-9` | Crossref 200 OK exacto (omite coeditores del volumen). |
| 65 | `P696/736` \| `P215..581` | `Tangarife et al. (2020)` | 2020 | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `10.31908/19098367.1796` | `2.14.1` correcta (inicial `H. I.`); **`BIOGRAFÍAS P736` inventa otra revista y DOI falso 404** (`.3150`). |
| 66 | `P697` \| `P511..628` | `Ultralytics (2026)` | 2026 | Fuente débil (docs fabricante) | Sí | `VERIFICADA CON ERRORES` | `docs.ultralytics.com/models/yolo26/` | Título compuesto artificial; discrepancias numéricas en `Tabla 7` (FLOPs `5,4/20,7/68,2` vs `5,5/20,9/68,4`, `YOLO11n` `68,2` vs `56,1 ms`). |
| 67 | `P698` \| `P387,P578` | `Van Ooteghem (2007)` | 2007 | Tesis universitaria | No | `VERIFICADA` | Wageningen University (`wur.nl`) | Tesis doctoral real verificada. |
| 68 | `P699` \| `P360..578` | `van Straten et al. (2011)` | 2011 | Libro / Capítulo académico | No | `VERIFICADA` | `10.1201/b10321` | CRC Press 2011 verificado. |
| 69 | `P700` \| `P428..T8` | `Vargas Díaz et al. (2026)` | 2026 | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `10.5281/zenodo.17773055` | Real (2026, *Ciencia e Ingeniería* `13(1):e17773055`); omite 4.ª autora (`Franco Flórez`), altera título y omite DOI. |
| 70 | `P701/737` \| `P200..611` | `Villazante Choque (2022)` | 2022 | Tesis universitaria | Sí | `VERIFICADA CON ERRORES` | Mención en `uagraria.edu.ec` | Corroborada en cita de terceros (`uagraria.edu.ec`), ausente en `repositorio.umsa.bo` y sin URL. |
| 71 | `P702` \| `P427,P434` | `Wilches Ortiz et al. (2022a)` | 2022 | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `10.29166/siembra.v9i2.4008` | Título oficial está en español (no en inglés) y usa sufijo `a` sin `2022b`. |
| 72 | `P703` \| `P441` | `Wilches-Ortiz et al. (2023)` | 2023 | Artículo científico indexado | Sí | `VERIFICADA CON ERRORES` | `10.55996/dekamuagropec.v4i2.201` | Trunca parte final del título y omite DOI. |
| 73 | `P704` \| `P353` | `Wolfert et al. (2017)` | 2017 | Artículo científico indexado | No | `VERIFICADA` | `10.1016/j.agsy.2017.01.023` | Crossref 200 OK exacto. |
| 74 | `P705` \| `P516..528` | `Yeerjiang et al. (2024)` | 2024 | No verificable / Mixta | Sí | **`POSIBLE REFERENCIA FABRICADA`** | Mezcla Yeerjiang 2024 + Kotthapalli 2025 | Fusiona `Yeerjiang et al. (2024)` (YOLOv1–v10 médico) con el título arXiv de `Kotthapalli et al. (2025)` (YOLOv1–v11). |
| 75 | `P706` \| `P351..604` | `Zambon et al. (2019)` | 2019 | Artículo científico indexado | Sí | `VERIFICADA` | `10.3390/pr7010036` | Crossref 200 OK exacto. |
| 76 | `P707` \| `P495,500,T8` | `Ziegler & Nichols (1942)` | 1942 | Artículo científico indexado | No | `VERIFICADA CON ERRORES` | `10.1115/1.4019264` | Páginas oficiales son `759–765` (no `759–768`); omite DOI. |
| 77 | `Falta` \| `P513` | `Barreto (2022)` | 2022 | No verificable / Mixta | Sí | **`NO ENCONTRADA`** | `NO ENCONTRADA` | Falta en `2.14.1` e ilocalizable unívocamente. |
| 78 | `Falta` \| `P438` | `IPM Decisions (2023)` | 2023 | Informe técnico institucional | Sí | `VERIFICADA CON ERRORES` | `ipmdecisions.net/` | Plataforma europea real (HTTP 200); falta entrada en `2.14.1`. |
| 79 | `Falta` \| `P516` | `Redmon et al. (2016)` | 2016 | Artículo científico indexado | No | `VERIFICADA CON ERRORES` | `10.1109/CVPR.2016.91` | Paper seminal YOLO (CVPR 2016); falta entrada en `2.14.1`. |
| 80 | `Falta` \| `P507` | `Sensio (2020)` | 2020 | Fuente débil (blog personal) | Sí | `VERIFICADA CON ERRORES` | `juansensio.com/` | Blog real (HTTP 200); falta entrada en `2.14.1` y es fuente web débil. |
| 81 | `Falta` \| `P459` | `Smelpro (2023)` | 2023 | Fuente débil (sitio comercial) | Sí | `VERIFICADA CON ERRORES` | `smelpro.com/` | Sitio comercial real (HTTP 200); falta entrada en `2.14.1` y es fuente débil. |
| 82 | `Falta` \| `P428` | `Universidad de Connecticut [UConn] (2021)` | 2021 | Informe técnico institucional | Sí | `VERIFICADA CON ERRORES` | `ipm.cahnr.uconn.edu/` | Guía real de MIP (EIL/ET); falta entrada en `2.14.1`. |
| 83 | `Falta` \| `P492` | `Villota (2020)` | 2020 | No verificable / Mixta | Sí | **`NO ENCONTRADA`** | `NO ENCONTRADA` | Citada en `P492` sobre FOPDT en invernadero; falta en `2.14.1` e inhallable. |
| 84 | `Falta` \| `P376` | `Way & Oren (2010)` | 2010 | Artículo científico indexado | No | `VERIFICADA CON ERRORES` | `10.1093/treephys/tpq015` | Real (*Tree Physiology* `30(6):669–688`); falta en `2.14.1` (estudia árboles). |
| 85 | `Falta` \| `P361` | `Wiener (1948)` | 1948 | Libro / Capítulo académico | No | `VERIFICADA CON ERRORES` | MIT Press / Wiley (1948) | *Cybernetics* real; falta entrada en `2.14.1`. |
| 86 | `Falta` \| `P376` | `Yamori et al. (2014)` | 2014 | Artículo científico indexado | No | `VERIFICADA CON ERRORES` | `10.1007/s11120-013-9874-6` | Real (*Photosynthesis Research* `119(1-2):101–117`); falta entrada en `2.14.1`. |
| 87 | `Falta` \| `P508` | `Zhao & Sheng (2025)` | 2025 | No verificable / Mixta | Sí | **`NO ENCONTRADA`** | `NO ENCONTRADA` | Falta en `2.14.1` y no existe artículo 2025 de Zhao & Sheng sobre CNN. |

---

## 6. Alertas Críticas para Agente 2, Agente 6 y Tribunal

### Para Agente 2 (Revisión Agronómica / Antecedentes / Estado del Arte)
- **Corregir o retirar las referencias quiméricas de antecedentes:** `Mejía Ugalde (2019)` (`P162–P167`, `P502`) carece de respaldo en UAQ y CINVESTAV y sus cifras (`±0,2 °C`) son inverificables; `Aguilar Polit (2025)` tiene URL errónea (`5412` → baterías de litio; real `5442`) y **no obtuvo tubérculos** en aeroponía (`P175`, `P367`); `Roa Delgado (2022)` es de la UNAD (no U. Distrital); y `Blas Lozano et al. (2024)` validó `24 FPS` en **tomate**, no en papa.
- **Depurar citas extrapoladas sin advertencia:** Señalar o reemplazar la extrapolación de `Flores Vargas (2020)` (lechuga aeropónica) como fuente socioeconómica de papa en La Paz (`P366`), `FAPI (2020)` (Paraguay) en papa andina (`P367`), `Brodribb & Jordan (2011)` (árbol austral *Nothofagus*), y `Gallego (2022)` (pinos y robles).
- **Retirar el origen de hardware fantasma:** `García Cortes et al. (2018)` (primer autor real: `Cárdenas Peregrino`) explica la intrusión de `DHT22` y `AirWet` en el borrador frente al hardware real (`SHT31` / `BH1750` / `DS18B20`).

### Para Agente 6 (Revisión de Formato APA 7, Redacción y Coherencia Normativa)
- **Eliminar íntegramente `BIOGRAFÍAS` (`P723`–`P737`)** y unificar todas las referencias en una sola sección `Referencias` APA 7 (evitando también el enlace suelto `repositorio` de `P745–P746`).
- **Corregir las 11 citas omitidas en `2.14.1`** (incorporar las 8 reales —`IPM Decisions`, `Redmon et al.`, `UConn`, `Way & Oren`, `Wiener`, `Yamori et al.`, y reemplazar o formalizar `Sensio`/`Smelpro`— y **suprimir** `Barreto 2022`, `Villota 2020` y `Zhao & Sheng 2025`).
- **Reparar errores APA 7 graves:** eliminar el uso de `et al.` en la lista final (`#43 Kushner`, `#56 Pereira de Freitas Neto`, `#74 Yeerjiang`), corregir los 3 DOIs/handles rotos o equivocados (`Aguilar Polit 5442`, `Chanchí-Golondrino .18470`, `Farooq & Akram` PDF oficial), restaurar coautores amputados (`Pineda Medina`, `García Cortes`/`Cárdenas Peregrino`, `Vargas Díaz`) y corregir el sufijo espurio `2022a` (`Wilches Ortiz`).

### Para el Tribunal / Defensa de Tesis (Riesgos Críticos de Desaprobación si se Mantiene `1.2.docx`)
1. **Riesgo de acusación de fabricación bibliográfica por IA:** El borrador `1.2.docx` presenta **7 referencias con signos inequívocos de alucinación o mezcla quimérica** (`Kushner 2024`, `Huamán 2017`, `Yeerjiang 2024`, `Romero Molano & Orduz Pérez 2026`, `Pérez Rojas & Cortés 2018`, `Mejía Ugalde 2019`, `Gordillo-Gaitán 2024`) que sostienen **54 citas en el texto**, más `EPN (2022) CD 14459` citada **13 veces** sin existir en `bibdigital.epn.edu.ec`. En un tribunal que verifique DOIs o repositorios al azar, el `50 %` de error en `2.14.1` más `10,53 %` no comprobable/fabricado constituye causal de observación crítica o rechazo del capítulo.
2. **Riesgo de enlaces falsos en defensa:** Si el tribunal hace clic en el enlace de `Aguilar Polit (2025)` abre una tesis de **baterías de litio**; si consulta el DOI de `Chanchí-Golondrino`, `Farooq & Akram` o `Tangarife` (`BIOGRAFÍAS`), obtiene **HTTP 404**.
3. **Inconsistencia en `Tabla 7` (YOLO):** Aunque `YOLO26` es real en 2026, el cuadro confunde el `mAP@50-95` *one-to-many* (`40,9 / 48,6 / 53,1`) con la variante sin NMS (*e2e*: `40,1 / 47,8 / 52,5`), reporta FLOPs levemente distintos (`5,4/20,7/68,2` vs. `5,5/20,9/68,4 B`) y atribuye a `YOLO11n` una latencia CPU ONNX de `~68,2 ms` cuando la tabla oficial vigente de Ultralytics reporta `56,1 ± 0,8 ms`.
