# Comparativa de Calidad, Cobertura, Seguridad y CI/CD (Fase 3)

**Fecha:** 2026-11-13  
**Rama / Scope:** `mejoras/escalabilidad` (Fase 3 — QA, Seguridad, Regresión y CI)  
**Datos medidos:** [`bench_fase3_calidad.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/bench_fase3_calidad.json)  
**Integridad de tesis:** `[OK] 77/77 archivos SHA-256 intactos, tag tesis-v1=b898902` (`verificar_integridad.py`)

---

## 1. Resumen Comparativo Antes vs. Después (Pytest + Cobertura)

| Métrica | Antes (13 suites base) | Después (16 suites QA) | Delta |
| :--- | :---: | :---: | :---: |
| Pruebas ejecutadas (`pytest`) | `117 passed` (`3.54 s`) | **`141 passed`** (`14.17 s`) | **`+24` pruebas (+20.5%)** |
| Cobertura global (`server + scripts`) | `29.06%` (`1385 / 4766` líneas) | **`59.97%`** (`2858 / 4766` líneas) | **`+30.91 pp`** (`+1473` líneas) |
| Cobertura `server/` | `58.01%` (`619 / 1067`) | **`68.04%`** (`726 / 1067`) | **`+10.03 pp`** |
| Cobertura `scripts/` | `20.71%` (`766 / 3699`) | **`57.64%`** (`2132 / 3699`) | **`+36.93 pp`** |
| Errores sintaxis críticos (`flake8 E9,F63,F7,F82`) | `0` | **`0`** | Sin regresión |
| Complejidad `C901 > 15` en módulos nuevos/refactorizados | — | **`0`** | Cumple umbral `<= 15` |
| Hallazgos Bandit `SEVERITY.HIGH` (`server web scripts`) | `0` | **`0`** | Cumple gate estricto |

### Cobertura por Módulo Clave

| Módulo | Antes (%) | Después (%) | Delta (pp) | Cubiertas / Total |
| :--- | :---: | :---: | :---: | :---: |
| `scripts/ejecutar_fase4_evaluacion_vision.py` | 0.00% | **97.93%** | +97.93 | 189 / 193 |
| `scripts/ejecutar_fase5_riesgo_fusion.py` | 0.00% | **95.20%** | +95.20 | 516 / 542 |
| `scripts/tracking_experimentos.py` | 0.00% | **94.37%** | +94.37 | 134 / 142 |
| `scripts/pipeline_datos.py` | 0.00% | **93.09%** | +93.09 | 350 / 376 |
| `server/app/services/database.py` | 74.19% | **80.65%** | +6.45 | 75 / 93 |
| `server/app/api/endpoints.py` | 63.77% | **78.26%** | +14.49 | 108 / 138 |
| `scripts/generar_dataset_agroclimatico.py` | 0.00% | **70.81%** | +70.81 | 114 / 161 |
| `server/app/worker.py` | 38.33% | **70.04%** | +31.72 | 159 / 227 |
| `server/app/services/vision_service.py` | 59.40% | **60.90%** | +1.50 | 243 / 399 |
| `server/app/services/telegram_bot.py` | 49.23% | **53.85%** | +4.62 | 35 / 65 |
| `scripts/simulador_esp32_mqtt.py` | 0.00% | **37.50%** | +37.50 | 63 / 168 *(+ CLI `--dry-run` en subproceso)* |

---

## 2. Nuevas Suites Implementadas en `tests/`

1. **`tests/test_regresion_tesis_y_mejoras.py`** (6 pruebas):
   - Reproducibilidad determinista de `generar_dataset_agroclimatico.py` (`2160 x 16` filas, `1238` negativos / `922` positivos, coincidencia exacta contra `BASE_DIR_DATA/synthetic/dataset_agroclimatico_invernadero.csv` + multinodo `6480` filas).
   - `ejecutar_fase5_riesgo_fusion.py --modo tesis`: verifica `XGBoost (Calibrado)` `ROC-AUC = 0.7123`, `Brier Score = 0.1878`, `PR-AUC = 0.7641`, `F1-Score = 0.6497` y las 4 figuras generadas en directorio temporal.
   - `ejecutar_fase5_riesgo_fusion.py --modo mejorado`: verifica `TimeSeriesSplit`, tracking SQLite, exportación de bundle `.pkl` en `/tmp` y bloqueo de escritura sobre `data/synthetic/`.
   - `ejecutar_fase4_evaluacion_vision.py --source colab` y `--source tesis`: verifica lectura de `verificacion.json` (fixture + archivo real de Colab cuando está presente) y preservación de métricas `E1–E3`.
   - `tracking_experimentos.py`: verifica ciclo completo `FINISHED` / `FAILED`, SHA-256 de artefactos y exportación JSON en SQLite temporal.
2. **`tests/test_seguridad_y_concurrencia.py`** (13 pruebas):
   - FastAPI: bloqueo LFI `403` en `ruta_foto` fuera de `data/` / `UPLOAD_DIR` (y `200` dentro), rechazo `400` a archivos no imagen / magic bytes falsificados, límite `413` por `MAX_UPLOAD_MB`, y `API_AUTH_TOKEN` opt-in (`401` / `200` manteniendo `/api/v1/health` accesible).
   - Django: rechazo `400` para ganancias PID negativas, `NaN` e `Infinity`, setpoints `NaN` y verificación de `API_AUTH_TOKEN` opt-in.
   - Telegram: `esta_configurado` devuelve `True` para tokens reales que contienen `"token"` y `False` para placeholders.
   - Worker: concurrencia multi-hilo bajo `threading.Lock`, dual-publish MQTT `invernadero/control/setpoint` compat ESP32 y activación opt-in `WORKER_USE_XGBOOST=true`.
   - SQLite WAL: verificación de `PRAGMA journal_mode = wal`, `busy_timeout = 5000`, `foreign_keys = 1` y 20 escrituras/lecturas concurrentes con `asyncio.gather`.
   - Simulador ESP32: ejecución real `--dry-run` (`--scale-nodos 2 --max-steps 2`) y firma v2 de `on_connect` (`paho-mqtt 2.x`).
3. **`tests/test_pipeline_datos.py`** (5 pruebas):
   - Validación de esquemas, rangos físicos, valores binarios, timestamps y contratos Pydantic (`microclima`, `pid`, `vision`).
   - Conversión streaming CSV <-> Parquet ZSTD por chunks y equivalencia de estadísticas Welford out-of-core.
   - Detección anti-fuga por SHA-256 de imágenes entre particiones (`train/val/test`), detección de fuga temporal/target y ejecución CLI end-to-end.

---

## 3. Auditoría Estática de Seguridad y Calidad (`bandit`, `flake8`, `docker compose`, `django`)

- **Bandit (`bandit -r server web scripts -ll -ii`, `9874` LOC):**
  - `SEVERITY.HIGH`: **0**
  - `SEVERITY.MEDIUM`: **4** (todos preexistentes en código legacy/offline):
    1. `B310` (`urllib.request.urlopen`) en `scripts/descargar_filtrar_datasets_abiertos.py:60`
    2. `B310` (`urlopen`) en `scripts/preparar_datasets_reales.py:38`
    3. `B608` (`DELETE ... IN ({placeholders})` parametrizado con `?`) en `scripts/seed_experiments.py:56`
    4. `B104` (`host="0.0.0.0"` en `if __name__ == "__main__":`) en `server/app/main.py:73`
  - `SEVERITY.LOW`: **25**
- **Flake8:** `0` errores críticos (`E9,F63,F7,F82`), `0` errores de estilo/complejidad en las 3 nuevas suites `tests/test_*.py`, `0` funciones con `C901 > 15` en los 11 módulos nuevos/refactorizados de Fase 2 + `tests/`.
- **Docker Compose & Django:** `docker compose config --quiet` válido (`exit 0`); `web/manage.py check` sin errores (1 aviso preexistente `staticfiles.W004` por ausencia de `web/static`).

---

## 4. CI/CD y Separación de Dependencias

- **`requirements.txt` (Core / Producción):** `22` paquetes esenciales de runtime (FastAPI, Django, MQTT, SQLite async, NumPy/SciPy/Pandas, OpenCV headless, Rich, Telegram); se retiraron herramientas dev (`pytest`, `pytest-asyncio`, `flake8`) y paquetes pesados de entrenamiento offline.
- **`requirements-dev.txt` (QA / Escala / ML):** hereda `-r requirements.txt` y agrega `15` dependencias de desarrollo, QA y escala (`pytest`, `pytest-asyncio`, `pytest-cov`, `flake8`, `bandit`, `onnxruntime`, `pyarrow`, `matplotlib`, `scikit-learn`, `xgboost`, `shap`, `optuna`, `torch`, `ultralytics`, `sahi`).
- **`.github/workflows/ci.yml`:** incorpora triggers para `mejoras/**`, verificación de complejidad `C901 <= 15`, `bandit -r server web scripts`, `pytest tests/ --cov=server --cov=scripts --cov-report=term-missing`, `docker compose config --quiet`, `web/manage.py check` y paso condicional de `mejoras/_baseline/verificar_integridad.py`.

---

## 5. Hallazgo QA Detectado (`QA-01`)

- **Desalineación de clave en bundle XGBoost entre entrenamiento y worker:**
  `scripts/ejecutar_fase5_riesgo_fusion.py` (`L916`) exporta el clasificador bajo la clave `"xgb_model"`, mientras `server/app/worker.py` (`L193`) busca `"xgb_base"`, `"model"` o `"classifier"` (provocando fallback silencioso a heurística cuando se carga directamente `xgb_riesgo_mejorado.pkl`). Se recomienda en un parche puntual incluir `self._xgb_bundle.get("xgb_model")` en `worker.py`.
