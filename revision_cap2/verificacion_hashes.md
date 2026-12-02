# Verificación Criptográfica de Integridad (`verificacion_hashes.md`)

**Propósito:** Garantizar la regla de solo lectura absoluta sobre los archivos de la tesis antes de iniciar la auditoría del Capítulo II (FASE 1) y verificar al cierre (FASE 4 — Consolidación Final) que ningún archivo original fue editado, movido ni sobrescrito.

**Fecha de línea base inicial:** 2026-11-18  
**Fecha de verificación final (FASE 4):** 2026-11-18 21:24 -04  

| Archivo | Tamaño (bytes) | SHA-256 Inicial | SHA-256 Final | Estado |
| :--- | ---: | :--- | :--- | :---: |
| `/home/rodrigo/Desktop/IOTtesis/thesis/borrador/TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx` | 1250914 | `6d948e51776d94a5fe6cf8b6a51394e0b78ecac00408d96a5c2b2f063df1fc49` | `6d948e51776d94a5fe6cf8b6a51394e0b78ecac00408d96a5c2b2f063df1fc49` | IDÉNTICO / OK |
| `/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/TG-I_Tesis_alvaro_rodrigo_PROPUESTA_UNIFICADA.docx` | 2476377 | `157aff3f2213cdc2f6ac735b1314c29bb5dedddda11a45a8bb79c48c1ce398b7` | `157aff3f2213cdc2f6ac735b1314c29bb5dedddda11a45a8bb79c48c1ce398b7` | IDÉNTICO / OK |
| `/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/capitulo_02_marco_teorico_PROPUESTA.docx` | 1351871 | `a5faf8c562bd138dc8c2743f0c4a9142e621e5ee96a7a5351fd3a67d01d70b86` | `a5faf8c562bd138dc8c2743f0c4a9142e621e5ee96a7a5351fd3a67d01d70b86` | IDÉNTICO / OK |
| `/home/rodrigo/Desktop/IOTtesis/thesis/propuesta_cap2/capitulo_02_marco_teorico_PROPUESTA.md` | 59998 | `1686d42bcee5379cdd59ca268ee3f5b34cf83b303fb07b7255199ea995f06519` | `1686d42bcee5379cdd59ca268ee3f5b34cf83b303fb07b7255199ea995f06519` | IDÉNTICO / OK |
| `/home/rodrigo/Desktop/IOTtesis/tesis/Tesis_Capitulos_I_II_III_APA7.docx` | 7542073 | `8cdc01b7c8d74aa87ae803cdfde454d3a5a00b127f1ebe21ae84356c3fdf138a` | `8cdc01b7c8d74aa87ae803cdfde454d3a5a00b127f1ebe21ae84356c3fdf138a` | IDÉNTICO / OK |
| `/home/rodrigo/Desktop/IOTtesis/tesis/cap2_marco_teorico.md` | 74293 | `a76173122f016ad222dca4d9cb629e91a8b81154e62b57577016cb939d81671f` | `a76173122f016ad222dca4d9cb629e91a8b81154e62b57577016cb939d81671f` | IDÉNTICO / OK |
| `/home/rodrigo/Downloads/guia-orientadora-talleres-grado-paneles 2-26.pdf` | 1014533 | `02dae2bb13ae9ee72de6eb2b289587a5bd76f47204c2ed2a5059936aa7bc87b4` | `02dae2bb13ae9ee72de6eb2b289587a5bd76f47204c2ed2a5059936aa7bc87b4` | IDÉNTICO / OK |

**Resultado de verificación final:** `7/7` archivos verificados intactos (`IDÉNTICO / OK`). Se confirma que el borrador oficial auditado `TG-I Tesis alvaro rodrigo de la barra velasco 1.2.docx` conserva exactamente su hash SHA-256 original `6d948e51776d94a5fe6cf8b6a51394e0b78ecac00408d96a5c2b2f063df1fc49`.
