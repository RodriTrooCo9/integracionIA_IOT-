#!/usr/bin/env python3
"""
mejora_entrenamiento_vision.py
Pipeline reproducible y mejorado de entrenamiento, auditoría de fuga y
benchmark ONNX vs PyTorch para visión fitopatológica (PlantVillage & PlantDoc).

Modos soportados:
- --modo dry-run-check : Verifica fuga por SHA-256 + dHash entre train/val/test,
  calcula desbalanceo y pesos de clase (PlantVillage 6.58:1), valida configuración
  reproducible Colab GPU y registra en tracking_experimentos.py.
- --modo benchmark-onnx : Exporta yolo26n_plantvillage_classify y
  yolo26n_plantdoc_detect a ONNX en mejoras/benchmarks/modelos_onnx/ (sin
  escribir en data/models/entrenados_colab/) y ejecuta benchmark CPU reproducible
  (.pt vs .onnx) sobre imágenes reales val/test (latencia media/p95, FPS, RSS
  RAM y paridad Top-1 / mAP50 / IoU).
- --modo train-mejorado : Configuración reproducible completa lista para Colab GPU
  (semillas globales, AMP=True, cos_lr=True, early stopping patience, nbs/acumulación
  de gradiente, checkpoint resume y oversampling opcional no destructivo).
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import random
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from typing import Any

import cv2
import numpy as np
from PIL import Image
import psutil
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from scripts.tracking_experimentos import DEFAULT_TRACKING_DB, ExperimentTracker, file_sha256  # noqa: E402

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
SEED = 42


def set_global_seeds(seed: int = SEED) -> None:
    """Fija semillas globales para reproducibilidad científica en Python, NumPy y PyTorch."""
    random.seed(seed)
    np.random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except Exception:
        pass


def compute_dhash_int(image_path: Path, hash_size: int = 8) -> int:
    """Calcula dHash perceptual de 64 bits a partir de gradientes horizontales."""
    with Image.open(image_path) as img:
        gray = img.convert("L").resize((hash_size + 1, hash_size), Image.Resampling.LANCZOS)
        pixels = np.asarray(gray, dtype=np.int16)
    diff = pixels[:, 1:] > pixels[:, :-1]
    bits = 0
    for val in diff.flatten():
        bits = (bits << 1) | int(bool(val))
    return bits


def hamming_distance(h1: int, h2: int) -> int:
    """Distancia de Hamming entre dos hashes enteros de 64 bits."""
    return (h1 ^ h2).bit_count()


def _collect_split_images(dataset_dir: Path, task: str) -> dict[str, list[tuple[str, Path]]]:
    """Recolecta (clase_o_etiqueta, ruta_imagen) por split sin modificar el dataset.

    Si existe manifest.json, respeta estrictamente las imágenes registradas para
    evitar contaminación por artefactos externos (p. ej. anotada_*.jpg de tests).
    """
    splits: dict[str, list[tuple[str, Path]]] = {"train": [], "val": [], "test": []}
    manifest_path = dataset_dir / "manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        names = manifest.get("classes") or {}
        for rec in manifest.get("records", []):
            sp = rec.get("split")
            rel = rec.get("output_path")
            if sp in splits and rel:
                img_p = dataset_dir / rel
                if img_p.is_file():
                    if task == "classify":
                        cid = rec.get("class_id")
                        cname = names.get(str(cid), img_p.parent.name) if isinstance(names, dict) else img_p.parent.name
                        splits[sp].append((cname, img_p))
                    else:
                        lbl_p = dataset_dir / "labels" / sp / f"{img_p.stem}.txt"
                        splits[sp].append(("labeled" if lbl_p.is_file() else "unlabeled", img_p))
        if any(splits.values()):
            for sp in splits:
                splits[sp].sort(key=lambda item: str(item[1]))
            return splits

    if task == "classify":
        for split in splits:
            split_dir = dataset_dir / split
            if not split_dir.is_dir():
                continue
            for class_dir in sorted(p for p in split_dir.iterdir() if p.is_dir()):
                for img_path in sorted(p for p in class_dir.iterdir() if p.suffix.lower() in IMAGE_EXTS and not p.name.startswith("anotada_")):
                    splits[split].append((class_dir.name, img_path))
    else:
        for split in splits:
            img_dir = dataset_dir / "images" / split
            lbl_dir = dataset_dir / "labels" / split
            if not img_dir.is_dir():
                continue
            for img_path in sorted(p for p in img_dir.iterdir() if p.suffix.lower() in IMAGE_EXTS and not p.name.startswith("anotada_")):
                lbl_path = lbl_dir / f"{img_path.stem}.txt"
                label_tag = "labeled" if lbl_path.is_file() else "unlabeled"
                splits[split].append((label_tag, img_path))
    return splits


def audit_dataset_leakage(
    dataset_dir: Path,
    task: str,
    dhash_strict_max: int = 2,
    dhash_near_max: int = 4,
) -> dict[str, Any]:
    """
    Verifica fuga entre particiones train/val/test mediante SHA-256 exacto
    (archivo y píxeles RGB decodificados) y dHash perceptual (distancia de Hamming).
    """
    splits = _collect_split_images(dataset_dir, task)
    records = []
    for split, items in splits.items():
        for label, img_path in items:
            with Image.open(img_path) as img:
                rgb = img.convert("RGB")
                pixel_sha = hashlib.sha256(str(rgb.size).encode() + rgb.tobytes()).hexdigest()
            records.append({
                "split": split,
                "label": label,
                "path": str(img_path),
                "name": img_path.name,
                "file_sha256": file_sha256(img_path),
                "pixel_sha256": pixel_sha,
                "dhash": compute_dhash_int(img_path),
            })

    # 1. Exact file & pixel SHA-256 cross-split checks
    by_file_sha: dict[str, set[str]] = defaultdict(set)
    by_pixel_sha: dict[str, set[str]] = defaultdict(set)
    for r in records:
        by_file_sha[r["file_sha256"]].add(r["split"])
        by_pixel_sha[r["pixel_sha256"]].add(r["split"])

    exact_file_cross = [k for k, sp in by_file_sha.items() if len(sp) > 1]
    exact_pixel_cross = [k for k, sp in by_pixel_sha.items() if len(sp) > 1]

    # 2. Perceptual dHash cross-split near-duplicates (train vs val/test, val vs test)
    strict_pairs = []
    near_pairs = []
    by_split = {s: [r for r in records if r["split"] == s] for s in ("train", "val", "test")}
    split_pairs = [("train", "val"), ("train", "test"), ("val", "test")]
    for s1, s2 in split_pairs:
        for r1 in by_split[s1]:
            h1 = r1["dhash"]
            for r2 in by_split[s2]:
                dist = hamming_distance(h1, r2["dhash"])
                if dist <= dhash_near_max:
                    pair = {
                        "splits": f"{s1}-{s2}",
                        "distance": dist,
                        "img1": r1["name"],
                        "img2": r2["name"],
                        "label1": r1["label"],
                        "label2": r2["label"],
                    }
                    near_pairs.append(pair)
                    if dist <= dhash_strict_max:
                        strict_pairs.append(pair)

    return {
        "dataset": dataset_dir.name,
        "task": task,
        "total_images": len(records),
        "split_counts": {s: len(by_split[s]) for s in ("train", "val", "test")},
        "exact_file_sha_cross_split": len(exact_file_cross),
        "exact_pixel_sha_cross_split": len(exact_pixel_cross),
        "dhash_strict_cross_split_count": len(strict_pairs),
        "dhash_strict_threshold": dhash_strict_max,
        "dhash_near_cross_split_count": len(near_pairs),
        "dhash_near_threshold": dhash_near_max,
        "sample_near_pairs": near_pairs[:10],
        "leakage_free_exact": len(exact_file_cross) == 0 and len(exact_pixel_cross) == 0,
    }


def analyze_class_imbalance(dataset_dir: Path, task: str) -> dict[str, Any]:
    """Calcula conteos por clase en train, razón de desbalanceo y pesos inversos."""
    if task == "classify":
        train_dir = dataset_dir / "train"
        counts = {
            c.name: sum(1 for p in c.iterdir() if p.suffix.lower() in IMAGE_EXTS)
            for c in sorted(p for p in train_dir.iterdir() if p.is_dir())
        }
    else:
        counts_ctr: Counter[str] = Counter()
        lbl_dir = dataset_dir / "labels" / "train"
        data_yaml = yaml.safe_load((dataset_dir / "data.yaml").read_text(encoding="utf-8"))
        names = data_yaml.get("names", {})
        for lbl_file in sorted(lbl_dir.glob("*.txt")):
            for line in lbl_file.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                cid = int(line.split()[0])
                cname = names[cid] if isinstance(names, list) else names.get(cid, str(cid))
                counts_ctr[cname] += 1
        counts = dict(counts_ctr)

    max_count = max(counts.values())
    min_count = min(counts.values())
    total = sum(counts.values())
    n_classes = len(counts)
    imbalance_ratio = round(max_count / max(1, min_count), 3)
    # Pesos balanceados sklearn-style: N / (K * n_c) y factor de oversampling entero
    inverse_weights = {k: round(total / (n_classes * max(1, v)), 4) for k, v in counts.items()}
    oversample_factors = {k: round(max_count / max(1, v), 2) for k, v in counts.items()}
    return {
        "train_counts": counts,
        "imbalance_ratio": imbalance_ratio,
        "inverse_class_weights": inverse_weights,
        "oversample_multipliers": oversample_factors,
    }


def build_balanced_classify_view(dataset_dir: Path, target_dir: Path) -> Path:
    """
    Crea una vista balanceada por symlinks (no destructiva) para clasificación,
    replicando referencias de la clase minoritaria hasta equilibrar el split train.
    """
    if target_dir.exists():
        shutil.rmtree(target_dir)
    for split in ("val", "test"):
        src = dataset_dir / split
        dst = target_dir / split
        dst.parent.mkdir(parents=True, exist_ok=True)
        os.symlink(src.resolve(), dst)

    train_src = dataset_dir / "train"
    train_dst = target_dir / "train"
    train_dst.mkdir(parents=True, exist_ok=True)

    class_files = {
        c.name: sorted(p for p in c.iterdir() if p.suffix.lower() in IMAGE_EXTS)
        for c in sorted(p for p in train_src.iterdir() if p.is_dir())
    }
    max_n = max(len(v) for v in class_files.values())
    for cname, files in class_files.items():
        c_dst = train_dst / cname
        c_dst.mkdir(parents=True, exist_ok=True)
        for idx in range(max_n):
            src_file = files[idx % len(files)]
            rep = idx // len(files)
            link_name = src_file.name if rep == 0 else f"{src_file.stem}__os{rep}{src_file.suffix}"
            os.symlink(src_file.resolve(), c_dst / link_name)
    return target_dir


def build_training_config(
    source: str,
    dataset_dir: Path,
    family: str = "yolo26",
    epochs: int = 80,
    batch: int | None = None,
    nbs: int = 64,
    patience: int = 15,
    amp: bool = True,
    cos_lr: bool = True,
    imgsz: int | None = None,
    resume_checkpoint: Path | None = None,
) -> dict[str, Any]:
    """Construye configuración reproducible completa lista para entrenamiento en Colab GPU."""
    task = "classify" if source == "plantvillage" else "detect"
    resolved_imgsz = imgsz or (224 if task == "classify" else 640)
    resolved_batch = batch or (16 if task == "classify" else 8)
    grad_accum_steps = max(1, round(nbs / resolved_batch))
    imbalance = analyze_class_imbalance(dataset_dir, task)

    return {
        "source": source,
        "task": task,
        "family": family,
        "initial_weights": f"{family}n{'-cls' if task == 'classify' else ''}.pt",
        "dataset_dir": str(dataset_dir),
        "seed": SEED,
        "deterministic": True,
        "epochs": epochs,
        "imgsz": resolved_imgsz,
        "batch": resolved_batch,
        "nbs": nbs,
        "effective_grad_accum_steps": grad_accum_steps,
        "amp": amp,
        "cos_lr": cos_lr,
        "optimizer": "SGD",
        "lr0": 0.01,
        "lrf": 0.01,
        "patience": patience,
        "save_period": 10,
        "resume": str(resume_checkpoint) if resume_checkpoint else None,
        "imbalance": imbalance,
        "augmentation": {
            "hsv_h": 0.015,
            "hsv_s": 0.7,
            "hsv_v": 0.4,
            "fliplr": 0.5,
            "mosaic": 1.0 if task == "detect" else 0.0,
            "mixup": 0.1 if task == "detect" else 0.0,
            "erasing": 0.4 if task == "classify" else 0.0,
        },
    }


def _runtime_detect_yaml(dataset_dir: Path, tmp_dir: Path) -> Path:
    """Crea una vista symlink read-only en tmp_dir y un data.yaml temporal.

    Evita que Ultralytics escriba archivos .cache dentro de data/processed/.
    """
    cfg = yaml.safe_load((dataset_dir / "data.yaml").read_text(encoding="utf-8"))
    view_dir = tmp_dir / "detect_view"
    splits = _collect_split_images(dataset_dir, "detect")
    for split, items in splits.items():
        img_dst_dir = view_dir / "images" / split
        lbl_dst_dir = view_dir / "labels" / split
        img_dst_dir.mkdir(parents=True, exist_ok=True)
        lbl_dst_dir.mkdir(parents=True, exist_ok=True)
        for _, img_p in items:
            os.symlink(img_p.resolve(), img_dst_dir / img_p.name)
            lbl_src = dataset_dir / "labels" / split / f"{img_p.stem}.txt"
            if lbl_src.is_file():
                os.symlink(lbl_src.resolve(), lbl_dst_dir / lbl_src.name)
    cfg["path"] = str(view_dir.resolve())
    out_yaml = tmp_dir / "runtime_data.yaml"
    out_yaml.write_text(yaml.safe_dump(cfg, sort_keys=False), encoding="utf-8")
    return out_yaml


def export_model_to_onnx_safe(weights_pt: Path, onnx_out: Path, imgsz: int) -> dict[str, Any]:
    """
    Exporta un checkpoint .pt a ONNX copiando el peso a un directorio temporal,
    garantizando que NUNCA se escriba dentro de data/models/entrenados_colab/.
    """
    from ultralytics import YOLO

    if not weights_pt.is_file():
        raise FileNotFoundError(f"Peso no encontrado: {weights_pt}")

    onnx_out.parent.mkdir(parents=True, exist_ok=True)
    orig_sha = file_sha256(weights_pt)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        staged_pt = tmp_dir / weights_pt.name
        shutil.copy2(weights_pt, staged_pt)

        t0 = time.perf_counter()
        model = YOLO(str(staged_pt))
        exported_path = Path(
            model.export(
                format="onnx",
                imgsz=imgsz,
                simplify=True,
                opset=17,
                dynamic=False,
                device="cpu",
            )
        )
        export_s = time.perf_counter() - t0
        shutil.copy2(exported_path, onnx_out)

    return {
        "pt_path": str(weights_pt),
        "pt_sha256": orig_sha,
        "pt_size_mb": round(weights_pt.stat().st_size / (1024 * 1024), 3),
        "onnx_path": str(onnx_out),
        "onnx_sha256": file_sha256(onnx_out),
        "onnx_size_mb": round(onnx_out.stat().st_size / (1024 * 1024), 3),
        "export_time_s": round(export_s, 3),
        "imgsz": imgsz,
    }


def _latency_stats(samples_ms: list[float]) -> dict[str, float]:
    arr = np.asarray(samples_ms, dtype=np.float64)
    mean_ms = float(np.mean(arr))
    return {
        "n": int(len(arr)),
        "mean_ms": round(mean_ms, 3),
        "std_ms": round(float(np.std(arr)), 3),
        "p50_ms": round(float(np.percentile(arr, 50)), 3),
        "p95_ms": round(float(np.percentile(arr, 95)), 3),
        "fps_cpu": round(1000.0 / max(mean_ms, 1e-6), 2),
    }


def _measure_isolated_rss_mb(backend: str, model_path: Path, image_path: Path, imgsz: int) -> float:
    """Mide RSS del proceso aislado tras cargar e inferir una imagen con PT o ONNX Runtime."""
    if backend == "pt":
        code = (
            "import os, psutil; from ultralytics import YOLO; "
            f"m=YOLO({str(model_path)!r}); m.predict({str(image_path)!r}, imgsz={imgsz}, device='cpu', verbose=False); "
            "print(round(psutil.Process(os.getpid()).memory_info().rss / (1024*1024), 2))"
        )
    else:
        code = (
            "import os, psutil, numpy as np, cv2, onnxruntime as ort; "
            f"sess=ort.InferenceSession({str(model_path)!r}, providers=['CPUExecutionProvider']); "
            f"img=cv2.resize(cv2.imread({str(image_path)!r}), ({imgsz}, {imgsz})).astype(np.float32)/255.0; "
            "x=np.transpose(img[:, :, ::-1], (2,0,1))[None, ...]; "
            "sess.run(None, {sess.get_inputs()[0].name: x}); "
            "print(round(psutil.Process(os.getpid()).memory_info().rss / (1024*1024), 2))"
        )
    out = subprocess.check_output([sys.executable, "-c", code], text=True, stderr=subprocess.DEVNULL)
    return float(out.strip().splitlines()[-1])


def _box_iou_xyxy(a: np.ndarray, b: np.ndarray) -> float:
    ix1 = max(float(a[0]), float(b[0]))
    iy1 = max(float(a[1]), float(b[1]))
    ix2 = min(float(a[2]), float(b[2]))
    iy2 = min(float(a[3]), float(b[3]))
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    area_a = max(0.0, float(a[2] - a[0])) * max(0.0, float(a[3] - a[1]))
    area_b = max(0.0, float(b[2] - b[0])) * max(0.0, float(b[3] - b[1]))
    union = area_a + area_b - inter
    return inter / union if union > 0 else 0.0


def benchmark_classify_pt_vs_onnx(
    weights_pt: Path,
    onnx_path: Path,
    dataset_dir: Path,
    imgsz: int = 224,
) -> dict[str, Any]:
    """Benchmark reproducible CPU (.pt vs .onnx) sobre todas las imágenes test reales de PlantVillage."""
    import onnxruntime as ort
    from ultralytics import YOLO

    test_items = _collect_split_images(dataset_dir, "classify")["test"]
    if not test_items:
        raise RuntimeError(f"Sin imágenes test en {dataset_dir}")

    # Mapear nombres de clase a índices reales del modelo
    t_load0 = time.perf_counter()
    pt_model = YOLO(str(weights_pt))
    pt_load_ms = (time.perf_counter() - t_load0) * 1000.0
    name_to_idx = {v: int(k) for k, v in pt_model.names.items()}

    # Warmup PT
    for _, img_p in test_items[:3]:
        pt_model.predict(str(img_p), imgsz=imgsz, device="cpu", verbose=False)

    pt_lat, pt_preds, pt_probs_top1, gt_labels = [], [], [], []
    for cname, img_p in test_items:
        gt_labels.append(name_to_idx[cname])
        t0 = time.perf_counter()
        res = pt_model.predict(str(img_p), imgsz=imgsz, device="cpu", verbose=False)[0]
        pt_lat.append((time.perf_counter() - t0) * 1000.0)
        pt_preds.append(int(res.probs.top1))
        pt_probs_top1.append(float(res.probs.top1conf))

    # Ultralytics ONNX end-to-end
    t_load_uonnx = time.perf_counter()
    u_onnx_model = YOLO(str(onnx_path), task="classify")
    u_onnx_load_ms = (time.perf_counter() - t_load_uonnx) * 1000.0
    for _, img_p in test_items[:3]:
        u_onnx_model.predict(str(img_p), imgsz=imgsz, device="cpu", verbose=False)
    u_onnx_lat, u_onnx_preds = [], []
    for _, img_p in test_items:
        t0 = time.perf_counter()
        res = u_onnx_model.predict(str(img_p), imgsz=imgsz, device="cpu", verbose=False)[0]
        u_onnx_lat.append((time.perf_counter() - t0) * 1000.0)
        u_onnx_preds.append(int(res.probs.top1))

    # Direct ONNX Runtime InferenceSession (sin sobrecarga de wrapper Ultralytics)
    t_load_ort = time.perf_counter()
    sess = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
    ort_load_ms = (time.perf_counter() - t_load_ort) * 1000.0
    input_name = sess.get_inputs()[0].name

    def _prep_cls(p: Path) -> np.ndarray:
        bgr = cv2.imread(str(p))
        rgb = cv2.cvtColor(cv2.resize(bgr, (imgsz, imgsz), interpolation=cv2.INTER_LINEAR), cv2.COLOR_BGR2RGB)
        return np.transpose(rgb.astype(np.float32) / 255.0, (2, 0, 1))[None, ...]

    sample_x = _prep_cls(test_items[0][1])
    for _ in range(3):
        sess.run(None, {input_name: sample_x})

    ort_lat, ort_preds, ort_probs = [], [], []
    for _, img_p in test_items:
        t0 = time.perf_counter()
        x = _prep_cls(img_p)
        logits = sess.run(None, {input_name: x})[0][0]
        ort_lat.append((time.perf_counter() - t0) * 1000.0)
        ort_preds.append(int(np.argmax(logits)))
        ort_probs.append(float(np.max(logits)))

    top1_pt = sum(int(p == y) for p, y in zip(pt_preds, gt_labels)) / len(gt_labels)
    top1_uonnx = sum(int(p == y) for p, y in zip(u_onnx_preds, gt_labels)) / len(gt_labels)
    top1_ort = sum(int(p == y) for p, y in zip(ort_preds, gt_labels)) / len(gt_labels)
    agreement_uonnx = sum(int(a == b) for a, b in zip(pt_preds, u_onnx_preds)) / len(pt_preds)
    agreement_ort = sum(int(a == b) for a, b in zip(pt_preds, ort_preds)) / len(pt_preds)

    rss_pt = _measure_isolated_rss_mb("pt", weights_pt, test_items[0][1], imgsz)
    rss_ort = _measure_isolated_rss_mb("ort", onnx_path, test_items[0][1], imgsz)

    return {
        "model": "yolo26n_plantvillage_classify",
        "split_evaluated": "test",
        "num_images": len(test_items),
        "imgsz": imgsz,
        "pytorch": {
            "cold_load_ms": round(pt_load_ms, 2),
            "rss_ram_mb": rss_pt,
            "top1_accuracy": round(top1_pt, 4),
            **_latency_stats(pt_lat),
        },
        "onnx_ultralytics": {
            "cold_load_ms": round(u_onnx_load_ms, 2),
            "top1_accuracy": round(top1_uonnx, 4),
            "top1_agreement_vs_pt": round(agreement_uonnx, 4),
            **_latency_stats(u_onnx_lat),
        },
        "onnx_runtime_direct": {
            "cold_load_ms": round(ort_load_ms, 2),
            "rss_ram_mb": rss_ort,
            "top1_accuracy": round(top1_ort, 4),
            "top1_agreement_vs_pt": round(agreement_ort, 4),
            **_latency_stats(ort_lat),
        },
        "speedup_ort_vs_pt": round(statistics.mean(pt_lat) / max(statistics.mean(ort_lat), 1e-6), 2),
        "ram_reduction_pct": round((rss_pt - rss_ort) / max(rss_pt, 1e-6) * 100.0, 2),
    }


def benchmark_detect_pt_vs_onnx(
    weights_pt: Path,
    onnx_path: Path,
    dataset_dir: Path,
    imgsz: int = 640,
) -> dict[str, Any]:
    """Benchmark reproducible CPU (.pt vs .onnx) sobre PlantDoc test (latencia, mAP50, IoU, RSS)."""
    import onnxruntime as ort
    from ultralytics import YOLO

    test_items = _collect_split_images(dataset_dir, "detect")["test"]
    if not test_items:
        raise RuntimeError(f"Sin imágenes test en {dataset_dir}")

    # Evaluación mAP50 y mAP50-95 en test con instancias separadas (evita que .val() altere args de .predict())
    with tempfile.TemporaryDirectory() as tmp:
        runtime_yaml = _runtime_detect_yaml(dataset_dir, Path(tmp))
        val_pt = YOLO(str(weights_pt)).val(data=str(runtime_yaml), split="test", imgsz=imgsz, batch=8, device="cpu", verbose=False, plots=False)
        val_onnx = YOLO(str(onnx_path), task="detect").val(data=str(runtime_yaml), split="test", imgsz=imgsz, batch=1, device="cpu", verbose=False, plots=False)

    t_load0 = time.perf_counter()
    pt_model = YOLO(str(weights_pt))
    pt_load_ms = (time.perf_counter() - t_load0) * 1000.0

    t_load_uonnx = time.perf_counter()
    u_onnx_model = YOLO(str(onnx_path), task="detect")
    u_onnx_load_ms = (time.perf_counter() - t_load_uonnx) * 1000.0

    # Loops secuenciales separados (evita contención de threadpools PyTorch vs ORT)
    for _, img_p in test_items[:3]:
        pt_model.predict(str(img_p), imgsz=imgsz, conf=0.25, device="cpu", verbose=False)

    pt_lat, pt_results = [], []
    for _, img_p in test_items:
        t0 = time.perf_counter()
        res_pt = pt_model.predict(str(img_p), imgsz=imgsz, conf=0.25, device="cpu", verbose=False)[0]
        pt_lat.append((time.perf_counter() - t0) * 1000.0)
        pt_results.append((
            res_pt.boxes.xyxy.cpu().numpy() if len(res_pt.boxes) else np.empty((0, 4)),
            res_pt.boxes.cls.cpu().numpy().astype(int) if len(res_pt.boxes) else np.empty((0,), dtype=int),
        ))

    for _, img_p in test_items[:3]:
        u_onnx_model.predict(str(img_p), imgsz=imgsz, conf=0.25, device="cpu", verbose=False)

    u_onnx_lat, ox_results = [], []
    for _, img_p in test_items:
        t0 = time.perf_counter()
        res_ox = u_onnx_model.predict(str(img_p), imgsz=imgsz, conf=0.25, device="cpu", verbose=False)[0]
        u_onnx_lat.append((time.perf_counter() - t0) * 1000.0)
        ox_results.append((
            res_ox.boxes.xyxy.cpu().numpy() if len(res_ox.boxes) else np.empty((0, 4)),
            res_ox.boxes.cls.cpu().numpy().astype(int) if len(res_ox.boxes) else np.empty((0,), dtype=int),
        ))

    matched_ious = []
    top1_class_matches = 0
    total_pt_boxes = 0

    for (boxes_pt, cls_pt), (boxes_ox, cls_ox) in zip(pt_results, ox_results):
        if len(cls_pt) and len(cls_ox) and cls_pt[0] == cls_ox[0]:
            top1_class_matches += 1
        elif len(cls_pt) == 0 and len(cls_ox) == 0:
            top1_class_matches += 1

        total_pt_boxes += len(boxes_pt)
        for b_pt, c_pt in zip(boxes_pt, cls_pt):
            best_iou = 0.0
            for b_ox, c_ox in zip(boxes_ox, cls_ox):
                if c_pt == c_ox:
                    best_iou = max(best_iou, _box_iou_xyxy(b_pt, b_ox))
            matched_ious.append(best_iou)

    # Direct ONNX Runtime session (tensor forward pass sin NMS/plot overhead)
    t_load_ort = time.perf_counter()
    sess = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
    ort_load_ms = (time.perf_counter() - t_load_ort) * 1000.0
    input_name = sess.get_inputs()[0].name

    def _prep_det(p: Path) -> np.ndarray:
        bgr = cv2.imread(str(p))
        rgb = cv2.cvtColor(cv2.resize(bgr, (imgsz, imgsz), interpolation=cv2.INTER_LINEAR), cv2.COLOR_BGR2RGB)
        return np.transpose(rgb.astype(np.float32) / 255.0, (2, 0, 1))[None, ...]

    sample_x = _prep_det(test_items[0][1])
    for _ in range(3):
        sess.run(None, {input_name: sample_x})
    ort_lat = []
    for _, img_p in test_items:
        t0 = time.perf_counter()
        x = _prep_det(img_p)
        sess.run(None, {input_name: x})
        ort_lat.append((time.perf_counter() - t0) * 1000.0)

    rss_pt = _measure_isolated_rss_mb("pt", weights_pt, test_items[0][1], imgsz)
    rss_ort = _measure_isolated_rss_mb("ort", onnx_path, test_items[0][1], imgsz)

    return {
        "model": "yolo26n_plantdoc_detect",
        "split_evaluated": "test",
        "num_images": len(test_items),
        "imgsz": imgsz,
        "pytorch": {
            "cold_load_ms": round(pt_load_ms, 2),
            "rss_ram_mb": rss_pt,
            "precision": round(float(val_pt.results_dict["metrics/precision(B)"]), 4),
            "recall": round(float(val_pt.results_dict["metrics/recall(B)"]), 4),
            "mAP50": round(float(val_pt.results_dict["metrics/mAP50(B)"]), 4),
            "mAP50_95": round(float(val_pt.results_dict["metrics/mAP50-95(B)"]), 4),
            **_latency_stats(pt_lat),
        },
        "onnx_ultralytics": {
            "cold_load_ms": round(u_onnx_load_ms, 2),
            "precision": round(float(val_onnx.results_dict["metrics/precision(B)"]), 4),
            "recall": round(float(val_onnx.results_dict["metrics/recall(B)"]), 4),
            "mAP50": round(float(val_onnx.results_dict["metrics/mAP50(B)"]), 4),
            "mAP50_95": round(float(val_onnx.results_dict["metrics/mAP50-95(B)"]), 4),
            "mean_matched_iou_vs_pt": round(float(np.mean(matched_ious)) if matched_ious else 1.0, 4),
            "top_detection_class_agreement": round(top1_class_matches / len(test_items), 4),
            "total_pt_boxes_evaluated": int(total_pt_boxes),
            **_latency_stats(u_onnx_lat),
        },
        "onnx_runtime_direct": {
            "cold_load_ms": round(ort_load_ms, 2),
            "rss_ram_mb": rss_ort,
            **_latency_stats(ort_lat),
        },
        "speedup_uonnx_vs_pt": round(statistics.mean(pt_lat) / max(statistics.mean(u_onnx_lat), 1e-6), 2),
        "speedup_ort_vs_pt": round(statistics.mean(pt_lat) / max(statistics.mean(ort_lat), 1e-6), 2),
        "ram_reduction_pct": round((rss_pt - rss_ort) / max(rss_pt, 1e-6) * 100.0, 2),
    }


def run_dry_run_check(
    processed_dir: Path,
    tracking_db: Path,
    out_json: Path | None = None,
) -> dict[str, Any]:
    """Ejecuta auditoría completa de fuga (SHA-256 + dHash), desbalanceo y planes reproducibles."""
    set_global_seeds(SEED)
    pv_dir = processed_dir / "papa_plantvillage_clasificacion"
    pd_dir = processed_dir / "papa_plantdoc_yolo"

    pv_leak = audit_dataset_leakage(pv_dir, "classify")
    pd_leak = audit_dataset_leakage(pd_dir, "detect")
    pv_cfg = build_training_config("plantvillage", pv_dir)
    pd_cfg = build_training_config("plantdoc", pd_dir)

    report = {
        "modo": "dry-run-check",
        "seed": SEED,
        "plantvillage_leakage": pv_leak,
        "plantdoc_leakage": pd_leak,
        "plantvillage_config": pv_cfg,
        "plantdoc_config": pd_cfg,
    }

    tracker = ExperimentTracker(tracking_db)
    with tracker.run("vision_dry_run_check", run_name="leakage_and_config_audit", seed=SEED) as run_id:
        tracker.log_params(run_id, {
            "pv_imbalance_ratio": pv_cfg["imbalance"]["imbalance_ratio"],
            "pd_imbalance_ratio": pd_cfg["imbalance"]["imbalance_ratio"],
            "amp": True,
            "cos_lr": True,
            "patience": 15,
        })
        tracker.log_metrics(run_id, {
            "pv_exact_cross_split": float(pv_leak["exact_pixel_sha_cross_split"]),
            "pv_dhash_strict_cross": float(pv_leak["dhash_strict_cross_split_count"]),
            "pv_dhash_near_cross": float(pv_leak["dhash_near_cross_split_count"]),
            "pd_exact_cross_split": float(pd_leak["exact_pixel_sha_cross_split"]),
            "pd_dhash_strict_cross": float(pd_leak["dhash_strict_cross_split_count"]),
            "pd_dhash_near_cross": float(pd_leak["dhash_near_cross_split_count"]),
        })
        if out_json is not None:
            out_json.parent.mkdir(parents=True, exist_ok=True)
            out_json.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
            tracker.log_artifact(run_id, out_json)

    print(json.dumps(report, indent=2, ensure_ascii=False))
    return report


def run_benchmark_onnx(
    models_dir: Path,
    processed_dir: Path,
    onnx_dir: Path,
    tracking_db: Path,
    out_json: Path | None = None,
) -> dict[str, Any]:
    """Exporta ONNX a onnx_dir (fuera de entrenados_colab) y mide latencia/RAM/paridad en CPU."""
    set_global_seeds(SEED)
    onnx_dir.mkdir(parents=True, exist_ok=True)

    cls_pt = models_dir / "yolo26n_plantvillage_classify" / "weights" / "best.pt"
    det_pt = models_dir / "yolo26n_plantdoc_detect" / "weights" / "best.pt"
    cls_onnx = onnx_dir / "yolo26n_plantvillage_classify.onnx"
    det_onnx = onnx_dir / "yolo26n_plantdoc_detect.onnx"

    cls_export = export_model_to_onnx_safe(cls_pt, cls_onnx, imgsz=224)
    det_export = export_model_to_onnx_safe(det_pt, det_onnx, imgsz=640)

    cls_bench = benchmark_classify_pt_vs_onnx(
        cls_pt, cls_onnx, processed_dir / "papa_plantvillage_clasificacion", imgsz=224
    )
    det_bench = benchmark_detect_pt_vs_onnx(
        det_pt, det_onnx, processed_dir / "papa_plantdoc_yolo", imgsz=640
    )

    result = {
        "modo": "benchmark-onnx",
        "exports": [cls_export, det_export],
        "benchmarks": {
            "yolo26n_plantvillage_classify": cls_bench,
            "yolo26n_plantdoc_detect": det_bench,
        },
    }

    tracker = ExperimentTracker(tracking_db)
    with tracker.run("vision_benchmark_onnx", run_name="cpu_pt_vs_onnx", seed=SEED) as run_id:
        tracker.log_metrics(run_id, {
            "cls_pt_mean_ms": cls_bench["pytorch"]["mean_ms"],
            "cls_ort_mean_ms": cls_bench["onnx_runtime_direct"]["mean_ms"],
            "cls_pt_top1": cls_bench["pytorch"]["top1_accuracy"],
            "cls_ort_top1": cls_bench["onnx_runtime_direct"]["top1_accuracy"],
            "cls_pt_rss_mb": cls_bench["pytorch"]["rss_ram_mb"],
            "cls_ort_rss_mb": cls_bench["onnx_runtime_direct"]["rss_ram_mb"],
            "det_pt_mean_ms": det_bench["pytorch"]["mean_ms"],
            "det_uonnx_mean_ms": det_bench["onnx_ultralytics"]["mean_ms"],
            "det_ort_mean_ms": det_bench["onnx_runtime_direct"]["mean_ms"],
            "det_pt_map50": det_bench["pytorch"]["mAP50"],
            "det_uonnx_map50": det_bench["onnx_ultralytics"]["mAP50"],
            "det_mean_iou": det_bench["onnx_ultralytics"]["mean_matched_iou_vs_pt"],
            "det_pt_rss_mb": det_bench["pytorch"]["rss_ram_mb"],
            "det_ort_rss_mb": det_bench["onnx_runtime_direct"]["rss_ram_mb"],
        })
        tracker.log_artifact(run_id, cls_onnx)
        tracker.log_artifact(run_id, det_onnx)
        if out_json is not None:
            out_json.parent.mkdir(parents=True, exist_ok=True)
            out_json.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
            tracker.log_artifact(run_id, out_json)

    print(json.dumps(result, indent=2, ensure_ascii=False))
    return result


def run_train_mejorado(
    source: str,
    processed_dir: Path,
    out_dir: Path,
    tracking_db: Path,
    epochs: int,
    batch: int | None,
    patience: int,
    nbs: int,
    balance_classify: bool,
    resume_checkpoint: Path | None,
    dry_run: bool,
) -> dict[str, Any]:
    """Ejecuta (o valida con --dry-run) el entrenamiento reproducible mejorado para Colab GPU."""
    set_global_seeds(SEED)
    folder = "papa_plantvillage_clasificacion" if source == "plantvillage" else "papa_plantdoc_yolo"
    dataset_dir = processed_dir / folder
    task = "classify" if source == "plantvillage" else "detect"

    leakage = audit_dataset_leakage(dataset_dir, task)
    if not leakage["leakage_free_exact"]:
        raise RuntimeError(f"Fuga exacta detectada en {dataset_dir}: {leakage}")

    cfg = build_training_config(
        source=source,
        dataset_dir=dataset_dir,
        epochs=epochs,
        batch=batch,
        nbs=nbs,
        patience=patience,
        resume_checkpoint=resume_checkpoint,
    )

    out_dir.mkdir(parents=True, exist_ok=True)
    train_data_arg: str
    if task == "classify" and balance_classify:
        balanced_dir = out_dir / "balanced_plantvillage_view"
        build_balanced_classify_view(dataset_dir, balanced_dir)
        train_data_arg = str(balanced_dir)
        cfg["balanced_oversampling_applied"] = True
    elif task == "detect":
        train_data_arg = str(_runtime_detect_yaml(dataset_dir, out_dir))
        cfg["balanced_oversampling_applied"] = False
    else:
        train_data_arg = str(dataset_dir)
        cfg["balanced_oversampling_applied"] = False

    if dry_run:
        plan = {"modo": "train-mejorado-dry-run", "leakage": leakage, "config": cfg, "train_data_arg": train_data_arg}
        (out_dir / f"plan_train_{source}.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
        print(json.dumps(plan, indent=2, ensure_ascii=False))
        return plan

    import torch
    from ultralytics import YOLO

    device = 0 if torch.cuda.is_available() else "cpu"
    tracker = ExperimentTracker(tracking_db)
    with tracker.run(f"vision_train_{source}", run_name=f"{cfg['family']}n_mejorado", seed=SEED) as run_id:
        tracker.log_params(run_id, {
            "source": source,
            "epochs": epochs,
            "batch": cfg["batch"],
            "nbs": nbs,
            "amp": cfg["amp"],
            "cos_lr": cfg["cos_lr"],
            "patience": patience,
            "device": str(device),
            "balance_classify": balance_classify,
        })
        model = YOLO(str(resume_checkpoint)) if resume_checkpoint else YOLO(cfg["initial_weights"])
        train_kwargs = {
            "data": train_data_arg,
            "epochs": epochs,
            "imgsz": cfg["imgsz"],
            "batch": cfg["batch"],
            "nbs": nbs,
            "seed": SEED,
            "deterministic": True,
            "amp": cfg["amp"],
            "cos_lr": cfg["cos_lr"],
            "patience": patience,
            "save_period": cfg["save_period"],
            "optimizer": cfg["optimizer"],
            "lr0": cfg["lr0"],
            "lrf": cfg["lrf"],
            "device": device,
            "project": str(out_dir / "runs"),
            "name": f"{cfg['family']}n_{source}_mejorado",
        }
        if resume_checkpoint:
            train_kwargs["resume"] = True
        model.train(**train_kwargs)

        best_pt = Path(model.trainer.save_dir) / "weights" / "best.pt"
        val_res = YOLO(str(best_pt)).val(data=train_data_arg, split="val", imgsz=cfg["imgsz"], device=device)
        test_res = YOLO(str(best_pt)).val(data=train_data_arg, split="test", imgsz=cfg["imgsz"], device=device)

        val_metrics = {f"val_{k}": float(v) for k, v in val_res.results_dict.items()}
        test_metrics = {f"test_{k}": float(v) for k, v in test_res.results_dict.items()}
        tracker.log_metrics(run_id, {**val_metrics, **test_metrics})
        tracker.log_artifact(run_id, best_pt)
        summary = {"run_id": run_id, "best_pt": str(best_pt), "val": val_metrics, "test": test_metrics}
        (out_dir / f"result_train_{source}.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        return summary


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pipeline mejorado de entrenamiento y benchmark ONNX de Visión")
    parser.add_argument(
        "--modo",
        choices=("dry-run-check", "benchmark-onnx", "train-mejorado"),
        required=True,
        help="Modo de ejecución",
    )
    parser.add_argument("--source", choices=("plantvillage", "plantdoc"), default="plantdoc")
    parser.add_argument("--processed-dir", type=Path, default=BASE_DIR / "data" / "processed")
    parser.add_argument("--models-dir", type=Path, default=BASE_DIR / "data" / "models" / "entrenados_colab")
    parser.add_argument("--onnx-dir", type=Path, default=BASE_DIR / "mejoras" / "benchmarks" / "modelos_onnx")
    parser.add_argument("--out-dir", type=Path, default=BASE_DIR / "mejoras" / "benchmarks" / "vision_mejorado")
    parser.add_argument("--out-json", type=Path, default=None)
    parser.add_argument("--tracking-db", type=Path, default=DEFAULT_TRACKING_DB)
    parser.add_argument("--epochs", type=int, default=80)
    parser.add_argument("--batch", type=int, default=None)
    parser.add_argument("--patience", type=int, default=15)
    parser.add_argument("--nbs", type=int, default=64)
    parser.add_argument("--balance-classify", action="store_true", help="Aplica vista balanceada no destructiva en PlantVillage")
    parser.add_argument("--resume-checkpoint", type=Path, default=None)
    parser.add_argument("--dry-run", action="store_true", help="Valida train-mejorado sin lanzar entrenamiento GPU")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.modo == "dry-run-check":
        run_dry_run_check(processed_dir=args.processed_dir, tracking_db=args.tracking_db, out_json=args.out_json)
    elif args.modo == "benchmark-onnx":
        run_benchmark_onnx(
            models_dir=args.models_dir,
            processed_dir=args.processed_dir,
            onnx_dir=args.onnx_dir,
            tracking_db=args.tracking_db,
            out_json=args.out_json,
        )
    elif args.modo == "train-mejorado":
        run_train_mejorado(
            source=args.source,
            processed_dir=args.processed_dir,
            out_dir=args.out_dir,
            tracking_db=args.tracking_db,
            epochs=args.epochs,
            batch=args.batch,
            patience=args.patience,
            nbs=args.nbs,
            balance_classify=args.balance_classify,
            resume_checkpoint=args.resume_checkpoint,
            dry_run=args.dry_run,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
