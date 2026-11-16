# Pendientes Consolidados de Ingeniería, Datos, Hardware y Campo (`pendientes.md`)

**Proyecto:** Sistema prototipo integrado de IoT, control PID e inteligencia artificial para la regulación microclimática y detección temprana de plagas en el cultivo de papa bajo invernadero (La Paz, Bolivia)  
**Rama:** `mejoras/escalabilidad` | **Fecha:** 2026-11-13  
**Fuente complementaria:** [`pendientes_trainer.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/pendientes_trainer.md) y [`01_diagnostico.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/01_diagnostico.md)

Este documento consolida exclusivamente las tareas que **no pudieron ejecutarse localmente** por requerir GPU dedicada (CUDA/Colab), levantamiento físico en el invernadero de la Universidad Salesiana de Bolivia (**`16°31'20.1"S, 68°07'25.6"W`**, La Paz), infraestructura Docker en vivo o decisiones del tesista antes de pasar a producción.

---

## 1. Entrenamiento e IA que Requieren GPU (Google Colab)

| Pendiente | Comando reproducible ya implementado | Qué requiere | Impacto esperado |
| :--- | :--- | :--- | :--- |
| **Re-entrenamiento `PlantDoc` (`yolo26n`, `100` épocas, `amp=True`, `cos_lr=True`, `mixup=0.1`)** | `.venv/bin/python scripts/mejora_entrenamiento_vision.py --modo train-mejorado --source plantdoc --epochs 100 --batch 8 --nbs 64 --patience 15` | GPU Colab (`CPU i5-12450H` con `6.92 GiB` RAM demoraría horas) | Superar la línea base congelada (`mAP50=0.4926`, `mAP50-95=0.3216` en test) manteniendo el `.pt` original intacto |
| **Re-entrenamiento `PlantVillage` con balanceo inverso (`6.60:1`)** | `.venv/bin/python scripts/mejora_entrenamiento_vision.py --modo train-mejorado --source plantvillage --balance-classify --epochs 50 --patience 15` | GPU Colab (sobre-muestreo `700×3 = 2100` imgs/época) | Prevenir sesgo de clases (`700:700:106` -> `1:1:1`) en imágenes externas |
| **Cuantización estática `INT8` ONNX** | Partir de los pesos en [`mejoras/benchmarks/modelos_onnx/`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/modelos_onnx/) con conjunto de calibración representativo | Dataset representativo de calibración e interés en edge ARM/x86 | Reducción adicional de tamaño y latencia CPU respecto a FP32 ONNX (`2.724 ms` / `44.047 ms`) |

---

## 2. Datos Reales, Curaduría Anti-Fuga y Etiquetado Agronómico

1. **Curaduría de 3 pares *near-duplicate* detectados por `dHash` (`vision_dry_run_check.json`):**
   - `PlantDoc` (`219` imgs): consolidar en el mismo `source_group` antes de un nuevo entrenamiento futuro los pares entre `train` y `val`:
     - `fdc5cf114a76be7a3063efed.jpg` (`train`) $\leftrightarrow$ `e3fbd933bc7fafca88cb72aa.jpg` (`val`) (distancia `0`)
     - `bcd0f07fc6d083d86c06b752.jpg` (`train`) $\leftrightarrow$ `6136d251c476a29c8d412db8.jpg` (`val`) (distancia `2`)
   - `PlantVillage` (`2.152` imgs): consolidar `5fec8e3d2747140307cbf80e.jpg` (`train`) $\leftrightarrow$ `3789f9d3a74f4842619dcb25.jpg` (`val`) (distancia `4`). *(No tocar los manifests congelados de `tesis-v1`.)*
2. **Anotación de severidad foliar ($\le 5\,\%$ de lesión, `box_semantics = "lesion"`):**
   - Capturar y etiquetar `>= 200` imágenes in situ bajo cubierta con polígonos/cajas de lesión necrótica separadas de hoja completa, para habilitar `severidad_disponible = true` sin romper la regla clínica actual (`whole_leaf -> false`).
3. **Dataset y pesos reales de trampas cromáticas amarillas (`SAHI 320×320`):**
   - Recolectar fotografías locales de trampas ($15 \times 20\text{ cm}$) con especímenes reales de `mosca_minadora` (*Liriomyza huidobrensis*), `pulgon` (*Myzus persicae*) y `polilla_papa` (*Phthorimaea operculella* / *Bemisia tabaci*), y entrenar `yolo26n` específico en Colab.
4. **Re-calibración de Fase 5 con telemetría real (`>= 30–90` días):**
   - Una vez recolectadas series horarias reales de ESP32 + inspecciones agronómicas reales en campo, ejecutar:
     ```bash
     .venv/bin/python scripts/ejecutar_fase5_riesgo_fusion.py \
       --modo mejorado --data-dir <ruta_datos_reales> --cv-folds 5 --tune-optuna-trials 30 \
       --export-model mejoras/benchmarks/xgb_riesgo_campo.pkl
     ```

---

## 3. Validación Física en Invernadero (La Paz, `16°31'20.1"S, 68°07'25.6"W`)

1. **Calibración metrológica de sensores y sustrato:**
   - Contraste de `SHT31` y `DS18B20` frente a termohigrómetro patrón certificado.
   - Secado gravimétrico en estufa a $105\,^\circ\text{C}$ para reemplazar en campo las constantes preliminares del firmware (`ADC_SUELO_AIRE_SECO = 3100`, `ADC_SUELO_AGUA_SAT = 1450` en [`config_invernadero.h`](file:///home/rodrigo/Desktop/IOTtesis/firmware/esp32_control/include/config_invernadero.h)).
2. **Respuesta al escalón físico (`FOPDT`) y ejecución real `E1–E8` (`572,0 h`):**
   - Construir invernadero piloto bajo norma eléctrica **NB 777** (IBNORCA), ejecutar ensayo escalón físico para re-identificar $(K, \tau, \theta)$ reales y validar los ensayos `E1–E8` (`572,0 h`) sobre *Solanum tuberosum* (variedades locales p. ej. *Huaycha* / *Desirée*), además de caudalímetro hídrico ($\text{L/m}^2/\text{semana}$) e instrumentos de validación agronómica/usabilidad.
3. **Actualizaciones OTA en ESP32:** Añadir soporte *Over-The-Air* tras el cierre de la tesis para calibración remota sin reflasheo por cable USB.

---

## 4. Deuda Técnica Menor y Pruebas de Integración en Vivo

1. **4 avisos `MEDIUM` preexistentes en `bandit` (`server web scripts -ll -ii`):**
   - `B310` (`urllib.request.urlopen`) en [`descargar_filtrar_datasets_abiertos.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/descargar_filtrar_datasets_abiertos.py#L60) y [`preparar_datasets_reales.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/preparar_datasets_reales.py#L38): restringir esquema a `https://` si se desea eliminar el aviso.
   - `B608` en [`seed_experiments.py`](file:///home/rodrigo/Desktop/IOTtesis/scripts/seed_experiments.py#L56) (`DELETE ... IN ({placeholders})` ya parametrizado con `?`; falso positivo de f-string estructural).
   - `B104` (`host="0.0.0.0"`) en [`server/app/main.py`](file:///home/rodrigo/Desktop/IOTtesis/server/app/main.py#L73): parametrizar mediante variable `API_HOST` (`127.0.0.1` por defecto local, `0.0.0.0` dentro de Docker).
2. **Endurecimiento adicional de Django (`web/dashboard/`):**
   - Crear directorio `web/static/` si se requiere eliminar el aviso `staticfiles.W004` de `manage.py check`.
   - Cuando el panel Django se exponga fuera de LAN privada, reemplazar `@csrf_exempt` en rutas mutantes (`api_actualizar_pid`, `api_actualizar_setpoints`, `api_subir_imagen`) por flujo CSRF completo + `API_AUTH_TOKEN` obligatorio (`DJANGO_ENV=production`).
3. **Prueba E2E con Docker Compose real levantado y migración multi-invernadero:**
   - Levantar la pila de 6 contenedores (`docker compose up -d`) en un host con Docker daemon activo para validar el flujo completo `ESP32 simulado -> Mosquitto (con config/mosquitto/passwd) -> Telegraf -> InfluxDB -> FastAPI -> Grafana -> Worker`.
   - En escala comercial `> 20` invernaderos concurrentes con alta frecuencia de escritura, planificar migración de SQLite WAL hacia **PostgreSQL** manteniendo compatibilidad de esquema.
4. **Cobertura residual de scripts legacy (`~54%` total actual tras integrar CLI/dashboard):**
   - `scripts/cli.py`, `scripts/dashboard_mejoras.py`, `scripts/mejora_entrenamiento_vision.py` y `scripts/ejecutar_fase2_identificacion_pid.py` tienen cobertura directa parcial o nula en `pytest` (aunque cuentan con ejecución end-to-end verificada); añadir pruebas unitarias dedicadas en futuras iteraciones si se modifican.
