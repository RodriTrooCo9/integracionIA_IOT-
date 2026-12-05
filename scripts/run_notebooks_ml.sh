#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
IMAGE_NAME="${ML_RUNNER_IMAGE:-iot-ml-runner:latest}"
FORCE_BUILD=0

if [[ "${1:-}" == "--build" ]]; then
  FORCE_BUILD=1
fi

if [[ "$FORCE_BUILD" -eq 1 ]] || ! docker image inspect "$IMAGE_NAME" >/dev/null 2>&1; then
  echo "[*] Construyendo imagen Docker ML ($IMAGE_NAME)..."
  docker build -t "$IMAGE_NAME" -f "$REPO_ROOT/docker/Dockerfile.ml" "$REPO_ROOT"
fi

echo "[*] Ejecutando pipeline ML de datasets y notebooks 01..04 en $IMAGE_NAME como $(id -u):$(id -g)..."

docker run --rm \
  --user "$(id -u):$(id -g)" \
  --shm-size=2g \
  -e HOME=/tmp \
  -e MPLCONFIGDIR=/tmp/mpl \
  -e YOLO_CONFIG_DIR=/tmp/ultralytics \
  -e YOLO_WEIGHTS_CACHE=/tmp/yolo_weights \
  -e TORCH_HOME=/tmp/torch \
  -e XDG_CACHE_HOME=/tmp/cache \
  -e IPYTHONDIR=/tmp/ipython \
  -e JUPYTER_CONFIG_DIR=/tmp/jupyter \
  -e JUPYTER_DATA_DIR=/tmp/jupyter_data \
  -e JUPYTER_RUNTIME_DIR=/tmp/jupyter_runtime \
  -e OMP_NUM_THREADS=4 \
  -e OPENBLAS_NUM_THREADS=4 \
  -e NO_ALBUMENTATIONS_UPDATE=1 \
  -e YOLO_EPOCHS="${YOLO_EPOCHS:-12}" \
  -e YOLO_IMGSZ="${YOLO_IMGSZ:-416}" \
  -e YOLO_BATCH="${YOLO_BATCH:-8}" \
  -v "$REPO_ROOT:/workspace" \
  -w /workspace \
  "$IMAGE_NAME" bash -lc '
    set -euo pipefail
    mkdir -p /tmp/mpl /tmp/ultralytics /tmp/yolo_weights /tmp/torch /tmp/cache \
             /tmp/ipython /tmp/jupyter /tmp/jupyter_data /tmp/jupyter_runtime \
             data/models data/synthetic

    echo "=== [1/7] Descargando / generando muestras raw ==="
    python3 scripts/descargar_filtrar_datasets_abiertos.py

    echo "=== [2/7] Preparando dataset YOLO (864 imágenes) ==="
    python3 scripts/preparar_dataset_vision.py

    echo "=== [3/7] Generando dataset agroclimático sintético ==="
    python3 scripts/generar_dataset_agroclimatico.py

    echo "=== [4/7] Ejecutando 01_identificacion_pid_fopdt.ipynb ==="
    papermill notebooks/01_identificacion_pid_fopdt.ipynb notebooks/01_identificacion_pid_fopdt.ipynb --cwd /workspace -k python3

    echo "=== [5/7] Ejecutando 02_curaduria_dataset_vision.ipynb ==="
    papermill notebooks/02_curaduria_dataset_vision.ipynb notebooks/02_curaduria_dataset_vision.ipynb --cwd /workspace -k python3

    echo "=== [6/7] Ejecutando 03_entrenamiento_comparativa_yolo.ipynb ==="
    papermill notebooks/03_entrenamiento_comparativa_yolo.ipynb notebooks/03_entrenamiento_comparativa_yolo.ipynb --cwd /workspace -k python3

    echo "=== [7/7] Ejecutando 04_modelo_riesgo_fusion_decision.ipynb ==="
    papermill notebooks/04_modelo_riesgo_fusion_decision.ipynb notebooks/04_modelo_riesgo_fusion_decision.ipynb --cwd /workspace -k python3

    rm -f /workspace/yolo11n.pt /workspace/yolov8n.pt
    echo "[✔] Pipeline completo M2 ejecutado sin errores."
  '
