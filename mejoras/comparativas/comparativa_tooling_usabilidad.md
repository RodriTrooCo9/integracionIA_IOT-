# Comparativa de Tooling, Usabilidad y Reproducibilidad (`comparativa_tooling_usabilidad.md`)

**Fase:** Fase 3 — Agente 6 (`tooling_eng`, Herramientas e Implementación)  
**Rama de trabajo:** `swarm-tooling-eng-70dcffc2` (sobre `mejoras/escalabilidad` HEAD `f20db7b`)  
**Contrato base:** [`00_contrato_tesis.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/00_contrato_tesis.md) (`77/77` SHA-256 intactos, tag `tesis-v1` en `b898902`)  
**Artefacto HTML generado:** [`panel_mejoras.html`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/panel_mejoras.html) (`2.521.570 bytes` / `2,40 MiB`, HTML5 válido con `646` etiquetas parseadas y `4` figuras PNG embebidas)

---

## 1. Antes vs. Después en Experiencia de Operación y Onboarding

| Dimensión | Antes (Línea Base `tesis-v1`) | Después (Fase 3 — Tooling Unificado) | Impacto Verificado |
| :--- | :--- | :--- | :--- |
| **Punto de entrada operativo** | Comandos dispersos entre `scripts/`, `web/`, `docker compose` y rutas manuales | CLI única [`scripts/cli.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/cli.py) (`rich` + `argparse`, 8 subcomandos) | Un comando claro por tarea con tablas de estado y flags seguros |
| **Credenciales Mosquitto** | Manual con `docker run ... mosquitto_passwd` o riesgo de exponer secretos | `cli.py gen-passwd` / `make gen-passwd` desde `.env` + `passwd.example` | Genera hash PBKDF2-SHA512 `$7$101$` idéntico a `mosquitto_passwd` con `chmod 0600` sin imprimir secretos |
| **Reproducción Fase 5 Tesis** | `--modo tesis` por defecto escribía sobre `data/synthetic/` y `thesis/figuras/` | `cli.py tesis-fase5` redirige `--out-dir` a carpeta segura | Reproduce `XGBoost ROC-AUC=0.7123`, `Brier=0.1878`, `F1=0.6497` sin tocar artefactos congelados |
| **Monitoreo de Benchmarks** | Lectura manual de múltiples JSON y PNG en `mejoras/` | [`scripts/dashboard_mejoras.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/dashboard_mejoras.py) (`--out` y `--serve`) | Panel HTML5 autocontenido (`2,40 MiB`, 5 pestañas + filtro en vivo + servidor HTTP `/api/summary`) |
| **Variables `.env.example`** | Faltaban 13+ variables de seguridad, Django, worker y visión opt-in | `.env.example` documentado por secciones con Modo Tesis por defecto | Cero fricción en arranque inicial; Modo Mejorado 100% Opt-In |
| **Automatización `Makefile`** | Targets básicos sin cobertura, `bandit`, `verify-tesis` ni `setup` | 15+ targets (`setup`, `gen-passwd`, `verify-tesis`, `test-cov`, `lint`, `security`, `cli`, `dashboard-mejoras`, `up`, `down`, `simulador`) | Flujo reproducible de punta a punta con `PYTHON` auto-detectado (`.venv` / worktree) |
| **Onboarding (`README.md`)** | Pasos parciales sin guía de credenciales ni reversión | Guía verificada `< 30 min`, tabla Modo Tesis vs Opt-In y reversión `git checkout tesis-v1` | Trazabilidad total en `README.md` y `CHANGELOG.md` (`[0.8.0-mejoras]`) |

---

## 2. Inventario de Subcomandos de `scripts/cli.py`

| Subcomando | Función | Verificación Ejecutada |
| :--- | :--- | :--- |
| `status` | Muestra Python, CPUs, RAM (`/proc/meminfo`), rama/commit/tag Git, estado de `.env`, `passwd`, SQLite y pesos `.pt`/`.onnx`/`.pkl` (soporta `--json`) | `cli.py status` → `Python 3.14.4`, `CPUs: 12`, `RAM: 1.79 / 6.92 GB`, `6/6` modelos `OK`, código `0` |
| `verify-tesis` | Ejecuta `mejoras/_baseline/verificar_integridad.py` | `77/77 archivos SHA-256 intactos, tag tesis-v1=b898902, snapshot=/tesis/ idénticos`, código `0` |
| `tesis-fase5` | Ejecuta `ejecutar_fase5_riesgo_fusion.py --modo tesis` con `--out-dir` seguro | `XGBoost (Calibrado): ROC-AUC=0.7123, Brier=0.1878, F1=0.6497`, código `0` |
| `mejorado-fase5` | Ejecuta `--modo mejorado --export-model` (con `--cv-folds`, `--tune-optuna-trials`) | Integrado sobre `ejecutar_fase5_riesgo_fusion.py` |
| `bench-onnx` | Ejecuta `mejora_entrenamiento_vision.py --modo dry-run-check` o `benchmark-onnx` | `cli.py bench-onnx --modo dry-run-check` → PlantVillage `2152` y PlantDoc `219` validados, código `0` |
| `pipeline` | Delega subcomandos a `scripts/pipeline_datos.py` (`validate`, `convert`, `aggregate`, `check-leakage`, `validate-json`) | `cli.py pipeline validate .../dataset_agroclimatico_invernadero.csv` → `2160` filas, `valid: true`, código `0` |
| `gen-passwd` | Genera `config/mosquitto/passwd` (`$7$101$` PBKDF2-SHA512 o `--use-docker`) con permisos `0600` | `--dry-run` y escritura en `/tmp/test_mosquitto_passwd` (`-rw------- 635 bytes`), código `0` |
| `dashboard-mejoras` | Invoca `scripts/dashboard_mejoras.py` (`--out`, `--json-out`, `--serve`, `--port`, `--open`) | Generado `panel_mejoras.html` (`2.521.570 bytes`) + `--serve` HTTP `200` en `/` y `/api/summary` |

---

## 3. Evidencia de Verificación Real (Comandos Ejecutados)

1. **Linting (`flake8`):**
   - Comando: `/home/rodrigo/Desktop/IOTtesis/.venv/bin/flake8 scripts/cli.py scripts/dashboard_mejoras.py --max-line-length=127 --max-complexity=15 --show-source --statistics`
   - Resultado: **0 errores / 0 advertencias** (código `0`).
2. **Panel HTML (`scripts/dashboard_mejoras.py`):**
   - Comando: `/home/rodrigo/Desktop/IOTtesis/.venv/bin/python scripts/dashboard_mejoras.py --out /home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/panel_mejoras.html`
   - Resultado: `5/6` fuentes JSON encontradas (`diagnostico_baseline.json`, `bench_fase2_datos.json`, `bench_fase2_trainer.json`, `bench_fase2_escalabilidad.json`, `experimentos_tracking_export.json`; `bench_fase3_calidad.json` opcional aún pendiente de Fase 3 QA), `4` figuras PNG embebidas, archivo de **`2.521.570 bytes`**, `<!DOCTYPE html>` válido con **`646` etiquetas** parseadas por `HTMLParser`.
   - Prueba `--serve` en `127.0.0.1:18051`: `GET /` → `HTTP 200` (`2.521.570` bytes), `GET /api/summary` → `HTTP 200` (`6` fuentes reportadas).
3. **`Makefile`:**
   - `make help` → imprime catálogo completo de targets sin errores (código `0`).
   - `make -n test verify-tesis` → resuelve `/home/rodrigo/Desktop/IOTtesis/.venv/bin/python -m pytest tests/ -v` y `/home/rodrigo/Desktop/IOTtesis/.venv/bin/python scripts/cli.py verify-tesis` (código `0`).
4. **Suite Pytest e Integridad de Tesis:**
   - `BASE_DIR_DATA=/home/rodrigo/Desktop/IOTtesis/data /home/rodrigo/Desktop/IOTtesis/.venv/bin/pytest -q` → **`117 passed, 1 warning in 2.56s`** (sin regresiones).
   - `scripts/cli.py verify-tesis` → **`77/77` SHA-256 intactos**, tag `tesis-v1=b898902` (código `0`).
