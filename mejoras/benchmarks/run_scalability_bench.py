#!/usr/bin/env python3
"""
Benchmark Real de Escalabilidad, Concurrencia, RAM y Seguridad (Fase 2 - Agente 4)
Mide sobre el código real del worktree (en BD/archivos temporales, sin tocar data/ congelada):
1. Concurrencia FastAPI (1, 5, 10, 20 clientes simultáneos, carga 1x vs 10x).
2. RSS RAM real en subprocesos aislados: VISION_LAZY_LOAD=true vs false, LRU=2 vs sin límite, y ONNX vs PyTorch.
3. Throughput y thread-safety de SupervisorWorker (1 nodo vs 10x nodos bajo mutación concurrente).
4. Verificación empírica de controles de seguridad (LFI 403, Auth 401, Upload 413/400, PID >=0 finito, CORS).
"""

import concurrent.futures
import json
import os
import resource
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any, Dict, List

import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

WORKTREE_ROOT = Path(os.getenv("WORKTREE_ROOT", str(Path.cwd())))
THESIS_DATA_DIR = Path("/home/rodrigo/Desktop/IOTtesis/data")
OUT_JSON = Path("/home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/bench_fase2_escalabilidad.json")
OUT_MD = Path("/home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/comparativa_escalabilidad.md")
OUT_FIG = Path("/home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/fig_bench_escalabilidad_carga.png")
PYTHON_BIN = "/home/rodrigo/Desktop/IOTtesis/.venv/bin/python"


def _rss_mb_actual() -> float:
    with open("/proc/self/status", "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("VmRSS:"):
                return round(int(line.split()[1]) / 1024.0, 2)
    return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0, 2)


def _medir_subproceso_rss(env_extra: Dict[str, str], codigo: str) -> Dict[str, Any]:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(WORKTREE_ROOT)
    env["BASE_DIR_DATA"] = str(THESIS_DATA_DIR)
    env.update(env_extra)
    out = subprocess.check_output([PYTHON_BIN, "-c", codigo], env=env, text=True, cwd=str(WORKTREE_ROOT))
    return json.loads(out.strip().splitlines()[-1])


def medir_memoria_vision() -> Dict[str, Any]:
    """Mide RSS real en subprocesos limpios para evitar contaminación entre pruebas."""
    with tempfile.TemporaryDirectory(prefix="bench-vision-") as tmpdir:
        tmp = Path(tmpdir)
        db_path = tmp / "bench.db"
        with sqlite3.connect(db_path) as conn:
            conn.executescript((WORKTREE_ROOT / "server/app/models/schemas.sql").read_text())

        sample_img = THESIS_DATA_DIR / "processed/papa_plantdoc_yolo/images/test/11c98ab2be295c0cfebf03fc.jpg"

        # 1. Lazy Load = True (solo arranque FastAPI sin inferir)
        lazy_startup = _medir_subproceso_rss(
            {
                "SQLITE_DB_PATH": str(db_path),
                "UPLOAD_DIR": str(tmp / "up1"),
                "VISION_LAZY_LOAD": "true",
                "VISION_BACKEND": "pytorch",
            },
            """
import json, resource
def rss():
    for l in open('/proc/self/status'):
        if l.startswith('VmRSS:'): return round(int(l.split()[1])/1024.0, 2)
from server.app.main import app
print(json.dumps({'rss_mb': rss(), 'hwm_mb': round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024.0, 2)}))
""",
        )

        # 2. Lazy Load = False (arranque estándar / línea base carga ansiosa)
        eager_startup = _medir_subproceso_rss(
            {
                "SQLITE_DB_PATH": str(db_path),
                "UPLOAD_DIR": str(tmp / "up2"),
                "VISION_LAZY_LOAD": "false",
                "VISION_BACKEND": "pytorch",
            },
            """
import json, resource
def rss():
    for l in open('/proc/self/status'):
        if l.startswith('VmRSS:'): return round(int(l.split()[1])/1024.0, 2)
from server.app.main import app
print(json.dumps({'rss_mb': rss(), 'hwm_mb': round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024.0, 2)}))
""",
        )

        # 3. Cargar los 3 modelos secuencialmente con LRU=2 vs LRU=10 (sin desalojo)
        lru_2 = _medir_subproceso_rss(
            {
                "SQLITE_DB_PATH": str(db_path),
                "UPLOAD_DIR": str(tmp / "up3"),
                "VISION_LAZY_LOAD": "true",
                "VISION_MAX_CACHED_MODELS": "2",
                "VISION_BACKEND": "pytorch",
            },
            f"""
import gc, json, resource
def rss():
    for l in open('/proc/self/status'):
        if l.startswith('VmRSS:'): return round(int(l.split()[1])/1024.0, 2)
from server.app.services.vision_service import obtener_servicio_modelo, _SERVICIOS_CACHE
for m in ['yolo26n_plantdoc_detect', 'yolo26n_plantvillage_classify', 'yolo11n_plantdoc_detect']:
    s = obtener_servicio_modelo(m)
    s.procesar_imagen({json.dumps(str(sample_img))})
    gc.collect()
print(json.dumps({{'rss_mb': rss(), 'hwm_mb': round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024.0, 2), 'cached_keys': list(_SERVICIOS_CACHE.keys())}}))
""",
        )

        lru_unbounded = _medir_subproceso_rss(
            {
                "SQLITE_DB_PATH": str(db_path),
                "UPLOAD_DIR": str(tmp / "up4"),
                "VISION_LAZY_LOAD": "true",
                "VISION_MAX_CACHED_MODELS": "10",
                "VISION_BACKEND": "pytorch",
            },
            f"""
import gc, json, resource
def rss():
    for l in open('/proc/self/status'):
        if l.startswith('VmRSS:'): return round(int(l.split()[1])/1024.0, 2)
from server.app.services.vision_service import obtener_servicio_modelo, _SERVICIOS_CACHE
for m in ['yolo26n_plantdoc_detect', 'yolo26n_plantvillage_classify', 'yolo11n_plantdoc_detect']:
    s = obtener_servicio_modelo(m)
    s.procesar_imagen({json.dumps(str(sample_img))})
    gc.collect()
print(json.dumps({{'rss_mb': rss(), 'hwm_mb': round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024.0, 2), 'cached_keys': list(_SERVICIOS_CACHE.keys())}}))
""",
        )

        # 4. Comparativa ONNX Runtime vs PyTorch (en directorio temporal sin tocar data/)
        onnx_dir = tmp / "onnx_test"
        onnx_dir.mkdir(parents=True, exist_ok=True)
        pt_src = THESIS_DATA_DIR / "models/entrenados_colab/yolo26n_plantdoc_detect/weights/best.pt"
        meta_src = THESIS_DATA_DIR / "models/entrenados_colab/yolo26n_plantdoc_detect/weights/best.metadata.json"
        pt_tmp = onnx_dir / "best.pt"
        shutil.copy2(pt_src, pt_tmp)
        shutil.copy2(meta_src, onnx_dir / "best.metadata.json")

        onnx_bench = _medir_subproceso_rss(
            {
                "SQLITE_DB_PATH": str(db_path),
                "UPLOAD_DIR": str(tmp / "up5"),
                "VISION_LAZY_LOAD": "true",
            },
            f"""
import json, time, numpy as np
from pathlib import Path
from ultralytics import YOLO
m = YOLO({json.dumps(str(pt_tmp))})
exported = m.export(format='onnx', imgsz=640, simplify=False)
from server.app.services.vision_service import VisionInferenceService
srv_pt = VisionInferenceService(weights_path={json.dumps(str(pt_tmp))}, lazy_load=False, backend='pytorch')
srv_ox = VisionInferenceService(weights_path={json.dumps(str(pt_tmp))}, lazy_load=False, backend='onnx')
img = {json.dumps(str(sample_img))}
srv_pt.procesar_imagen(img)
srv_ox.procesar_imagen(img)
lat_pt, lat_ox = [], []
for _ in range(10):
    t0 = time.perf_counter()
    r1 = srv_pt.procesar_imagen(img)
    lat_pt.append((time.perf_counter() - t0) * 1000)
    t0 = time.perf_counter()
    r2 = srv_ox.procesar_imagen(img)
    lat_ox.append((time.perf_counter() - t0) * 1000)
print(json.dumps({{
    'pytorch_avg_ms': round(float(np.mean(lat_pt)), 2),
    'pytorch_p95_ms': round(float(np.percentile(lat_pt, 95)), 2),
    'onnx_avg_ms': round(float(np.mean(lat_ox)), 2),
    'onnx_p95_ms': round(float(np.percentile(lat_ox, 95)), 2),
    'pytorch_clase': r1['clase_detectada'],
    'onnx_clase': r2['clase_detectada'],
}}))
""",
        )

        # Medir RSS puro de carga ONNX sin PyTorch en el proceso
        onnx_only_rss = _medir_subproceso_rss(
            {
                "SQLITE_DB_PATH": str(db_path),
                "UPLOAD_DIR": str(tmp / "up6"),
                "VISION_LAZY_LOAD": "false",
                "VISION_BACKEND": "onnx",
                "MODEL_WEIGHTS_PATH": str(pt_tmp),
            },
            f"""
import json, resource
def rss():
    for l in open('/proc/self/status'):
        if l.startswith('VmRSS:'): return round(int(l.split()[1])/1024.0, 2)
from server.app.services.vision_service import vision_service
r = vision_service.procesar_imagen({json.dumps(str(sample_img))})
print(json.dumps({{'rss_mb': rss(), 'hwm_mb': round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024.0, 2), 'clase': r['clase_detectada']}}))
""",
        )

        return {
            "baseline_auditor_rss_mb": 881.18,
            "lazy_load_startup": lazy_startup,
            "eager_load_startup": eager_startup,
            "lru_max2_3models": lru_2,
            "unbounded_3models": lru_unbounded,
            "onnx_vs_pytorch_latency": onnx_bench,
            "onnx_only_process_rss": onnx_only_rss,
        }


def medir_concurrencia_fastapi() -> Dict[str, Any]:
    """Mide latencia/throughput concurrente de FastAPI con 1, 5, 10 y 20 clientes (1x vs 10x)."""
    with tempfile.TemporaryDirectory(prefix="bench-api-") as tmpdir:
        tmp = Path(tmpdir)
        db_path = tmp / "api_bench.db"
        with sqlite3.connect(db_path) as conn:
            conn.executescript((WORKTREE_ROOT / "server/app/models/schemas.sql").read_text())

        sample_img = THESIS_DATA_DIR / "processed/papa_plantdoc_yolo/images/test/11c98ab2be295c0cfebf03fc.jpg"
        img_bytes = sample_img.read_bytes()

        script = f"""
import concurrent.futures, json, os, time
from fastapi.testclient import TestClient
from server.app.main import app
from server.app.services.mqtt_client import mqtt_service

mqtt_service.iniciar = lambda: None
mqtt_service.publicar = lambda *a, **kw: True

img_bytes = open({json.dumps(str(sample_img))}, 'rb').read()
client = TestClient(app)
# Warmup
client.get('/api/v1/health')

def bench_endpoint(concurrency, n_requests, mode):
    latencies = []
    errors = 0
    def one_req(i):
        t0 = time.perf_counter()
        if mode == 'health':
            r = client.get('/api/v1/health')
        elif mode == 'setpoints':
            r = client.post('/api/v1/control/setpoints', json={{
                'sp_temperatura': 18.0 + (i % 5) * 0.5,
                'sp_humedad': 70.0 + (i % 5),
                'usuario_origen': f'BENCH_NODO_{{i % 10}}'
            }})
        elif mode == 'vision':
            r = client.post('/api/v1/vision/inferir',
                            files={{'imagen': ('leaf.jpg', img_bytes, 'image/jpeg')}},
                            data={{'nodo_camara': f'cam_{{i % 10}}', 'tipo_origen': 'HOJA_FOLLAJE', 'usar_sahi': 'false'}})
        ms = (time.perf_counter() - t0) * 1000.0
        return r.status_code, ms

    t_start = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as ex:
        for code, ms in ex.map(one_req, range(n_requests)):
            latencies.append(ms)
            if code != 200:
                errors += 1
    total_s = time.perf_counter() - t_start
    import numpy as np
    return {{
        'concurrency': concurrency,
        'requests': n_requests,
        'errors': errors,
        'total_s': round(total_s, 3),
        'rps': round(n_requests / max(1e-6, total_s), 2),
        'avg_ms': round(float(np.mean(latencies)), 2),
        'p95_ms': round(float(np.percentile(latencies, 95)), 2),
        'max_ms': round(float(np.max(latencies)), 2),
    }}

out = {{
    'health_concurrency': [
        bench_endpoint(1, 20, 'health'),
        bench_endpoint(5, 50, 'health'),
        bench_endpoint(10, 100, 'health'),
        bench_endpoint(20, 200, 'health'),
    ],
    'setpoints_1x_vs_10x': [
        bench_endpoint(1, 20, 'setpoints'),
        bench_endpoint(5, 50, 'setpoints'),
        bench_endpoint(10, 100, 'setpoints'),
        bench_endpoint(20, 100, 'setpoints'),
    ],
    'vision_concurrency': [
        bench_endpoint(1, 8, 'vision'),
        bench_endpoint(5, 15, 'vision'),
        bench_endpoint(10, 20, 'vision'),
    ],
}}
print(json.dumps(out))
"""
        return _medir_subproceso_rss(
            {
                "SQLITE_DB_PATH": str(db_path),
                "UPLOAD_DIR": str(tmp / "uploads"),
                "VISION_LAZY_LOAD": "false",
                "VISION_BACKEND": "pytorch",
            },
            script,
        )


def medir_worker_escalabilidad() -> Dict[str, Any]:
    """Mide throughput y ausencia de race conditions en SupervisorWorker (1 nodo vs 10x nodos)."""
    with tempfile.TemporaryDirectory(prefix="bench-worker-") as tmpdir:
        tmp = Path(tmpdir)
        db_path = tmp / "worker_bench.db"
        with sqlite3.connect(db_path) as conn:
            conn.executescript((WORKTREE_ROOT / "server/app/models/schemas.sql").read_text())

        script = """
import json, threading, time
from types import SimpleNamespace
import numpy as np
from server.app.core.config import settings
from server.app.worker import SupervisorWorker

def run_worker_bench(n_nodos, n_msgs_per_nodo, n_fusion_evals):
    w = SupervisorWorker(interval_s=1.0, use_xgboost=False)
    errors = []
    stop_flag = threading.Event()

    def producer(nodo_idx):
        for k in range(n_msgs_per_nodo):
            payload = json.dumps({
                'nodo_id': f'esp32_invernadero_{nodo_idx:02d}',
                'temp_aire': 16.0 + (k % 5) * 0.4,
                'hum_aire': 78.0 + (k % 15),
                'vpd_kpa': 0.35,
                'lwh_continuo_horas': float(k % 12),
            }).encode('utf-8')
            msg = SimpleNamespace(topic=settings.TOPIC_TELEMETRIA_CLIMA, payload=payload)
            try:
                w._on_message(None, None, msg)
            except Exception as exc:
                errors.append(str(exc))

    t0 = time.perf_counter()
    threads = [threading.Thread(target=producer, args=(i,)) for i in range(1, n_nodos + 1)]
    for t in threads:
        t.start()

    lats = []
    for _ in range(n_fusion_evals):
        tf = time.perf_counter()
        try:
            w.calcular_fusion_multimodal()
        except Exception as exc:
            errors.append(str(exc))
        lats.append((time.perf_counter() - tf) * 1000.0)

    for t in threads:
        t.join()
    elapsed = time.perf_counter() - t0
    return {
        'nodos': n_nodos,
        'mensajes_totales': n_nodos * n_msgs_per_nodo,
        'evaluaciones_fusion': n_fusion_evals,
        'errores_concurrencia': len(errors),
        'tiempo_total_s': round(elapsed, 4),
        'fusion_throughput_eval_s': round(n_fusion_evals / max(1e-6, sum(lats) / 1000.0), 1),
        'fusion_avg_ms': round(float(np.mean(lats)), 4),
        'fusion_p95_ms': round(float(np.percentile(lats, 95)), 4),
        'nodos_registrados': len(w._buffers_por_nodo),
    }

print(json.dumps({
    'carga_1x_1_nodo': run_worker_bench(1, 500, 500),
    'carga_10x_10_nodos': run_worker_bench(10, 500, 500),
}))
"""
        return _medir_subproceso_rss({"SQLITE_DB_PATH": str(db_path)}, script)


def verificar_controles_seguridad() -> Dict[str, Any]:
    """Verifica empíricamente todos los controles de seguridad implementados."""
    with tempfile.TemporaryDirectory(prefix="bench-sec-") as tmpdir:
        tmp = Path(tmpdir)
        db_path = tmp / "sec_bench.db"
        with sqlite3.connect(db_path) as conn:
            conn.executescript((WORKTREE_ROOT / "server/app/models/schemas.sql").read_text())

        script = """
import io, json, sys
from pathlib import Path
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path.cwd() / 'web'))
import os
os.environ['DJANGO_SETTINGS_MODULE'] = 'invernadero_web.settings'
import django
django.setup()
from django.test import Client as DjangoClient
from server.app.main import app
from server.app.core.config import settings
from server.app.services.telegram_bot import TelegramService

client = TestClient(app)
dj = DjangoClient()

# 1. LFI bloqueado en /telegram/notificar
r_lfi = client.post('/api/v1/telegram/notificar', json={
    'titulo': 'Test', 'mensaje': 'LFI', 'nivel': 'ALTO', 'ruta_foto': '/etc/passwd'
})

# 2. Upload invalido (magic bytes falsos) -> 400
r_bad_img = client.post('/api/v1/vision/inferir', files={'imagen': ('fake.jpg', b'NOT_AN_IMAGE_DATA', 'image/jpeg')})

# 3. Upload excede MAX_UPLOAD_MB -> 413
old_max = settings.MAX_UPLOAD_MB
settings.MAX_UPLOAD_MB = 0.001
r_big_img = client.post('/api/v1/vision/inferir', files={'imagen': ('big.jpg', b'\\xff\\xd8\\xff' + b'0' * 4096, 'image/jpeg')})
settings.MAX_UPLOAD_MB = old_max

# 4. Auth opt-in con API_AUTH_TOKEN
settings.API_AUTH_TOKEN = 'secret-bench-token'
r_unauth = client.post('/api/v1/control/setpoints', json={'sp_temperatura': 19.0, 'sp_humedad': 70.0})
r_auth = client.post('/api/v1/control/setpoints',
                     json={'sp_temperatura': 19.0, 'sp_humedad': 70.0},
                     headers={'Authorization': 'Bearer secret-bench-token'})
r_health_open = client.get('/api/v1/health')
settings.API_AUTH_TOKEN = ''

# 5. Django PID validation (<0 o NaN -> 400)
r_pid_neg = dj.post('/api/pid/', data=json.dumps({'kp': -1.0, 'ki': 0.1, 'kd': 1.0}), content_type='application/json')
r_pid_nan = dj.post('/api/pid/', data=json.dumps({'kp': float('nan'), 'ki': 0.1, 'kd': 1.0}), content_type='application/json')

# 6. Telegram token real con subcadena 'token'
tg_real = TelegramService(token='123456:AAH_real_token_ok', chat_id='987654321')
tg_placeholder = TelegramService(token='tu_token_de_bot_aqui', chat_id='123456')

print(json.dumps({
    'lfi_etc_passwd_status': r_lfi.status_code,
    'bad_image_magic_status': r_bad_img.status_code,
    'oversize_upload_status': r_big_img.status_code,
    'auth_optin_unauth_status': r_unauth.status_code,
    'auth_optin_valid_status': r_auth.status_code,
    'health_open_with_auth_status': r_health_open.status_code,
    'django_pid_negative_status': r_pid_neg.status_code,
    'django_pid_nan_status': r_pid_nan.status_code,
    'telegram_real_with_substr_token': tg_real.esta_configurado,
    'telegram_placeholder_rejected': not tg_placeholder.esta_configurado,
}))
"""
        return _medir_subproceso_rss(
            {
                "SQLITE_DB_PATH": str(db_path),
                "UPLOAD_DIR": str(tmp / "uploads"),
                "VISION_LAZY_LOAD": "true",
            },
            script,
        )


def generar_figura(data: Dict[str, Any]) -> None:
    OUT_FIG.parent.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 3, figsize=(16.5, 5.2), dpi=300)

    # Panel A: Concurrencia FastAPI (RPS vs Clientes concurrentes)
    ax = axes[0]
    h_conc = data["fastapi_concurrencia"]["health_concurrency"]
    s_conc = data["fastapi_concurrencia"]["setpoints_1x_vs_10x"]
    v_conc = data["fastapi_concurrencia"]["vision_concurrency"]
    ax.plot([x["concurrency"] for x in h_conc], [x["rps"] for x in h_conc], "o-", linewidth=2, label="GET /health", color="#0284c7")
    ax.plot([x["concurrency"] for x in s_conc], [x["rps"] for x in s_conc], "s-", linewidth=2, label="POST /control/setpoints", color="#16a34a")
    ax.plot([x["concurrency"] for x in v_conc], [x["rps"] for x in v_conc], "^-", linewidth=2, label="POST /vision/inferir (YOLO26n)", color="#ea580c")
    ax.set_title("A. Throughput FastAPI vs. Concurrencia", fontsize=11, fontweight="bold")
    ax.set_xlabel("Clientes concurrentes")
    ax.set_ylabel("Throughput (req/s)")
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(fontsize=8.5)

    # Panel B: Huella RSS RAM (MB)
    ax = axes[1]
    mem = data["memoria_vision"]
    labels = [
        "Baseline\n(Auditor)",
        "Eager\n(Lazy=False)",
        "Lazy Startup\n(Lazy=True)",
        "3 Modelos\nLRU=2",
        "3 Modelos\nSin Límite",
        "ONNX Only\n(Lazy=False)",
    ]
    vals = [
        mem["baseline_auditor_rss_mb"],
        mem["eager_load_startup"]["rss_mb"],
        mem["lazy_load_startup"]["rss_mb"],
        mem["lru_max2_3models"]["rss_mb"],
        mem["unbounded_3models"]["rss_mb"],
        mem["onnx_only_process_rss"]["rss_mb"],
    ]
    colors = ["#64748b", "#94a3b8", "#16a34a", "#0284c7", "#dc2626", "#7c3aed"]
    bars = ax.bar(range(len(labels)), vals, color=colors, width=0.62)
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylabel("Memoria RSS (MB)")
    ax.set_title("B. Impacto en Memoria RSS (MB)", fontsize=11, fontweight="bold")
    ax.grid(True, axis="y", linestyle="--", alpha=0.4)
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 12, f"{v:.0f}", ha="center", va="bottom", fontsize=8, fontweight="bold")
    ax.set_ylim(0, max(vals) * 1.15)

    # Panel C: Worker 1x vs 10x nodos & Latencia ONNX vs PyTorch
    ax = axes[2]
    w1 = data["worker_escalabilidad"]["carga_1x_1_nodo"]
    w10 = data["worker_escalabilidad"]["carga_10x_10_nodos"]
    ox = mem["onnx_vs_pytorch_latency"]
    cat_labels = ["Worker 1x\n(1 nodo)", "Worker 10x\n(10 nodos)", "YOLO26n\nPyTorch CPU", "YOLO26n\nONNX CPU"]
    lat_vals = [w1["fusion_avg_ms"], w10["fusion_avg_ms"], ox["pytorch_avg_ms"], ox["onnx_avg_ms"]]
    c_bars = ax.bar(range(len(cat_labels)), lat_vals, color=["#0ea5e9", "#0369a1", "#f97316", "#10b981"], width=0.58)
    ax.set_xticks(range(len(cat_labels)))
    ax.set_xticklabels(cat_labels, fontsize=8.5)
    ax.set_ylabel("Latencia promedio (ms)")
    ax.set_title("C. Fusión Worker (1x/10x) & Inferencia CPU", fontsize=11, fontweight="bold")
    ax.grid(True, axis="y", linestyle="--", alpha=0.4)
    for bar, v in zip(c_bars, lat_vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v + max(lat_vals) * 0.02, f"{v:.2f} ms", ha="center", va="bottom", fontsize=8, fontweight="bold")
    ax.set_ylim(0, max(lat_vals) * 1.18)

    fig.suptitle("Benchmarks de Escalabilidad, Memoria y Rendimiento — Fase 2 (Agente 4)", fontsize=13, fontweight="bold", y=1.02)
    plt.tight_layout()
    fig.savefig(OUT_FIG, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    print("[1/4] Midiendo memoria RSS (Lazy Load, LRU, ONNX vs PyTorch)...")
    mem = medir_memoria_vision()
    print("[2/4] Midiendo concurrencia FastAPI (1, 5, 10, 20 clientes)...")
    api = medir_concurrencia_fastapi()
    print("[3/4] Midiendo escalabilidad SupervisorWorker (1x vs 10x nodos)...")
    worker = medir_worker_escalabilidad()
    print("[4/4] Verificando controles de seguridad...")
    sec = verificar_controles_seguridad()

    result = {
        "fecha_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "worktree": str(WORKTREE_ROOT),
        "memoria_vision": mem,
        "fastapi_concurrencia": api,
        "worker_escalabilidad": worker,
        "verificacion_seguridad": sec,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    generar_figura(result)
    print(f"[OK] JSON guardado en {OUT_JSON}")
    print(f"[OK] Figura guardada en {OUT_FIG}")


if __name__ == "__main__":
    main()
