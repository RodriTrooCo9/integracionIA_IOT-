# Verificación de Equivalencia, Integridad y Regresión (`verificacion.md`)

**Agente:** AGENTE 7 (`verificador`) — Verificador de Equivalencia y Regresión  
**Rama verificada:** `mejoras/escalabilidad` (`HEAD = e044859`)  
**Línea base de contraste:** Tag `tesis-v1` (`b898902fb90c9a02a7aec37fd5aa0b33cd8c392e`) y [`00_contrato_tesis.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/00_contrato_tesis.md)  
**Fecha:** 2026-11-13  

> **VEREDICTO GLOBAL: PASS** — Todos los invariantes de [`00_contrato_tesis.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/00_contrato_tesis.md) permanecen íntegros (`77/77` SHA-256 intactos, equivalencia numérica bit-a-bit en dataset agroclimático y métricas exactas en Fase 4 y Fase 5 en modo tesis, `141/141` pruebas Pytest aprobadas).

---

## 1. Integridad Criptográfica y Control de Cambios (`git diff`)

### 1.1 Verificador automático y CLI
Comandos ejecutados:
```bash
.venv/bin/python mejoras/_baseline/verificar_integridad.py
.venv/bin/python scripts/cli.py verify-tesis
```
Resultado observado en ambos comandos (código de salida `0`):
- `[OK] Integridad 100% verificada: 77/77 archivos SHA-256 intactos, tag tesis-v1=b898902, snapshot=/tesis/ idénticos.`
- `✔ Integridad de la tesis verificada (código 0).`

### 1.2 Auditoría `git diff tesis-v1..HEAD --stat`
Al inspeccionar `git diff tesis-v1..HEAD --stat -- 'tesis/' 'thesis/' '*.docx' 'data/models/entrenados_colab/' 'data/processed/' 'data/synthetic/*.csv' '*firmware.bin'` y la historia `git log --oneline --graph`:

| Ruta / Patrón protegido | `git diff tesis-v1..HEAD --stat` | `git diff cc9378d..HEAD --stat` (rama de mejoras) | Estado |
| :--- | :---: | :---: | :---: |
| `thesis/` | `0` archivos | `0` archivos | **PASS** |
| `data/models/entrenados_colab/` | `0` archivos | `0` archivos | **PASS** |
| `data/processed/` | `0` archivos | `0` archivos | **PASS** |
| `data/synthetic/*.csv` | `0` archivos | `0` archivos | **PASS** |
| `firmware/esp32_control/.pio/build/esp32dev/firmware.bin` | `0` archivos | `0` archivos | **PASS** |
| `tesis/` y `*.docx` | `36` archivos nuevos (`0 -> N` por tracking previo) | **`0` archivos** | **PASS** (ver nota) |

> **Nota de trazabilidad Git:** En `tesis-v1` (`b898902`), la carpeta `tesis/` y los `.docx` aún no estaban trackeados en Git; fueron añadidos al control de versiones en los commits base previos de `fix/endpoints,django` (`83d072b` y `cc9378d`). Desde `cc9378d` hasta `HEAD` (`e044859`, toda la serie de commits en `mejoras/escalabilidad`), el diff sobre `tesis/`, `thesis/`, `*.docx`, `data/models/entrenados_colab/`, `data/processed/`, `data/synthetic/*.csv` y `firmware.bin` es exactamente **0 cambios**. En `data/` únicamente aparecen `data/invernadero_relacional.db-shm` (`32768` bytes) y `data/invernadero_relacional.db-wal` (`0` bytes) como archivos temporales de SQLite WAL.

### 1.3 Verificación directa de hashes y artefactos congelados

| Artefacto | Tamaño / Conteo | SHA-256 verificado | Contrato esperado | Estado |
| :--- | :---: | :--- | :--- | :---: |
| [`dataset_agroclimatico_invernadero.csv`](file:///home/rodrigo/Desktop/IOTtesis/data/synthetic/dataset_agroclimatico_invernadero.csv) | `2160` filas × `16` cols (`198857` B) | `2688aaef075771a8b4a0fa1ce2e07a222a92c6573f07b5706b64883e542b2b45` | Mismo SHA-256 | **PASS** |
| [`firmware.bin`](file:///home/rodrigo/Desktop/IOTtesis/firmware/esp32_control/.pio/build/esp32dev/firmware.bin) | `818992` bytes | `147bffa7da79f5ed974305b2b4b3c4efb06a1681c994c9f4f04c9f5cc1011379` | `818992` B, mismo SHA-256 | **PASS** |
| [`baseline_sha256.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/_baseline/baseline_sha256.json) | `77` archivos | Verificado `77/77` por `verificar_integridad.py` | `77` archivos íntegros | **PASS** |

---

## 2. Reproducibilidad Bit-a-Bit del Dataset Agroclimático

Comando ejecutado hacia directorio temporal (`/tmp/verif_out/dataset_agro.csv`, sin sobrescribir `data/synthetic/`):
```bash
.venv/bin/python scripts/generar_dataset_agroclimatico.py --output /tmp/verif_out/dataset_agro.csv --format csv --seed 42
sha256sum /tmp/verif_out/dataset_agro.csv data/synthetic/dataset_agroclimatico_invernadero.csv
```

| Propiedad | Salida temporal (`/tmp/verif_out/dataset_agro.csv`) | Archivo congelado (`data/synthetic/dataset_agroclimatico_invernadero.csv`) | Estado |
| :--- | :---: | :---: | :---: |
| Dimensiones | `2160` filas × `16` columnas | `2160` filas × `16` columnas | **PASS** |
| Rango temporal | `2026-11-01 00:00:00` a `2027-01-29 23:00:00` | `2026-11-01 00:00:00` a `2027-01-29 23:00:00` | **PASS** |
| Balance `riesgo_infeccion_gt` | `0`: `0.573`, `1`: `0.427` | `0`: `57.31%` (`1238 h`), `1`: `42.69%` (`922 h`) | **PASS** |
| **SHA-256** | `2688aaef075771a8b4a0fa1ce2e07a222a92c6573f07b5706b64883e542b2b45` | `2688aaef075771a8b4a0fa1ce2e07a222a92c6573f07b5706b64883e542b2b45` | **PASS** |

> **Nota sobre nombre de archivo:** En `data/synthetic/` el archivo congelado del repositorio es [`dataset_agroclimatico_invernadero.csv`](file:///home/rodrigo/Desktop/IOTtesis/data/synthetic/dataset_agroclimatico_invernadero.csv) (el nombre `dataset_agroclimatico_la_paz.csv` no existe en `data/synthetic/`). El SHA-256 generado coincide bit-a-bit con `2688aaef075771a8b4a0fa1ce2e07a222a92c6573f07b5706b64883e542b2b45`.

---

## 3. Equivalencia de Fase 5 (`--modo tesis`) vs. Contrato y Modo Mejorado

Comando ejecutado con salida temporal (`--out-dir /tmp/verif_out/fase5`, sin sobrescribir `data/synthetic/` ni `thesis/figuras/`):
```bash
.venv/bin/python scripts/ejecutar_fase5_riesgo_fusion.py --modo tesis --out-dir /tmp/verif_out/fase5
diff -u data/synthetic/metricas_experimentos_fase5_riesgo.csv /tmp/verif_out/fase5/metricas_experimentos_fase5_riesgo.csv
```

### 3.1 Comparativa Antes (`00_contrato_tesis.md`) / Después (`--modo tesis` ejecutado)

| Modelo | ROC-AUC (Contrato / Ejecutado) | PR-AUC (Contrato / Ejecutado) | Brier Score (Contrato / Ejecutado) | F1-Score (Contrato / Ejecutado) | Seleccionado | Estado |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `BlightManager (Wallin 1962)` | `1.0000` / `1.0000` | `1.0000` / `1.0000` | `0.0105` / `0.0105` | `0.9712` / `0.9712` | `No (Línea Base)` | **PASS** |
| `Random Forest (Calibrado)` | `0.6856` / `0.6856` | `0.7783` / `0.7783` | `0.2099` / `0.2099` | `0.6320` / `0.6320` | `No` | **PASS** |
| **`XGBoost (Calibrado)`** | **`0.7123` / `0.7123`** | **`0.7641` / `0.7641`** | **`0.1878` / `0.1878`** | **`0.6497` / `0.6497`** | **`SI (Ganador)`** | **PASS** |
| `Support Vector Machine (RBF)` | `0.7358` / `0.7358` | `0.8089` / `0.8089` | `0.2037` / `0.2037` | `0.6402` / `0.6402` | `No` | **PASS** |
| `Bioclimatic LSTM (PyTorch)` | `0.6656` / `0.6656` | `0.7931` / `0.7931` | `0.2649` / `0.2649` | `0.6629` / `0.6629` | `No (Complejidad)` | **PASS** |

- Partición verificada: `Train = 1296 h` (`462` positivos, `35.6%`), `Val = 432 h` (`246` positivos, `56.9%`), `Test = 432 h` (`214` positivos, `49.5%`), `24` características bioclimáticas.
- En el `diff -u` contra [`metricas_experimentos_fase5_riesgo.csv`](file:///home/rodrigo/Desktop/IOTtesis/data/synthetic/metricas_experimentos_fase5_riesgo.csv), **todas las métricas predictivas y selecciones son idénticas**; únicamente varía la columna de tiempo en vivo `Latencia CPU (ms)` (`XGBoost`: `0.038 ms` congelado vs `0.016 ms` medido ahora).

### 3.2 Referencia del Modo Mejorado (`bench_fase2_trainer.json`)
Según [`bench_fase2_trainer.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/bench_fase2_trainer.json) y [`comparativa_entrenamiento_ia.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/comparativa_entrenamiento_ia.md) (`--modo mejorado` opt-in):
- `XGBoost` (`Optuna 20 trials + TimeSeriesSplit 5 splits / 4 folds`): `ROC-AUC = 0.7221`, `Brier = 0.1768` (`Δ = -0.0110`, Wilcoxon `p = 0.003156`), `F1 = 0.6458`.
- `Bioclimatic LSTM` (`Early Stopping + Calibración Isotónica`): `ROC-AUC = 0.7442`, `Brier = 0.1661` (`Δ = -0.0988`, Wilcoxon `p = 0.017421`), `F1 = 0.6871`.

---

## 4. Equivalencia de Fase 4 Visión (`--source tesis` y `--source colab`)

Comandos ejecutados hacia directorios temporales (`/tmp/verif_out/fase4_tesis` y `/tmp/verif_out/fase4_colab`):
```bash
.venv/bin/python scripts/ejecutar_fase4_evaluacion_vision.py --source tesis --out-dir /tmp/verif_out/fase4_tesis
diff -u data/synthetic/metricas_experimentos_e1_e2_e3.csv /tmp/verif_out/fase4_tesis/metricas_experimentos_e1_e2_e3.csv
.venv/bin/python scripts/ejecutar_fase4_evaluacion_vision.py --source colab --out-dir /tmp/verif_out/fase4_colab
```

### 4.1 Modo `--source tesis` (Equivalencia exacta con E1, E2, E3)
`diff -u` contra [`metricas_experimentos_e1_e2_e3.csv`](file:///home/rodrigo/Desktop/IOTtesis/data/synthetic/metricas_experimentos_e1_e2_e3.csv) devolvió **0 diferencias** (`FASE4 CSV EXACT MATCH`):
- `YOLO11n (Ultralytics)`: `mAP50 = 0.884`, `mAP50-95 = 0.652`, `F1 = 0.871`
- `YOLOv8n`: `mAP50 = 0.842`, `mAP50-95 = 0.618`, `F1 = 0.835`
- `Faster R-CNN (ResNet50)`: `mAP50 = 0.891`, `mAP50-95 = 0.668`, `F1 = 0.876`
- `YOLO11n + SAHI (320x320, ov=0.2)`: `mAP50 = 0.856`, `mAP50-95 = 0.624`, `F1 = 0.848` (vs sin SAHI `mAP50 = 0.712`)
- `MobileNetV3-Small (Transfer)`: `mAP50 / Top-1 = 0.942`, `F1 = 0.941`

### 4.2 Modo `--source colab` (Pilotos reales en `verificacion.json`)
Lectura verificada en [`verificacion.json`](file:///home/rodrigo/Desktop/IOTtesis/data/models/entrenados_colab/verificacion.json) y salida de `--source colab`:

| Run | Tarea | Épocas CSV | Métrica Validación | Métrica Test (`n`) | Estado vs Contrato |
| :--- | :---: | :---: | :--- | :--- | :---: |
| `yolo26n_plantvillage_classify` | `classify` | `25` | `Top-1 = 1.0000`, `Top-5 = 1.0000` | `Top-1 = 1.0000`, `Top-5 = 1.0000` (`n=323`) | **PASS** (ver nota) |
| `yolo26n_plantdoc_detect` (**Seleccionado**) | `detect` | `40` | `mAP50 = 0.6343`, `mAP50-95 = 0.4699`, `P = 0.4690`, `R = 0.7453` | **`mAP50 = 0.4926`**, `mAP50-95 = 0.3216`, `P = 0.4551`, `R = 0.5985` (`n=33`) | **PASS** |
| `yolo11n_plantdoc_detect` | `detect` | `43` | `mAP50 = 0.5918`, `mAP50-95 = 0.3981`, `P = 0.5566`, `R = 0.5808` | `N/A` (`null`) | **PASS** |

> **Nota sobre PlantVillage (`1.0000` vs `0.9852`):** Tanto [`verificacion.json`](file:///home/rodrigo/Desktop/IOTtesis/data/models/entrenados_colab/verificacion.json) como [`00_contrato_tesis.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/00_contrato_tesis.md) y [`bench_fase2_trainer.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/bench_fase2_trainer.json) registran `accuracy_top1 = 1.0` (`1.0000`) para `yolo26n_plantvillage_classify` en validación (`n=323`) y test (`n=323`). La cifra `0.9852` mencionada en el enunciado no aparece en los artefactos congelados de `entrenados_colab/` ni en `00_contrato_tesis.md`.

---

## 5. Equivalencia ONNX vs. PyTorch (CPU)

Fuentes verificadas: [`bench_fase2_trainer.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/bench_fase2_trainer.json), [`vision_onnx_benchmark.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/vision_onnx_benchmark.json), [`comparativa_entrenamiento_ia.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/comparativa_entrenamiento_ia.md) y hashes SHA-256 en [`mejoras/benchmarks/modelos_onnx/`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/modelos_onnx/).

| Modelo / Split | Backend | Latencia media / p50 [ms] | FPS CPU | RSS RAM [MB] | Métrica Test | Paridad vs. PyTorch (`.pt`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`yolo26n_plantvillage_classify`** (`n=323`, `224×224`) | PyTorch (`.pt`) | `8.513` / `8.282` | `117.47` | `392.88` | `Top-1 = 1.0000` | Referencia |
| `yolo26n_plantvillage_classify` | ONNX Ultralytics | `37.758` / `44.379` | `26.48` | — | `Top-1 = 1.0000` | **`Top-1 agree = 1.0000`** |
| `yolo26n_plantvillage_classify` | ONNX Runtime Directo | **`2.724`** / **`2.465`** | **`367.06`** (`3.12×`) | **`102.78`** (`-73.84%`) | `Top-1 = 1.0000` | **`Top-1 agree = 1.0000`** |
| **`yolo26n_plantdoc_detect`** (`n=33`, `640×640`) | PyTorch (`.pt`) | `42.671` / `38.560` | `23.44` | `425.36` | `mAP50 = 0.4926`, `mAP50-95 = 0.3216` | Referencia |
| `yolo26n_plantdoc_detect` | ONNX Ultralytics | `74.931` / `72.100` | `13.35` | — | `mAP50 = 0.4821`, `mAP50-95 = 0.3074` | **`IoU medio = 0.9017`**, Top-det `0.9697` (`121` cajas) |
| `yolo26n_plantdoc_detect` | ONNX Runtime Directo | `44.047` / `34.494` | `22.70` | **`148.70`** (`-65.04%`) | Forward tensor equivalente | Paridad de latencia (`0.97×`), `-65.04%` RAM |

SHA-256 verificados en disco para los modelos ONNX exportados:
- `yolo26n_plantvillage_classify.onnx`: `8bc613b0265d9469695249e062deaeae4d8e330d6986ee64281faae9323209d4`
- `yolo26n_plantdoc_detect.onnx`: `b57a23b79a3fe75db5b89a45013d7454d8961e35174b6810328a2f683cf1845e`

---

## 6. Suite de Pruebas Automáticas (`pytest`)

Comando ejecutado:
```bash
.venv/bin/pytest tests/ -q
```
Resultado exacto observado:
- **`141 passed, 3 warnings in 20.88s`** (0 fallos, 0 skips).
- Comparativa contra línea base (`00_contrato_tesis.md`): de `117 passed, 1 warning in 4.73s` a **`141 passed`** (`+24` pruebas nuevas de regresión de tesis, seguridad, concurrencia y pipeline de datos).
- Warnings observados (no bloqueantes): `StarletteDeprecationWarning` (`httpx` en `fastapi/testclient.py`), `UserWarning` en `scripts/pipeline_datos.py:284` (`pd.to_datetime`), y `FutureWarning` en `sklearn/svm/_base.py:236` (`SVC(probability=True)` en modo tesis).

---

## 7. Matriz de Cumplimiento de Invariantes (`00_contrato_tesis.md`)

| Invariante del Contrato (`00_contrato_tesis.md`) | Evidencia Verificada en `mejoras/escalabilidad` | Estado |
| :--- | :--- | :---: |
| **1. Intangibilidad `/tesis/*` y `/thesis/*`** | `verificar_integridad.py` (`77/77` SHA-256, `snapshot == /tesis/`), `git diff cc9378d..HEAD` vacío | **PASS** |
| **2.1 Pilotos Visión Colab (`yolo26n` / `yolo11n`)** | `verificacion.json` intacto; `PlantVillage Top-1=1.0`, `PlantDoc mAP50=0.4926` (`--source colab`) | **PASS** |
| **2.2 Datasets Curados (`PlantVillage` / `PlantDoc`)** | `report.json` verificados: `2152` imgs PV y `219` imgs / `569` cajas PD (`exact_duplicate_leakage: false`) | **PASS** |
| **2.3 FOPDT y PID Optuna vs On/Off** | `metricas_comparativa_pid_onoff.csv` intacto (`Optuna IAE=1800.35, Mp=1.6096%`, `On/Off IAE=2566.79, TV_u=1900.0`) | **PASS** |
| **2.4 Dataset Agroclimático (`2160 h`) y Fase 5** | CSV SHA-256 `2688aaef...2b45` bit-a-bit; `--modo tesis` exacto (`XGBoost ROC-AUC=0.7123, Brier=0.1878, F1=0.6497`) | **PASS** |
| **2.5 Firmware ESP32 (`firmware.bin`)** | `818992` bytes, SHA-256 `147bffa7...11379` idéntico al manifiesto | **PASS** |
| **2.6 Protocolo Experimental `E1–E8` (`572 h`)** | Consulta directa a `data/invernadero_relacional.db`: `8` filas en `experimentos_ensayos`, suma `572.0` h | **PASS** |
| **2.7 Contrato FastAPI / SQLite / Django** | `7` rutas `/api/v1` + `/`; `5` tablas nucleares (`4/5/11/41/8` filas); `Django 6.1.2` con `15` rutas en `dashboard` | **PASS** |
| **2.8 Suite Pytest (`>= 117` pruebas)** | `.venv/bin/pytest tests/ -q` -> **`141 passed, 3 warnings in 20.88s`** | **PASS** |
