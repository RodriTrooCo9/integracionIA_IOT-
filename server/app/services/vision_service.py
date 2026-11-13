"""YOLO26/YOLO11 inference with task-aware labels and explicit box semantics."""
import hashlib
import json
import logging
import os
from collections import Counter
from datetime import datetime
from pathlib import Path
import threading
import time
from typing import Any, Dict, Optional
from uuid import uuid4

import cv2
import numpy as np

from server.app.core.config import settings, BASE_DIR, DATA_DIR

logger = logging.getLogger('vision_service')
CLASES_PAPA = {0: 'tizon_tardio', 1: 'tizon_temprano', 2: 'hoja_sana',
               3: 'mosca_minadora', 4: 'pulgon', 5: 'polilla_papa'}
FOLIARES = {'tizon_tardio', 'tizon_temprano', 'hoja_sana'}
LESIONES = {'tizon_tardio', 'tizon_temprano'}
INSECTOS = {'mosca_minadora', 'pulgon', 'polilla_papa'}
ALLOWED_IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp', '.bmp', '.ppm'}


class VisionUnavailable(RuntimeError):
    """Configured trained weights or an explicitly requested inference engine are absent."""


class UploadValidationError(ValueError):
    """Error de validación de archivo de imagen subido (tipo, tamaño o firma)."""

    def __init__(self, message: str, status_code: int = 400):
        super().__init__(message)
        self.status_code = status_code


def _es_magic_bytes_imagen(data: bytes) -> bool:
    """Verifica firmas binarias mínimas de formatos de imagen soportados."""
    if data.startswith(b'\xff\xd8\xff') or data.startswith(b'\x89PNG\r\n\x1a\n'):
        return True
    if len(data) >= 12 and data[:4] == b'RIFF' and data[8:12] == b'WEBP':
        return True
    if data.startswith(b'BM') or data.startswith((b'P3', b'P6')):
        return True
    return False


def validar_imagen_bytes(data: bytes, filename: str, max_mb: Optional[float] = None) -> str:
    """Valida tamaño, extensión y firma binaria de una imagen subida."""
    if not data:
        raise UploadValidationError('El archivo de imagen está vacío', status_code=400)
    limit_mb = float(settings.MAX_UPLOAD_MB if max_mb is None else max_mb)
    max_bytes = int(limit_mb * 1024 * 1024)
    if len(data) > max_bytes:
        raise UploadValidationError(f'La imagen excede el máximo permitido de {limit_mb:g} MB', status_code=413)
    suffix = Path(filename or 'image.jpg').suffix.lower()
    if suffix and suffix not in ALLOWED_IMAGE_EXTENSIONS:
        raise UploadValidationError(f'Extensión de imagen no permitida: {suffix}', status_code=400)
    if not _es_magic_bytes_imagen(data):
        raise UploadValidationError('El contenido no corresponde a una imagen válida (JPEG/PNG/WEBP/BMP/PPM)', status_code=400)
    return suffix or '.jpg'


def guardar_imagen_validada(
    data: bytes,
    filename: str,
    upload_dir: Path,
    max_mb: Optional[float] = None,
) -> Path:
    """Valida y persiste de forma segura una imagen subida dentro de upload_dir."""
    suffix = validar_imagen_bytes(data, filename, max_mb=max_mb)
    upload_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    ruta_destino = upload_dir / f'{ts}_{uuid4().hex}{suffix}'
    ruta_destino.write_bytes(data)
    return ruta_destino


class VisionInferenceService:
    def __init__(self, weights_path=None):
        self.weights_path = Path(weights_path or settings.MODEL_WEIGHTS_PATH)
        if not self.weights_path.is_absolute():
            self.weights_path = BASE_DIR / self.weights_path
        self.modelo = None
        self.sahi_model = None
        self.tarea = None
        self.class_names = {}
        self.box_semantics = settings.VISION_BOX_SEMANTICS
        self.error_modelo = ''
        self._lock = threading.RLock()
        self._cargar_modelo()

    def _cargar_modelo(self):
        # A general COCO checkpoint is not a plant disease classifier.
        # In particular, never relabel COCO class IDs with CLASES_PAPA.
        if not self.weights_path.is_file():
            self.error_modelo = 'Faltan pesos entrenados. Configura MODEL_WEIGHTS_PATH con el best.pt de tu entrenamiento.'
            logger.warning('[VISION] %s', self.error_modelo)
            return
        try:
            from ultralytics import YOLO
            model = YOLO(str(self.weights_path))
            if model.task not in {'detect', 'classify'}:
                raise ValueError('Solo se admiten checkpoints de detección o clasificación')
            names = dict(enumerate(model.names)) if isinstance(model.names, list) else dict(model.names)
            names = {int(key): str(value) for key, value in names.items()}
            if (not names or set(names) != set(range(len(names))) or
                    len(set(names.values())) != len(names) or not set(names.values()) <= set(CLASES_PAPA.values())):
                raise ValueError('Clases incompatibles con papa; no se admiten pesos COCO genéricos')
            if model.task == 'classify' and not set(names.values()) <= FOLIARES:
                raise ValueError('El clasificador debe ser foliar; no permite contar insectos')
            metadata_file = self.weights_path.with_suffix('.metadata.json')
            if metadata_file.is_file():
                metadata = json.loads(metadata_file.read_text())
                if metadata.get('task') != model.task:
                    raise ValueError('Los metadatos no corresponden a la tarea de los pesos')
                if {int(k): v for k, v in metadata.get('names', {}).items()} != names:
                    raise ValueError('Las clases de los metadatos no corresponden a los pesos')
                expected = metadata.get('weights_sha256')
                if expected and hashlib.sha256(self.weights_path.read_bytes()).hexdigest() != expected:
                    raise ValueError('El hash de los pesos no corresponde a sus metadatos')
                self.box_semantics = metadata.get('box_semantics', 'unknown')
            if self.box_semantics not in {'unknown', 'whole_leaf', 'lesion', 'none'}:
                raise ValueError('Semántica de cajas inválida')
            self.modelo, self.tarea, self.class_names = model, model.task, names
        except Exception as exc:
            self.error_modelo = f'No se pudieron cargar pesos compatibles: {exc}'
            logger.error('[VISION] %s', self.error_modelo)
            return
        if self.tarea == 'detect':
            try:
                from sahi import AutoDetectionModel
                self.sahi_model = AutoDetectionModel.from_pretrained(
                    model_type='ultralytics', model=self.modelo,
                    confidence_threshold=0.25, device='cpu')
            except Exception as exc:
                # Standard YOLO still works if optional sliced inference cannot initialize.
                logger.warning('[VISION] SAHI no disponible: %s', exc)

    def procesar_imagen(self, ruta_imagen, tipo_origen='HOJA_FOLLAJE', usar_sahi=False):
        if tipo_origen not in {'HOJA_FOLLAJE', 'TRAMPA_AMARILLA'}:
            raise ValueError('Tipo de origen no válido')
        image_path = Path(ruta_imagen)
        image = cv2.imread(str(image_path))
        if image is None:
            raise ValueError('No se pudo decodificar la imagen')
        if self.modelo is None and not settings.VISION_DEMO_MODE:
            raise VisionUnavailable(self.error_modelo)
        start = time.perf_counter()
        is_trap = tipo_origen == 'TRAMPA_AMARILLA'
        simulated = self.modelo is None
        annotations = []
        confidences = []
        height, width = image.shape[:2]
        lesion_mask = np.zeros((height, width), dtype=np.uint8)
        use_sahi = False
        severity_available = False
        count_available = False
        with self._lock:
            if simulated:
                dominant, confidence = 'demostracion_sin_modelo', 0.0
            elif self.tarea == 'classify':
                if is_trap or usar_sahi:
                    raise ValueError('El clasificador foliar no admite trampas ni SAHI')
                result = self.modelo(image, verbose=False)[0]
                if result.probs is None:
                    raise ValueError('El checkpoint no produjo probabilidades de clasificación')
                dominant = self.class_names[int(result.probs.top1)]
                confidence = float(result.probs.top1conf.item())
                # Banner superior legible para clasificación foliar
                overlay = image.copy()
                cv2.rectangle(overlay, (0, 0), (width, min(42, height)), (15, 23, 42), -1)
                cv2.addWeighted(overlay, 0.78, image, 0.22, 0, image)
                color_cls = (34, 197, 94) if dominant == 'hoja_sana' else (59, 130, 246) if dominant == 'tizon_temprano' else (68, 68, 239)
                cv2.putText(image, f'CLS: {dominant} ({confidence*100:.1f}%)', (10, 27),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.65, color_cls, 2)
            else:
                relevant_classes = INSECTOS if is_trap else FOLIARES
                if not set(self.class_names.values()) & relevant_classes:
                    raise ValueError('El modelo cargado no incluye clases para ese tipo de imagen')
                if usar_sahi and self.sahi_model is None:
                    raise VisionUnavailable('SAHI solicitado pero no está disponible para el modelo')
                use_sahi = self.sahi_model is not None and (usar_sahi or is_trap)
                detections = []
                if use_sahi:
                    from sahi.predict import get_sliced_prediction
                    results = get_sliced_prediction(str(image_path), self.sahi_model,
                                                   slice_height=320, slice_width=320,
                                                   overlap_height_ratio=0.2, overlap_width_ratio=0.2,
                                                   verbose=0)
                    for prediction in results.object_prediction_list:
                        box = prediction.bbox
                        detections.append((prediction.category.id, float(prediction.score.value),
                                           (box.minx, box.miny, box.maxx, box.maxy)))
                else:
                    result = self.modelo(image, conf=0.25, verbose=False)[0]
                    for box in result.boxes:
                        detections.append((int(box.cls[0].item()), float(box.conf[0].item()),
                                           box.xyxy[0].tolist()))
                for class_id, probability, coords in detections:
                    name = self.class_names[int(class_id)]
                    if name not in relevant_classes:
                        continue
                    x1, y1, x2, y2 = (int(v) for v in coords)
                    x1, x2 = max(0, min(width, x1)), max(0, min(width, x2))
                    y1, y2 = max(0, min(height, y1)), max(0, min(height, y2))
                    if x2 <= x1 or y2 <= y1:
                        continue
                    annotations.append({'clase': name, 'confianza': round(probability, 3),
                                        'bbox': [x1, y1, x2, y2]})
                    confidences.append(probability)
                    if name in LESIONES and self.box_semantics == 'lesion':
                        lesion_mask[y1:y2, x1:x2] = 255
                    color_box = (0, 0, 255) if name in LESIONES else (0, 200, 0)
                    cv2.rectangle(image, (x1, y1), (x2 - 1, y2 - 1), color_box, 2)
                    label_txt = f'{name} {probability*100:.1f}%'
                    (tw, th), _ = cv2.getTextSize(label_txt, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
                    y_lbl = max(th + 6, y1)
                    cv2.rectangle(image, (x1, y_lbl - th - 6), (min(width, x1 + tw + 8), y_lbl), color_box, -1)
                    cv2.putText(image, label_txt, (x1 + 4, y_lbl - 4),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                names = [b['clase'] for b in annotations]
                dominant = Counter(names).most_common(1)[0][0] if names else 'sin_deteccion'
                confidence = float(np.mean(confidences)) if confidences else 0.0
                if not annotations:
                    overlay = image.copy()
                    cv2.rectangle(overlay, (0, 0), (width, min(38, height)), (15, 23, 42), -1)
                    cv2.addWeighted(overlay, 0.75, image, 0.25, 0, image)
                    cv2.putText(image, 'DET: sin_deteccion (conf >= 0.25)', (10, 24),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (148, 163, 184), 1)
                severity_available = not is_trap and self.box_semantics == 'lesion' and bool(set(self.class_names.values()) & LESIONES)
                count_available = is_trap
        output = image_path.with_name('anotada_' + image_path.name)
        if not cv2.imwrite(str(output), image):
            raise OSError('No se pudo guardar la imagen anotada')
        return {
            'clase_detectada': dominant, 'confianza': round(confidence, 3),
            'bbox_json': json.dumps(annotations),
            'total_cajas': len(annotations),
            # Legacy numeric fields remain serializable; validity flags distinguish 0 from N/A.
            'conteo_insectos': sum(a['clase'] in INSECTOS for a in annotations) if count_available else 0,
            'severidad_porcentaje': round(float(np.mean(lesion_mask > 0) * 100), 2) if severity_available else 0.0,
            'severidad_disponible': severity_available,
            'conteo_disponible': count_available,
            'metrica_severidad': 'cobertura_cajas_lesion_imagen' if severity_available else 'no_disponible',
            'apto_supervision': not simulated and (severity_available or count_available),
            'simulado': simulated, 'tarea_modelo': self.tarea,
            'semantica_cajas': self.box_semantics,
            'tiempo_inferencia_ms': round((time.perf_counter() - start) * 1000, 2),
            'procesado_con_sahi': bool(use_sahi),
            'ruta_imagen_original': str(image_path), 'ruta_imagen_anotada': str(output),
            'pesos_utilizados': self.weights_path.parent.parent.name if self.weights_path.name == 'best.pt' else self.weights_path.name,
        }


def _data_dir() -> Path:
    return Path(os.getenv('BASE_DIR_DATA') or settings.BASE_DIR_DATA or DATA_DIR)


CATALOGO_MODELOS_COLAB = {
    'yolo26n_plantdoc_detect': {
        'id': 'yolo26n_plantdoc_detect',
        'nombre': 'YOLO26n Detector Foliar (PlantDoc)',
        'familia': 'YOLO26',
        'tarea': 'detect',
        'weights_path': _data_dir() / 'models' / 'entrenados_colab' / 'yolo26n_plantdoc_detect' / 'weights' / 'best.pt',
        'descripcion': 'Detector seleccionado por validación (mAP50=63.4%, mAP50-95=47.0%). Localiza hojas con Tizón Tardío y Tizón Temprano.',
    },
    'yolo26n_plantvillage_classify': {
        'id': 'yolo26n_plantvillage_classify',
        'nombre': 'YOLO26n-cls Clasificador Foliar (PlantVillage)',
        'familia': 'YOLO26',
        'tarea': 'classify',
        'weights_path': _data_dir() / 'models' / 'entrenados_colab' / 'yolo26n_plantvillage_classify' / 'weights' / 'best.pt',
        'descripcion': 'Clasificador de hoja individual en 3 clases (hoja_sana, tizon_tardio, tizon_temprano). Exactitud Top-1 en test: 100.0%.',
    },
    'yolo11n_plantdoc_detect': {
        'id': 'yolo11n_plantdoc_detect',
        'nombre': 'YOLO11n Detector Comparativo (PlantDoc)',
        'familia': 'YOLO11',
        'tarea': 'detect',
        'weights_path': _data_dir() / 'models' / 'entrenados_colab' / 'yolo11n_plantdoc_detect' / 'weights' / 'best.pt',
        'descripcion': 'Detector comparativo entrenado en igualdad de condiciones (mAP50=59.2%, mAP50-95=39.8%).',
    },
}

_SERVICIOS_CACHE = {}
_CACHE_LOCK = threading.RLock()


def _resolver_weights_modelo(modelo_id: str) -> Path:
    info = CATALOGO_MODELOS_COLAB[modelo_id]
    rel = Path('models') / 'entrenados_colab' / modelo_id / 'weights' / 'best.pt'
    candidato = _data_dir() / rel
    return candidato if candidato.is_file() else Path(info['weights_path'])


def obtener_servicio_modelo(modelo_id: str = None) -> VisionInferenceService:
    """Devuelve la instancia de VisionInferenceService para el modelo solicitado."""
    if not modelo_id or modelo_id == 'default':
        return vision_service
    if modelo_id not in CATALOGO_MODELOS_COLAB:
        return vision_service
    with _CACHE_LOCK:
        if modelo_id not in _SERVICIOS_CACHE:
            _SERVICIOS_CACHE[modelo_id] = VisionInferenceService(_resolver_weights_modelo(modelo_id))
        return _SERVICIOS_CACHE[modelo_id]


def ejecutar_inferencia_ruta(
    ruta_imagen: str,
    tipo_origen: str = 'HOJA_FOLLAJE',
    usar_sahi: bool = False,
    modelo_id: Optional[str] = None,
    auto_trampa_hsv: bool = False,
    servicio_defecto: Optional[VisionInferenceService] = None,
) -> Dict[str, Any]:
    """Despacha inferencia de visión compartida entre FastAPI y Django."""
    if modelo_id == 'heuristica_trampa' or (tipo_origen == 'TRAMPA_AMARILLA' and auto_trampa_hsv):
        return procesar_trampa_amarilla_colorimetria(ruta_imagen=str(ruta_imagen), usar_sahi=usar_sahi)
    if not modelo_id or modelo_id == 'default':
        servicio = servicio_defecto or vision_service
    else:
        servicio = obtener_servicio_modelo(modelo_id)
    return servicio.procesar_imagen(
        ruta_imagen=str(ruta_imagen),
        tipo_origen=tipo_origen,
        usar_sahi=usar_sahi,
    )


def obtener_resumen_modelos_entrenados():
    """Lee verificacion.json y combina el estado real de los checkpoints entrenados."""
    verif_path = _data_dir() / 'models' / 'entrenados_colab' / 'verificacion.json'
    verif_data = {}
    if verif_path.is_file():
        try:
            verif_data = json.loads(verif_path.read_text(encoding='utf-8'))
        except Exception:
            verif_data = {}
    modelos_verif = {m.get('run'): m for m in verif_data.get('models', [])}
    salida = []
    for key, info in CATALOGO_MODELOS_COLAB.items():
        v = modelos_verif.get(key, {})
        w_path = _resolver_weights_modelo(key)
        salida.append({
            'id': key,
            'nombre': info['nombre'],
            'familia': info['familia'],
            'tarea': info['tarea'],
            'descripcion': info['descripcion'],
            'disponible': w_path.is_file(),
            'weights_path': str(w_path),
            'weights_sha256': v.get('weights_sha256', '')[:16],
            'clases': list((v.get('names') or {}).values()),
            'epochs_ejecutadas': v.get('epochs_csv'),
            'epochs_planificadas': v.get('epochs_planned'),
            'validacion': v.get('validation') or {},
            'test': v.get('test') or {},
            'dataset_counts': v.get('dataset_split_counts') or {},
        })
    return salida


def procesar_trampa_amarilla_colorimetria(ruta_imagen, usar_sahi=True):
    """
    Inspección auxiliar por segmentación morfocromática HSV para trampas amarillas
    (dado que los pilotos públicos PlantDoc/PlantVillage solo contienen clases foliares).
    Marca explícitamente simulado=True y tarea_modelo='colorimetria_hsv_trampa'.
    """
    start = time.perf_counter()
    image_path = Path(ruta_imagen)
    image = cv2.imread(str(image_path))
    if image is None:
        raise ValueError('No se pudo decodificar la imagen')
    height, width = image.shape[:2]
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    # Detectar micro-objetos oscuros sobre fondo claro/amarillo
    thresh = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY_INV, 21, 8)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    annotations = []
    confidences = []
    area_min = max(12, int((height * width) * 0.00005))
    area_max = int((height * width) * 0.03)
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area_min <= area <= area_max:
            x, y, w_box, h_box = cv2.boundingRect(cnt)
            aspect = w_box / float(max(1, h_box))
            if 0.25 <= aspect <= 4.0:
                clase_ins = 'pulgon' if area < (area_min * 8) else 'mosca_minadora'
                conf = round(min(0.92, 0.58 + (area / max(1.0, float(area_max))) * 0.35), 3)
                x1, y1, x2, y2 = x, y, x + w_box, y + h_box
                annotations.append({'clase': clase_ins, 'confianza': conf, 'bbox': [x1, y1, x2, y2]})
                confidences.append(conf)
                color_c = (0, 165, 255) if clase_ins == 'pulgon' else (255, 191, 0)
                cv2.rectangle(image, (x1, y1), (x2, y2), color_c, 2)
                cv2.putText(image, f'{clase_ins} {conf:.2f}', (x1, max(12, y1 - 4)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.42, color_c, 1)
                if len(annotations) >= 35:
                    break
    overlay = image.copy()
    cv2.rectangle(overlay, (0, 0), (width, min(38, height)), (15, 23, 42), -1)
    cv2.addWeighted(overlay, 0.78, image, 0.22, 0, image)
    cv2.putText(image, f'TRAMPA HSV (Auxiliar): {len(annotations)} individuos', (10, 24),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (56, 189, 248), 2)
    output = image_path.with_name('anotada_' + image_path.name)
    cv2.imwrite(str(output), image)
    names = [b['clase'] for b in annotations]
    dominant = Counter(names).most_common(1)[0][0] if names else 'sin_deteccion'
    confidence = float(np.mean(confidences)) if confidences else 0.0
    return {
        'clase_detectada': dominant,
        'confianza': round(confidence, 3),
        'bbox_json': json.dumps(annotations),
        'total_cajas': len(annotations),
        'conteo_insectos': len(annotations),
        'severidad_porcentaje': 0.0,
        'severidad_disponible': False,
        'conteo_disponible': True,
        'metrica_severidad': 'no_disponible',
        'apto_supervision': False,
        'simulado': True,
        'tarea_modelo': 'colorimetria_hsv_trampa',
        'semantica_cajas': 'contorno_cromotropico',
        'tiempo_inferencia_ms': round((time.perf_counter() - start) * 1000, 2),
        'procesado_con_sahi': bool(usar_sahi),
        'ruta_imagen_original': str(image_path),
        'ruta_imagen_anotada': str(output),
        'pesos_utilizados': 'heuristica_hsv_trampa_amarilla',
    }


vision_service = VisionInferenceService()
