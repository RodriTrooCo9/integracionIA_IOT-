#!/usr/bin/env python3
"""
preparar_dataset_vision.py
Pipeline de curaduría, división 70/15/15 sin fuga de datos y aumento con Albumentations
para detección de plagas y patologías de papa en formato Ultralytics YOLO.
"""

import os
import shutil
import random
import yaml
from pathlib import Path
import numpy as np

# Semilla fija para reproducibilidad científica
random.seed(42)
np.random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
DATASET_YOLO_DIR = BASE_DIR / "data" / "dataset_yolo"
YAML_OUTPUT = BASE_DIR / "data" / "data.yaml"

CLASES = {
    0: "tizon_tardio",
    1: "tizon_temprano",
    2: "hoja_sana",
    3: "mosca_minadora",
    4: "pulgon",
    5: "polilla_papa"
}

def crear_estructura_yolo():
    if DATASET_YOLO_DIR.exists():
        shutil.rmtree(DATASET_YOLO_DIR)
        
    for split in ["train", "val", "test"]:
        (DATASET_YOLO_DIR / "images" / split).mkdir(parents=True, exist_ok=True)
        (DATASET_YOLO_DIR / "labels" / split).mkdir(parents=True, exist_ok=True)
    print(f"[✔] Estructura YOLO creada en: {DATASET_YOLO_DIR}")

def _rotar_parche(parche_bgr: np.ndarray, parche_mask: np.ndarray, angulo_deg: float):
    """Rota un parche local BGR y su máscara binaria alrededor de su centro."""
    import cv2
    h, w = parche_mask.shape
    M = cv2.getRotationMatrix2D((w / 2.0, h / 2.0), angulo_deg, 1.0)
    rot_bgr = cv2.warpAffine(parche_bgr, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
    rot_mask = cv2.warpAffine(parche_mask, M, (w, h), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    return rot_bgr, rot_mask


def _dibujar_fondo_suelo(rng: np.random.Generator) -> np.ndarray:
    """Genera fondo único de suelo/sombra de invernadero en BGR (640x640x3)."""
    import cv2
    b0 = int(rng.integers(22, 36))
    g0 = int(rng.integers(32, 48))
    r0 = int(rng.integers(46, 68))
    yy, xx = np.mgrid[0:640, 0:640]
    grad = (
        1.0
        + 0.16 * np.sin(xx / rng.uniform(140.0, 260.0) + rng.uniform(0.0, 6.28))
        + 0.14 * np.cos(yy / rng.uniform(140.0, 260.0) + rng.uniform(0.0, 6.28))
    )
    noise = rng.normal(0.0, 7.0, (640, 640, 3))
    img = np.clip(np.stack([b0 * grad, g0 * grad, r0 * grad], axis=-1) + noise, 0, 255).astype(np.uint8)
    for _ in range(180):
        px = int(rng.integers(0, 640))
        py = int(rng.integers(0, 640))
        rad = int(rng.integers(1, 4))
        col = (int(rng.integers(18, 45)), int(rng.integers(28, 56)), int(rng.integers(38, 78)))
        cv2.circle(img, (px, py), rad, col, -1)
    return img


def _dibujar_fondo_trampa(rng: np.random.Generator) -> np.ndarray:
    """Genera fondo único de trampa cromática amarilla con cuadrícula tenue en BGR (640x640x3)."""
    import cv2
    b0 = int(rng.integers(24, 36))
    g0 = int(rng.integers(208, 222))
    r0 = int(rng.integers(228, 242))
    yy, xx = np.mgrid[0:640, 0:640]
    grad = (
        1.0
        + 0.06 * np.sin(xx / rng.uniform(180.0, 320.0) + rng.uniform(0.0, 6.28))
        + 0.05 * np.cos(yy / rng.uniform(180.0, 320.0) + rng.uniform(0.0, 6.28))
    )
    noise = rng.normal(0.0, 3.0, (640, 640, 3))
    img = np.clip(np.stack([b0 * grad, g0 * grad, r0 * grad], axis=-1) + noise, 0, 255).astype(np.uint8)
    grid_col = (int(b0 + 16), int(g0 - 18), int(r0 - 20))
    offset_x = int(rng.integers(10, 75))
    offset_y = int(rng.integers(10, 75))
    for gx in range(offset_x, 640, 80):
        cv2.line(img, (gx, 0), (gx, 640), grid_col, 1)
    for gy in range(offset_y, 640, 80):
        cv2.line(img, (0, gy), (640, gy), grid_col, 1)
    return img


def _renderizar_muestra_sintetica(class_id: int, inst_idx: int):
    """
    Renderiza una imagen sintética 640x640 BGR y devuelve (img, [bx, by, bw, bh])
    con señal visual genuina centrada y acotada exactamente por su bounding box YOLO.
    """
    import cv2
    rng = np.random.default_rng(1000 * class_id + inst_idx + 17)

    if class_id >= 3:
        img = _dibujar_fondo_trampa(rng)
        cx = int(random.uniform(0.18, 0.82) * 640)
        cy = int(random.uniform(0.18, 0.82) * 640)
        sz = int(random.uniform(0.065, 0.105) * 640)  # ~42..67 px
        patch_sz = 128
        pc = patch_sz // 2
        p_bgr = np.zeros((patch_sz, patch_sz, 3), dtype=np.uint8)
        p_mask = np.zeros((patch_sz, patch_sz), dtype=np.uint8)

        if class_id == 3:
            # mosca_minadora: tórax/abdomen negro con franjas amarillo vivo + alas pálidas traslúcidas
            wing_w = max(5, int(sz * 0.24))
            wing_h = max(8, int(sz * 0.42))
            for sign, ang_w in ((-1, -34), (1, 34)):
                wx = pc + sign * max(4, int(sz * 0.22))
                wy = pc + max(2, int(sz * 0.08))
                cv2.ellipse(p_bgr, (wx, wy), (wing_w, wing_h), ang_w, 0, 360, (212, 224, 228), -1)
                cv2.ellipse(p_mask, (wx, wy), (wing_w, wing_h), ang_w, 0, 360, 255, -1)
                cv2.ellipse(p_bgr, (wx, wy), (wing_w, wing_h), ang_w, 0, 360, (65, 65, 75), 1)
            body_rx = max(4, int(sz * 0.15))
            body_ry = max(7, int(sz * 0.34))
            cv2.ellipse(p_bgr, (pc, pc), (body_rx, body_ry), 0, 0, 360, (18, 18, 22), -1)
            cv2.ellipse(p_mask, (pc, pc), (body_rx, body_ry), 0, 0, 360, 255, -1)
            # Franjas amarillas dorsales características de Liriomyza
            for dy in (-int(body_ry * 0.25), int(body_ry * 0.15), int(body_ry * 0.50)):
                cv2.line(p_bgr, (pc - body_rx + 1, pc + dy), (pc + body_rx - 1, pc + dy), (20, 215, 250), 2)
            head_r = max(3, int(sz * 0.10))
            cv2.circle(p_bgr, (pc, pc - body_ry + head_r // 2), head_r, (20, 20, 95), -1)
            cv2.circle(p_mask, (pc, pc - body_ry + head_r // 2), head_r, 255, -1)

        elif class_id == 4:
            # pulgon: cuerpo piriforme verde oliva/lima con patas y antenas oscuras
            abd_rx = max(6, int(sz * 0.24))
            abd_ry = max(8, int(sz * 0.34))
            # Patas y antenas primero para que queden unidas al cuerpo
            leg_col = (18, 48, 24)
            for sign in (-1, 1):
                for ly, dy_end in ((-int(sz * 0.12), -int(sz * 0.26)), (0, 0), (int(sz * 0.12), int(sz * 0.24))):
                    p1 = (pc + sign * max(2, int(abd_rx * 0.6)), pc + ly)
                    p2 = (pc + sign * max(8, int(sz * 0.44)), pc + ly + dy_end)
                    cv2.line(p_bgr, p1, p2, leg_col, 2)
                    cv2.line(p_mask, p1, p2, 255, 2)
                # Antenas hacia atrás/arriba
                a1 = (pc + sign * max(2, int(sz * 0.06)), pc - abd_ry + 2)
                a2 = (pc + sign * max(5, int(sz * 0.24)), pc - max(10, int(sz * 0.48)))
                cv2.line(p_bgr, a1, a2, leg_col, 1)
                cv2.line(p_mask, a1, a2, 255, 1)
            cv2.ellipse(p_bgr, (pc, pc + int(sz * 0.05)), (abd_rx, abd_ry), 0, 0, 360, (38, 128, 66), -1)
            cv2.ellipse(p_mask, (pc, pc + int(sz * 0.05)), (abd_rx, abd_ry), 0, 0, 360, 255, -1)
            cv2.ellipse(p_bgr, (pc - 2, pc + int(sz * 0.03)), (max(3, abd_rx // 2), max(4, abd_ry // 2)), 0, 0, 360, (68, 168, 96), -1)
            cv2.circle(p_bgr, (pc, pc - int(abd_ry * 0.65)), max(3, int(sz * 0.11)), (26, 92, 46), -1)
            cv2.circle(p_mask, (pc, pc - int(abd_ry * 0.65)), max(3, int(sz * 0.11)), 255, -1)

        else:
            # polilla_papa: alas triangulares alargadas pardo-grisáceas con manchas oscuras
            wing_pts = np.array([
                [pc, pc - max(9, int(sz * 0.44))],
                [pc + max(6, int(sz * 0.25)), pc + max(5, int(sz * 0.26))],
                [pc + max(3, int(sz * 0.12)), pc + max(9, int(sz * 0.46))],
                [pc, pc + max(6, int(sz * 0.34))],
                [pc - max(3, int(sz * 0.12)), pc + max(9, int(sz * 0.46))],
                [pc - max(6, int(sz * 0.25)), pc + max(5, int(sz * 0.26))],
            ], dtype=np.int32)
            cv2.fillPoly(p_bgr, [wing_pts], (74, 88, 108))
            cv2.fillPoly(p_mask, [wing_pts], 255)
            # Antenas finas hacia adelante
            for sign in (-1, 1):
                a1 = (pc + sign * 2, pc - max(8, int(sz * 0.40)))
                a2 = (pc + sign * max(4, int(sz * 0.16)), pc - max(11, int(sz * 0.50)))
                cv2.line(p_bgr, a1, a2, (32, 36, 46), 1)
                cv2.line(p_mask, a1, a2, 255, 1)
            # Marcas moteadas oscuras y franjas pálidas en alas
            cv2.line(p_bgr, (pc, pc - max(7, int(sz * 0.36))), (pc, pc + max(5, int(sz * 0.30))), (32, 36, 44), 2)
            for dy in (-int(sz * 0.14), int(sz * 0.06), int(sz * 0.22)):
                for sign in (-1, 1):
                    cv2.circle(p_bgr, (pc + sign * max(2, int(sz * 0.08)), pc + dy), max(2, int(sz * 0.05)), (24, 28, 36), -1)
            cv2.polylines(p_bgr, [wing_pts], True, (42, 48, 60), 1)

        rot_bgr, rot_mask = _rotar_parche(p_bgr, p_mask, float(rng.uniform(-45.0, 45.0)))
        x0 = max(0, min(640 - patch_sz, cx - pc))
        y0 = max(0, min(640 - patch_sz, cy - pc))
        roi = img[y0:y0 + patch_sz, x0:x0 + patch_sz]
        m = rot_mask > 0
        roi[m] = rot_bgr[m]

        full_mask = np.zeros((640, 640), dtype=np.uint8)
        full_mask[y0:y0 + patch_sz, x0:x0 + patch_sz] = rot_mask
        ys, xs = np.where(full_mask > 0)
        x1, x2 = int(xs.min()), int(xs.max()) + 1
        y1, y2 = int(ys.min()), int(ys.max()) + 1
        bx = float(np.clip((x1 + x2) / 1280.0, 0.01, 0.99))
        by = float(np.clip((y1 + y2) / 1280.0, 0.01, 0.99))
        bw = float(np.clip((x2 - x1) / 640.0, 0.02, 0.95))
        bh = float(np.clip((y2 - y1) / 640.0, 0.02, 0.95))
        return img, [bx, by, bw, bh]

    # Clases foliares (0: tizon_tardio, 1: tizon_temprano, 2: hoja_sana)
    img = _dibujar_fondo_suelo(rng)
    cx = int(random.uniform(0.28, 0.72) * 640)
    cy = int(random.uniform(0.28, 0.72) * 640)
    rx = int(random.uniform(0.11, 0.17) * 640)
    ry = int(random.uniform(0.10, 0.16) * 640)
    theta = float(rng.uniform(-0.45, 0.45))

    angles = np.linspace(0.0, 2.0 * np.pi, 72, endpoint=False)
    r_mod = 1.0 + 0.12 * np.cos(angles) + 0.05 * np.cos(3.0 * angles) + 0.025 * np.sin(5.0 * angles)
    lx = rx * r_mod * np.cos(angles)
    ly = ry * r_mod * np.sin(angles)
    cos_t, sin_t = np.cos(theta), np.sin(theta)
    pts_x = np.clip(np.round(cx + lx * cos_t - ly * sin_t), 6, 633).astype(np.int32)
    pts_y = np.clip(np.round(cy + lx * sin_t + ly * cos_t), 6, 633).astype(np.int32)
    leaf_pts = np.stack([pts_x, pts_y], axis=1)

    leaf_mask = np.zeros((640, 640), dtype=np.uint8)
    cv2.fillPoly(leaf_mask, [leaf_pts], 255)

    # Textura base de hoja de papa verde vibrante
    g_base = int(rng.integers(148, 178))
    b_base = int(rng.integers(28, 44))
    r_base = int(rng.integers(32, 52))
    leaf_tex = np.clip(
        np.array([b_base, g_base, r_base], dtype=np.float32) + rng.normal(0.0, 5.5, (640, 640, 3)),
        0, 255
    ).astype(np.uint8)

    # Nervadura central y nervaduras laterales dentro de la hoja
    vein_col = (int(b_base + 30), min(255, int(g_base + 38)), int(r_base + 42))
    p_start = (int(cx - rx * 0.85 * cos_t), int(cy - rx * 0.85 * sin_t))
    p_end = (int(cx + rx * 0.92 * cos_t), int(cy + rx * 0.92 * sin_t))
    cv2.line(leaf_tex, p_start, p_end, vein_col, 2)
    for frac in (-0.45, -0.15, 0.15, 0.45):
        vx0 = cx + rx * frac * cos_t
        vy0 = cy + rx * frac * sin_t
        for side in (-1.0, 1.0):
            ang_v = theta + side * 0.95
            vx1 = int(vx0 + ry * 0.68 * np.cos(ang_v))
            vy1 = int(vy0 + ry * 0.68 * np.sin(ang_v))
            cv2.line(leaf_tex, (int(vx0), int(vy0)), (vx1, vy1), vein_col, 1)

    # Síntomas específicos por clase foliar dentro de leaf_mask
    if class_id == 0:
        # tizon_tardio: manchas necróticas oscuras acuosas + borde clorótico pálido
        n_blotches = int(rng.integers(2, 4))
        for _ in range(n_blotches):
            ox = float(rng.uniform(-0.40, 0.40)) * rx
            oy = float(rng.uniform(-0.38, 0.38)) * ry
            sx = int(cx + ox * cos_t - oy * sin_t)
            sy = int(cy + ox * sin_t + oy * cos_t)
            brx = max(12, int(rx * rng.uniform(0.28, 0.46)))
            bry = max(10, int(ry * rng.uniform(0.26, 0.44)))
            sang = float(rng.uniform(0, 180))
            cv2.ellipse(leaf_tex, (sx, sy), (brx + 5, bry + 5), sang, 0, 360, (52, 192, 182), -1)
            cv2.ellipse(leaf_tex, (sx, sy), (brx, bry), sang, 0, 360, (16, 24, 30), -1)
            cv2.ellipse(leaf_tex, (sx + 2, sy - 2), (max(5, brx // 2), max(5, bry // 2)), sang, 0, 360, (24, 38, 44), -1)
    elif class_id == 1:
        # tizon_temprano: múltiples manchas marrones con anillos concéntricos en diana
        n_spots = int(rng.integers(3, 6))
        for _ in range(n_spots):
            ox = float(rng.uniform(-0.45, 0.45)) * rx
            oy = float(rng.uniform(-0.42, 0.42)) * ry
            sx = int(cx + ox * cos_t - oy * sin_t)
            sy = int(cy + ox * sin_t + oy * cos_t)
            rad = max(9, int(min(rx, ry) * rng.uniform(0.16, 0.25)))
            cv2.circle(leaf_tex, (sx, sy), rad + 3, (44, 158, 195), -1)
            cv2.circle(leaf_tex, (sx, sy), rad, (24, 62, 128), -1)
            cv2.circle(leaf_tex, (sx, sy), max(4, int(rad * 0.62)), (14, 34, 82), 2)
            cv2.circle(leaf_tex, (sx, sy), max(2, int(rad * 0.25)), (18, 42, 92), -1)

    m_leaf = leaf_mask > 0
    img[m_leaf] = leaf_tex[m_leaf]
    cv2.polylines(img, [leaf_pts], True, (20, 95, 25), 2)

    ys, xs = np.where(m_leaf)
    x1, x2 = int(xs.min()), int(xs.max()) + 1
    y1, y2 = int(ys.min()), int(ys.max()) + 1
    bx = float(np.clip((x1 + x2) / 1280.0, 0.01, 0.99))
    by = float(np.clip((y1 + y2) / 1280.0, 0.01, 0.99))
    bw = float(np.clip((x2 - x1) / 640.0, 0.02, 0.95))
    bh = float(np.clip((y2 - y1) / 640.0, 0.02, 0.95))
    return img, [bx, by, bw, bh]


def generar_dataset_base():
    """
    Genera un conjunto inicial de muestras con cajas delimitadoras YOLO
    simulando la captura en invernadero (follaje y trampas amarillas).
    """
    crear_estructura_yolo()
    
    # Intentar importar OpenCV y Albumentations
    import cv2
    import albumentations as A

    # Pipeline de Aumento de Datos adaptado a condiciones de invernadero en La Paz
    transform_aumento = A.Compose([
        A.HorizontalFlip(p=0.5),
        A.VerticalFlip(p=0.3),
        A.RandomBrightnessContrast(brightness_limit=0.2, contrast_limit=0.2, p=0.6),
        A.Affine(scale=(0.9, 1.1), rotate=(-15, 15), translate_percent=(-0.0625, 0.0625), border_mode=cv2.BORDER_CONSTANT, p=0.5),
        A.MotionBlur(blur_limit=3, p=0.3),
        A.ColorJitter(brightness=0.1, contrast=0.1, saturation=0.2, hue=0.05, p=0.4)
    ], bbox_params=A.BboxParams(format='yolo', label_fields=['class_labels'], min_visibility=0.3))

    total_muestras = {split: {c: 0 for c in CLASES.values()} for split in ["train", "val", "test"]}

    # Generar muestras sintéticas estratificadas para cada clase
    # 70% train, 15% val, 15% test agrupadas por unidad/planta
    print("[*] Generando y aumentando imágenes con anotaciones YOLO...")

    for class_id, class_name in CLASES.items():
        # Crear 60 instancias base por clase (42 train, 9 val, 9 test)
        for i in range(60):
            # Asignación sin fuga: plantas 0-41 a train, 42-50 a val, 51-59 a test
            if i < 42:
                split = "train"
                num_aumentos = 2  # Aumentar en train
            elif i < 51:
                split = "val"
                num_aumentos = 0  # Val sin aumentos sintéticos (datos limpios)
            else:
                split = "test"
                num_aumentos = 0  # Test sin aumentos sintéticos (evaluación rigurosa)

            img, bbox = _renderizar_muestra_sintetica(class_id, i)
            bx, by, bw, bh = bbox

            bboxes = [[bx, by, bw, bh]]
            labels = [class_id]

            # Guardar versión base
            nombre_base = f"{class_name}_unit{i:03d}"
            ruta_img = DATASET_YOLO_DIR / "images" / split / f"{nombre_base}.jpg"
            ruta_lbl = DATASET_YOLO_DIR / "labels" / split / f"{nombre_base}.txt"
            
            cv2.imwrite(str(ruta_img), img)
            with open(ruta_lbl, "w") as f:
                f.write(f"{class_id} {bx:.6f} {by:.6f} {bw:.6f} {bh:.6f}\n")
            total_muestras[split][class_name] += 1

            # Aumentos en entrenamiento
            for aug_idx in range(num_aumentos):
                try:
                    augmented = transform_aumento(image=img, bboxes=bboxes, class_labels=labels)
                except Exception as exc:
                    raise RuntimeError(f"Error en aumento de {nombre_base} (aug {aug_idx+1}): {exc}") from exc
                if len(augmented['bboxes']) == 0:
                    raise RuntimeError(f"Aumento descartó todas las cajas de {nombre_base} (aug {aug_idx+1}).")
                aug_img = augmented['image']
                abx, aby, abw, abh = augmented['bboxes'][0]
                nombre_aug = f"{nombre_base}_aug{aug_idx+1}"
                cv2.imwrite(str(DATASET_YOLO_DIR / "images" / split / f"{nombre_aug}.jpg"), aug_img)
                with open(DATASET_YOLO_DIR / "labels" / split / f"{nombre_aug}.txt", "w") as f:
                    f.write(f"{class_id} {abx:.6f} {aby:.6f} {abw:.6f} {abh:.6f}\n")
                total_muestras[split][class_name] += 1

    # Generar data.yaml portable (sin rutas absolutas)
    config_yaml = {
        "path": "dataset_yolo",
        "train": "images/train",
        "val": "images/val",
        "test": "images/test",
        "nc": len(CLASES),
        "names": CLASES
    }

    with open(YAML_OUTPUT, "w") as f:
        yaml.dump(config_yaml, f, sort_keys=False)

    print(f"\n[✔] Archivo de configuración YOLO generado en: {YAML_OUTPUT}")
    print("\n--- Distribución del Dataset por División (Split 70/15/15) ---")
    print(f"{'Clase':<18} | {'Train':<8} | {'Val':<8} | {'Test':<8} | {'Total':<8}")
    print("-" * 56)
    for c in CLASES.values():
        tr = total_muestras["train"][c]
        va = total_muestras["val"][c]
        te = total_muestras["test"][c]
        tot = tr + va + te
        print(f"{c:<18} | {tr:<8} | {va:<8} | {te:<8} | {tot:<8}")
    print("-" * 56)

if __name__ == "__main__":
    generar_dataset_base()
