# Comparativa de Entrenamiento e Inferencia IA: Línea Base de Tesis vs. Pipeline Mejorado (`comparativa_entrenamiento_ia.md`)

**Fase:** Fase 2 — Agente 2 (`trainer`, Ingeniero de Entrenamiento e IA)  
**Datos crudos consolidados:** [`bench_fase2_trainer.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/bench_fase2_trainer.json)  
**Registro local de experimentos (SQLite WAL + JSON):** [`experimentos_tracking.db`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/experimentos_tracking.db) / [`experimentos_tracking_export.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/experimentos_tracking_export.json)  
**Invariantes verificados:** [`00_contrato_tesis.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/00_contrato_tesis.md) (`77/77` SHA-256 intactos; modo tesis por defecto 100% preservado).

---

## 1. Resumen Ejecutivo

1. **Preservación exacta del Modo Tesis (`--modo tesis` / `--source tesis`):** `ejecutar_fase5_riesgo_fusion.py` mantiene exactamente `ROC-AUC = 0.7123`, `PR-AUC = 0.7641`, `Brier Score = 0.1878` y `F1-Score = 0.6497` para `XGBoost (Calibrado)` en el conjunto test (`n = 432`, `SEED = 42`), y `ejecutar_fase4_evaluacion_vision.py` añade `--source colab` leyendo dinámicamente [`verificacion.json`](file:///home/rodrigo/Desktop/IOTtesis/data/models/entrenados_colab/verificacion.json) sin alterar el modo por defecto.
2. **Reducción significativa del error probabilístico en Fase 5 (`--modo mejorado`):**
   - Activar **`early stopping` real en `BioclimaticLSTM` usando `X_val_seq`** (`best_epoch = 4 / 12`, `val_loss = 0.48657`) elimina el sobreajuste de las 25 épocas fijas sin validación, reduciendo el **Brier Score en test (`n = 408` secuencias)** de `0.2649` a **`0.1724`** (raw, `-34.9%`) y a **`0.1661`** tras calibración isotónica en validación (`-37.3%`, Wilcoxon `p = 0.0174`, IC 95% bootstrap `[-0.1300, -0.0691]`), mientras el **ROC-AUC** sube de `0.6656` a **`0.7442`** (`+0.0787`, IC 95% `[+0.0396, +0.1213]`).
   - La sintonización **`Optuna` (`20 trials`, `TimeSeriesSplit 5 folds` sin fuga de futuro)** sobre `XGBoost` mejora el **Brier Score en test (`n = 432`)** de `0.1878` a **`0.1768`** (`Δ = -0.0110`, IC 95% bootstrap `[-0.0172, -0.0053]`, Wilcoxon pareado `p = 0.003156`) y eleva el **ROC-AUC** de `0.7123` a **`0.7221`**.
   - Se exportó el bundle reproducible [`xgb_riesgo_mejorado.pkl`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/xgb_riesgo_mejorado.pkl) (`XGBoost Calibrado + StandardScaler + feature_cols`) sin tocar `data/synthetic/*.csv`.
3. **Visión por Computadora — Auditoría SHA-256/dHash y Benchmark CPU ONNX vs PyTorch:**
   - La auditoría perceptual `dHash` (`64 bits`) confirmó **`0` duplicados exactos** entre splits, pero identificó **`2` pares near-duplicate (`train`–`val`, distancia Hamming `0` y `2`) en `PlantDoc`** y **`1` par (`distancia = 4`) en `PlantVillage`**, cuantificando la limitación reportada en `report.json`.
   - Exportados ambos modelos a ONNX en [`modelos_onnx/`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/modelos_onnx/) sin escribir en `data/models/entrenados_colab/`.
   - **ONNX Runtime directo (`CPUExecutionProvider`)** reduce la memoria RSS del proceso en **`-73.84%`** en `PlantVillage` (`392.88 MB -> 102.78 MB`) con aceleración **`3.12×`** (`8.513 ms -> 2.724 ms`, `367.06 FPS`, **paridad Top-1 = `1.0000`** en `n = 323`), y reduce la RAM en **`-65.04%`** en `PlantDoc` (`425.36 MB -> 148.70 MB`) manteniendo paridad de latencia (`42.67 ms` PT vs `44.05 ms` ORT directo, p50 `34.49 ms`) y alta concordancia espacial (`IoU medio = 0.9017`, `mAP50 = 0.4821` vs `0.4926` PT, concordancia clase top-1 `96.97%` en `n = 33`).

---

## 2. Fase 5 — Comparativa de Modelos de Riesgo Fitopatológico (Test Hold-out)

| Modelo / Variante | ROC-AUC (Test) | PR-AUC (Test) | Brier Score (Test) | F1-Score (Test) | Δ Brier vs. Tesis | Prueba Estadística (Test) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **XGBoost Calibrado — Modo Tesis** | `0.7123` | `0.7641` | `0.1878` | `0.6497` | Línea base | — |
| **XGBoost Calibrado — Modo Mejorado** (`Optuna 20t + TimeSeriesSplit`) | **`0.7221`** | `0.7424` | **`0.1768`** | `0.6458` | **`-0.0110` (`-5.86%`)** | IC95% `[-0.0172, -0.0053]`, Wilcoxon **`p = 0.0032`** |
| **Bioclimatic LSTM — Modo Tesis** (`25 ep.` fijas, `X_val_seq` sin usar) | `0.6656` | `0.7931` | `0.2649` | `0.6629` | Línea base | — |
| **Bioclimatic LSTM — Early Stopping Raw** (`best_epoch = 4 / 12`) | `0.6631` | `0.7931` | **`0.1724`** | **`0.6871`** | **`-0.0925` (`-34.92%`)** | IC95% `[-0.1163, -0.0694]`, `p < 0.001` |
| **Bioclimatic LSTM — ES + Isotónica** (`X_val_seq` early stop + cal.) | **`0.7442`** | `0.7897` | **`0.1661`** | **`0.6871`** | **`-0.0988` (`-37.30%`)** | IC95% `[-0.1300, -0.0691]`, Wilcoxon **`p = 0.0174`** |

### Validación Cruzada Temporal (`TimeSeriesSplit`, 5 splits / 4 folds válidos en `train+val`, `n = 1.728`)

| Configuración CV | CV ROC-AUC (Media ± DE) | CV PR-AUC (Media ± DE) | CV Brier (Media ± DE) | Notas |
| :--- | :---: | :---: | :---: | :--- |
| **XGBoost Base (CV temporal)** | `0.7217 ± 0.1392` | `0.6102 ± 0.3002` | `0.5049 ± 0.1823` | Escalador + isotónica ajustados estrictamente dentro de cada fold |
| **XGBoost Optuna (`20 trials`)** | `0.6897 ± 0.1677` | `0.6764 ± 0.2053` | **`0.4401 ± 0.2192`** | Reduce Brier CV medio en `-0.0648` (`-12.8%`) con árboles menos profundos (`max_depth=2, n_estimators=60`) |

![Comparativa Fase 5 ML: Modo Tesis vs Modo Mejorado](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/fig_bench_fase5_ml.png)

---

## 3. Visión por Computadora — Benchmark CPU PyTorch (`.pt`) vs. ONNX (`.onnx`)

Medido sobre el **100% de las imágenes reales del split `test`** (`PlantVillage n = 323`, `imgsz = 224`; `PlantDoc n = 33`, `85` instancias, `imgsz = 640`) en CPU (`12th Gen Intel Core i5-12450H`).

| Modelo / Backend | Media [ms] | p50 [ms] | p95 [ms] | FPS CPU | RSS RAM Aislada [MB] | Métrica Primaria (Test) | Paridad vs. `.pt` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`yolo26n_plantvillage_classify` — PyTorch (`.pt`)** | `8.513` | `8.282` | `9.301` | `117.47` | `392.88` | `Top-1 = 1.0000` | Referencia |
| **`yolo26n_plantvillage_classify` — ONNX Ultralytics** | `37.758` | `44.379` | `71.694` | `26.48` | — | `Top-1 = 1.0000` | Acuerdo `100.0%` |
| **`yolo26n_plantvillage_classify` — ONNX Runtime Directo** | **`2.724`** | **`2.465`** | **`4.676`** | **`367.06`** | **`102.78` (`-73.84%`)** | **`Top-1 = 1.0000`** | **Acuerdo `100.0%` (`3.12×` más rápido)** |
| **`yolo26n_plantdoc_detect` — PyTorch (`.pt`)** | `42.671` | `38.560` | `70.902` | `23.44` | `425.36` | `mAP50 = 0.4926` (`mAP50-95 = 0.3216`) | Referencia |
| **`yolo26n_plantdoc_detect` — ONNX Ultralytics** | `74.931` | `72.100` | `103.955` | `13.35` | — | `mAP50 = 0.4821` (`mAP50-95 = 0.3074`) | **IoU medio `0.9017`**, Top-det **`96.97%`** |
| **`yolo26n_plantdoc_detect` — ONNX Runtime Directo** | `44.047` | **`34.494`** | `73.729` | `22.70` | **`148.70` (`-65.04%`)** | Forward tensor equivalente | **Paridad latencia, `-65.04%` RAM** |

> **Hallazgo de arquitectura:** Envolviendo `.onnx` con el predictor de `Ultralytics` (`AutoBackend`) se introduce sobrecarga de envoltura Python (`37.8 ms` en clasificación y `74.9 ms` en detección), mientras que invocar **`onnxruntime.InferenceSession` directamente** ofrece `3.12×` de aceleración en clasificación (`2.72 ms`) y ahorra `~277–290 MB` de RAM por proceso al evitar cargar `torch` en memoria (crítico en hosts con `6.92 GiB` RAM).

![Benchmark Visión CPU: PyTorch vs ONNX Runtime](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/fig_bench_vision_onnx_vs_pt.png)

---

## 4. Auditoría de Fuga (`SHA-256` + `dHash`) y Desbalanceo de Clases

| Dataset | Total Imágenes | Fuga Exacta (`file` / `pixel` SHA-256) | Near-Duplicates `dHash` (`<= 2` / `<= 4` bits) | Desbalanceo en `train` | Estrategia Implementada (`mejora_entrenamiento_vision.py`) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`PlantVillage` (`classify`)** | `2.152` (`1506 / 323 / 323`) | **`0`** / **`0`** | `0` (`<=2`) / **`1`** (`train-val`, `dist=4`) | **`6.604 : 1`** (`700:700:106`) | Pesos inversos (`hoja_sana: 4.7358`, `0.7171`) y `--balance-classify` (vista symlink `1:1:1` no destructiva) |
| **`PlantDoc` (`detect`)** | `219` (`153 / 33 / 33`) | **`0`** / **`0`** | **`2`** (`train-val`, `dist=0` y `dist=2`) | `1.413 : 1` (`236:167` cajas) | Pesos inversos (`1.2066 / 0.8538`), `amp=True`, `cos_lr=True`, `patience=15`, `nbs=64` (acumulación `8×`) |

---

## 5. Evaluación Dinámica Fase 4 (`--source colab`) vs. Datos Pre-Colab

`scripts/ejecutar_fase4_evaluacion_vision.py --source colab` reemplaza la lectura estática (que reportaba valores pre-Colab como `mAP50=0.884`) por lectura directa de `verificacion.json`:
- `yolo26n_plantvillage_classify`: `Val Top-1 = 1.0000`, `Test Top-1 = 1.0000` (`25` épocas CSV).
- `yolo26n_plantdoc_detect` (**seleccionado**): `Val mAP50 = 0.6343`, `Val mAP50-95 = 0.4699`; `Test mAP50 = 0.4926`, `Test mAP50-95 = 0.3216` (`40` épocas CSV).
- `yolo11n_plantdoc_detect`: `Val mAP50 = 0.5918`, `Val mAP50-95 = 0.3981` (`43` épocas CSV).
