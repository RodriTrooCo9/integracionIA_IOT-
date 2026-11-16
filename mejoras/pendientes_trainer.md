# Pendientes de Entrenamiento e IA que Requieren GPU / Datos de Campo (`pendientes_trainer.md`)

**Responsable:** Fase 2 — Agente 2 (`trainer`, Ingeniero de Entrenamiento e IA)  
**Contexto de hardware local:** `12th Gen Intel Core i5-12450H` (CPU, 6.92 GiB RAM, sin GPU CUDA).  
Todo lo ejecutable en CPU (reproducibilidad Fase 5, CV temporal, Optuna, Early Stopping LSTM, auditoría SHA-256/dHash, exportación ONNX y benchmark real `.pt` vs `.onnx`) fue **medido y completado**. A continuación se documenta exclusivamente lo que requiere **GPU Colab** o **recolección/etiquetado en campo**.

---

## 1. Re-entrenamiento Multi-Época en Google Colab GPU

| Experimento | Comando reproducible listo (`scripts/mejora_entrenamiento_vision.py`) | Motivo por el que requiere Colab GPU | Mejora esperada |
| :--- | :--- | :--- | :--- |
| **Detección `PlantDoc` (`yolo26n`) con mayor resolución y épocas** | `python scripts/mejora_entrenamiento_vision.py --modo train-mejorado --source plantdoc --epochs 100 --batch 8 --nbs 64 --patience 15` (probar también `imgsz=960` editando flag o config) | `100` épocas en `imgsz>=640` sobre CPU demoraría horas con riesgo de swap en 6.9 GiB RAM | Mejorar `mAP50` test (`0.4926`) y `mAP50-95` (`0.3216`) usando `amp=True`, `cos_lr=True`, `mixup=0.1` y acumulación efectiva `nbs=64` |
| **Clasificación `PlantVillage` con balanceo (`6.60:1`)** | `python scripts/mejora_entrenamiento_vision.py --modo train-mejorado --source plantvillage --balance-classify --epochs 50 --patience 15` | Entrenamiento completo con oversampling (`700×3 = 2.100` imgs/época) requiere aceleración CUDA | Evitar sesgo hacia clases mayoritarias (`700:700:106` -> `1:1:1`) manteniendo generalización fuera de distribución |
| **Reanudación ante corte de sesión Colab** | `--resume-checkpoint runs/.../weights/last.pt` | Desconexiones de runtime gratuito en Colab | Continuar desde la última época guardada sin perder cómputo ni romper trazabilidad en `tracking_experimentos.py` |

---

## 2. Curaduría de Datos, Fuga Perceptual y Taxonomía

1. **Revisión manual de near-duplicates detectados por dHash (`vision_dry_run_check.json`):**
   - **`PlantDoc` (`219` imgs):** aunque `exact_pixel_sha_cross_split = 0`, la auditoría `dHash` detectó **2 pares cercanos** entre `train` y `val`:
     - `distance = 0`: `fdc5cf114a76be7a3063efed.jpg` (`train`) vs `e3fbd933bc7fafca88cb72aa.jpg` (`val`)
     - `distance = 2`: `bcd0f07fc6d083d86c06b752.jpg` (`train`) vs `6136d251c476a29c8d412db8.jpg` (`val`)
   - **`PlantVillage` (`2152` imgs):** **1 par cercano** (`distance = 4`) entre `train` y `val`: `5fec8e3d2747140307cbf80e.jpg` vs `3789f9d3a74f4842619dcb25.jpg`.
   - **Acción pendiente:** consolidar dichos pares en el mismo grupo `source_group` antes de un futuro re-entrenamiento oficial (sin alterar los splits congelados de la tesis actual).
2. **Anotación de lesiones (`box_semantics = "lesion"`) en invernadero real (La Paz):**
   - Los pesos actuales de `PlantDoc` delimitan hojas completas (`whole_leaf`), por lo que `severidad_disponible = false` permanece invariante por seguridad clínica.
   - Se requiere capturar y etiquetar `>= 200` imágenes reales de follaje de papa bajo cobertura en La Paz con polígonos/cajas de lesión necrótica vs área foliar total.
3. **Dataset real de trampas cromáticas amarillas (`mosca_minadora`, `pulgon`, `polilla_papa`):**
   - Las 3 clases vectoriales no cuentan aún con pesos reales entrenados (solo `PlantVillage`/`PlantDoc` foliares y heurística HSV). Requiere recolección de fotos de trampas reales + entrenamiento `YOLO26n` con mosaicos `SAHI 320×320` en GPU.

---

## 3. Validación con Series Agroclimáticas Reales (Fase 5)

- El modelo exportado [`xgb_riesgo_mejorado.pkl`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/xgb_riesgo_mejorado.pkl) y el `BioclimaticLSTM` con *early stopping* fueron entrenados sobre la serie agroclimática sintética congelada (`2.160 h`).
- Al recolectar telemetría real del ESP32 en invernadero (`>= 30–90 días`) junto con inspecciones fitopatológicas semanales reales, re-ejecutar:
  ```bash
  /home/rodrigo/Desktop/IOTtesis/.venv/bin/python scripts/ejecutar_fase5_riesgo_fusion.py \
    --modo mejorado --data-dir <ruta_datos_reales> --cv-folds 5 --tune-optuna-trials 30 \
    --export-model mejoras/benchmarks/xgb_riesgo_campo.pkl
  ```
