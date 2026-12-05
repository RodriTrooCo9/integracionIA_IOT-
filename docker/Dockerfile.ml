FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    DEBIAN_FRONTEND=noninteractive \
    PIP_NO_CACHE_DIR=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    libgomp1 \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

# Paso 1: Instalar PyTorch y torchvision SOLO CPU antes que ultralytics/sahi
RUN pip install --upgrade pip && \
    pip install --index-url https://download.pytorch.org/whl/cpu \
        torch \
        torchvision

# Paso 2: Instalar stack ML + Jupyter compatible con Python 3.11 y CPU
RUN pip install \
    "numpy==1.26.4" \
    "scipy>=1.12,<1.14" \
    "pandas>=2.1,<3" \
    "scikit-learn>=1.4,<2" \
    "xgboost>=2.0,<3" \
    "shap>=0.45,<0.48" \
    "optuna>=3.6,<5" \
    "albumentations>=1.4,<2.0" \
    "opencv-python-headless==4.10.0.84" \
    "ultralytics>=8.3,<9" \
    "sahi>=0.11,<0.12" \
    "onnx>=1.15,<2" \
    "onnxruntime>=1.17,<2" \
    "onnxslim>=0.1.32" \
    "matplotlib>=3.8,<4" \
    "seaborn>=0.13,<1" \
    "tensorboard>=2.16,<3" \
    "pyyaml>=6,<7" \
    "joblib>=1.3,<2" \
    "Pillow>=10.3,<13" \
    "jupyter>=1,<2" \
    "nbconvert>=7,<8" \
    "papermill>=2.5,<3" \
    "ipykernel>=6,<7"

RUN python3 -m ipykernel install --sys-prefix --name python3 --display-name "Python 3"
