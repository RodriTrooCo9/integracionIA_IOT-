# Comparativa de Escalabilidad de Datos (CSV vs. Parquet) y Concurrencia SQLite WAL (`comparativa_datos_sqlite.md`)

**Fecha de medición:** 2026-11-13  
**Entorno:** Python `3.14.4`, `pyarrow 26.0.1`, `pandas 3.0.6`, `numpy 2.5.4`, `aiosqlite 0.22.1`, SQLite `3.46.1`  
**Datos crudos reproducibles:** [`bench_fase2_datos.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/bench_fase2_datos.json)  
**Figura asociada (300 DPI):** [`fig_bench_datos_escala.png`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/fig_bench_datos_escala.png)

---

## 1. Fidelidad de Modo Tesis por Defecto (Invariante `1x`)

Al ejecutar [`generar_dataset_agroclimatico.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/generar_dataset_agroclimatico.py) sin flags (`90` días, `1` nodo, `seed=42`, formato `csv`), la salida es **idéntica byte a byte** al archivo congelado de la tesis:
- **Filas x Columnas:** `2.160 × 16`
- **SHA-256 generado:** `2688aaef075771a8b4a0fa1ce2e07a222a92c6573f07b5706b64883e542b2b45`
- **SHA-256 original congelado:** `2688aaef075771a8b4a0fa1ce2e07a222a92c6573f07b5706b64883e542b2b45`
- **Diferencia numérica máxima:** `0.0`

---

## 2. Escalabilidad de Almacenamiento y Procesamiento (`1x` a `500x`)

Se evaluaron 4 escalas sintéticas en directorio temporal (`1x = 2.160`, `10x = 21.600`, `100x = 216.000`, `500x = 1.080.000` filas), midiendo generación, escritura, compresión (`CSV`, `Parquet Snappy`, `Parquet ZSTD`) y lectura/agregación en subprocesos aislados (`tracemalloc` + `ru_maxrss`).

### 2.1 Huella en Disco y Tiempo de Escritura

| Escala | Filas | CSV (bytes / MiB) | Parquet Snappy (bytes / MiB) | Parquet ZSTD (bytes / MiB) | Ratio CSV / ZSTD | Escritura CSV (s) | Escritura Parquet ZSTD (s) |
| :--- | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| **1x** (`1` nodo) | `2.160` | `198.857` (`0,19`) | `94.232` (`0,09`) | `78.902` (`0,08`) | **2,52x** | `0,0134` | `0,0228` |
| **10x** (`10` nodos) | `21.600` | `2.460.744` (`2,35`) | `416.291` (`0,40`) | `372.679` (`0,36`) | **6,60x** | `0,1076` | `0,0365` |
| **100x** (`100` nodos) | `216.000` | `24.602.892` (`23,46`) | `4.062.899` (`3,87`) | `3.645.759` (`3,48`) | **6,75x** | `1,0831` | `0,3443` |
| **500x** (`500` nodos) | `1.080.000` | `123.004.997` (`117,31`) | `20.220.523` (`19,28`) | `18.164.445` (`17,32`) | **6,77x** | `6,1097` | `1,7158` |

> **Conclusión de almacenamiento:** A partir de `10x`, **Parquet ZSTD reduce el tamaño en disco entre `6,60x` y `6,77x`** frente a CSV (`17,32 MiB` vs. `117,31 MiB` en `1,08 M` filas) y se escribe **`3,56x` más rápido** en `500x` (`1,72 s` vs. `6,11 s`).

### 2.2 Lectura y Agregación: Completo vs. Chunks Out-of-Core (`chunk_size = 25.000`)

| Escala | Modo | Tiempo (s) | Pico Heap `tracemalloc` (MB) | Max RSS (MB) |
| :--- | :--- | ---: | ---: | ---: |
| **1x** (`2.160`) | `csv_full` | `0,0150` | `0,850` | `141,80` |
| **1x** (`2.160`) | `csv_chunked` | `0,0329` | `0,851` | `141,80` |
| **1x** (`2.160`) | `parquet_full` | `0,0536` | `1,012` | `141,80` |
| **1x** (`2.160`) | `parquet_chunked` | `0,0647` | `0,538` | `141,80` |
| **1x** (`2.160`) | `parquet_pruned` | `0,0346` | `1,011` | `141,80` |
| **100x** (`216.000`) | `csv_full` | `0,1895` | `37,876` | `214,04` |
| **100x** (`216.000`) | `csv_chunked` | `0,4809` | `8,383` | `214,04` |
| **100x** (`216.000`) | `parquet_full` | `0,0862` | `4,341` | `214,04` |
| **100x** (`216.000`) | `parquet_chunked` | `0,2696` | **`1,723`** | `214,04` |
| **100x** (`216.000`) | `parquet_pruned` | **`0,0566`** | `4,271` | `214,04` |
| **500x** (`1.080.000`) | `csv_full` | `1,2087` | `187,788` | `506,88` |
| **500x** (`1.080.000`) | `csv_chunked` | `2,3831` | `8,399` | `485,42` |
| **500x** (`1.080.000`) | `parquet_full` | `0,3183` | `18,283` | `485,42` |
| **500x** (`1.080.000`) | `parquet_chunked` | `1,4189` | **`1,727`** | `485,42` |
| **500x** (`1.080.000`) | `parquet_pruned` | **`0,2811`** | `18,279` | `485,42` |

> **Hallazgos clave de RAM y latencia (`500x`, `1.080.000` filas):**
> 1. **Velocidad máxima (`parquet_pruned`):** `0,2811 s` frente a `1,2087 s` de `csv_full` (**`4,30x` más rápido**).
> 2. **Memoria constante O(1) (`parquet_chunked`):** el pico de heap Python se mantiene plano en **`1,71–1,73 MB`** desde `10x` hasta `500x` (**`108,7x` menos memoria trazada** que `csv_full` = `187,79 MB`), habilitando el procesamiento de datasets mayores a la RAM física disponible (`6,92 GiB` en el host).
> 3. **Verificador anti-fuga (`verificar_fuga_temporal`):** audita `1.080.000` filas (`500` nodos) en **`1,2287 s`** confirmando orden cronológico estricto y `0` solapamientos `train`/`val`/`test`.

---

## 3. Prueba de Estrés Concurrente SQLite WAL (`8` Escritores + `4` Lectores)

Se ejecutaron `12` procesos paralelos (`8` escritores × `30` inserciones en `auditoria_control_pid` + `4` lectores × `40` consultas `obtener_ultimo_setpoint` = `400` operaciones simultáneas tras una barrera de sincronización) sobre una base temporal en `/tmp/`:

| Configuración SQLite | Escrituras OK / Total | Lecturas OK / Total | Tasa Errores `database is locked` | Errores en Escritura | Throughput (ops/s) | Latencia p50 / p95 / p99 (ms) |
| :--- | :---: | :---: | :---: | :---: | ---: | :---: |
| **Antes A:** `journal_mode=DELETE`, `busy_timeout=0`, `timeout=0` | `18 / 240` | `114 / 160` | **`67,00%`** | `92,50%` | `49,57` | `1,69 / 3,61 / 4,81` |
| **Antes B:** `journal_mode=WAL`, `busy_timeout=0`, `timeout=0` | `159 / 240` | `157 / 160` | **`21,00%`** | `33,75%` | `96,47` | `1,95 / 7,21 / 12,05` |
| **Después (`DatabaseService`):** `WAL` + `busy_timeout=5000` + `synchronous=NORMAL` + `foreign_keys=ON` + `timeout=20.0` | **`240 / 240`** | **`160 / 160`** | **`0,00%`** | **`0,00%`** | **`105,68`** | `4,59 / 15,18 / 26,08` |

> **Resultado de endurecimiento SQLite:** Activar `WAL` por sí solo no basta cuando varios procesos escriben simultáneamente (`21,0%` de fallos con `busy_timeout=0`). Al combinar `PRAGMA busy_timeout = 5000`, `PRAGMA journal_mode = WAL`, `PRAGMA synchronous = NORMAL` y `timeout = 20.0` en [`database.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/services/database.py), la tasa de errores `database is locked` cae de **`67,0%` / `21,0%` a `0,0%` (`400/400` operaciones exitosas)** duplicando el throughput efectivo (`49,57 -> 105,68 ops/s`).
