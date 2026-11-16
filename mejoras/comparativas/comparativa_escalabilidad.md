# Comparativa de Escalabilidad, Seguridad, Memoria y Concurrencia (Fase 2 — Agente 4)

**Rama:** `swarm-scaler-d0ad609b`  
**Contrato base:** [`00_contrato_tesis.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/00_contrato_tesis.md)  
**Línea base de auditoría:** [`01_diagnostico.md`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/01_diagnostico.md)  
**Datos crudos JSON:** [`bench_fase2_escalabilidad.json`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/bench_fase2_escalabilidad.json)  
**Script reproducible:** [`run_scalability_bench.py`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/benchmarks/run_scalability_bench.py)  
**Figura resumen (300 DPI):** [`fig_bench_escalabilidad_carga.png`](file:///home/rodrigo/Desktop/IOTtesis/mejoras/comparativas/fig_bench_escalabilidad_carga.png)

---

## 1. Impacto en Memoria RSS y Latencia de Visión (Lazy Load + LRU + ONNX Runtime)

| Configuración Medida (Subproceso Aislado) | RSS (MB) | HWM (MB) | Reducción vs. Línea Base (`881.18 MB`) | Notas / Clases |
| :--- | :---: | :---: | :---: | :--- |
| **Línea base Auditoría (`01_diagnostico.md`)** | `881.18` | — | `0.0%` | Carga ansiosa PyTorch + Ultralytics + catálogo |
| **`VISION_LAZY_LOAD=false` (Startup FastAPI)** | `304.80` | `304.56` | `-65.4%` | Carga solo modelo por defecto al importar |
| **`VISION_LAZY_LOAD=true` (Startup FastAPI)** | **`95.12`** | `94.87` | **`-89.2%`** | Cero importación PyTorch/YOLO hasta 1ª inferencia |
| **`VISION_MAX_CACHED_MODELS=2` (3 modelos secuenciales)** | `467.30` | `467.05` | `-47.0%` | Evicción LRU activa (`yolo26n_plantvillage_classify`, `yolo11n_plantdoc_detect`) |
| **Sin límite LRU (`MAX=10`, 3 modelos)** | `480.29` | `480.47` | `-45.5%` | Mantiene los 3 modelos residentes |
| **`VISION_BACKEND=onnx` (`onnxruntime` CPU puro)** | **`178.00`** | `177.05` | **`-79.8%`** | Sin cargar PyTorch; predicción `tizon_tardio` idéntica |

### Comparativa de Latencia CPU (`yolo26n_plantdoc_detect`, 10 iteraciones tras warmup)
- **PyTorch CPU (`.pt` por defecto, Modo Tesis):** promedio **`648.27 ms`**, `p95 = 865.66 ms` (`clase = tizon_tardio`).
- **ONNX Runtime CPU (`VISION_BACKEND=onnx`, opt-in):** promedio **`60.24 ms`**, `p95 = 93.55 ms` (**`10.76×` más rápido**, `-90.7%` de latencia; `clase = tizon_tardio`).

---

## 2. Throughput y Latencia Concurrente FastAPI (`1, 5, 10, 20` clientes)

Medido con `TestClient` + `ThreadPoolExecutor` contra BD SQLite temporal WAL (0 errores en las 11 corridas):

| Endpoint | Concurrencia | Requests | Errores | Throughput (`req/s`) | Latencia Prom. (`ms`) | `p95` (`ms`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `GET /api/v1/health` | `1` | 20 | 0 | `776.14` | `1.27` | `1.49` |
| `GET /api/v1/health` | `5` | 50 | 0 | `312.79` | `15.55` | `22.47` |
| `GET /api/v1/health` | `10` | 100 | 0 | `298.53` | `32.09` | `49.52` |
| `GET /api/v1/health` | `20` | 200 | 0 | `314.24` | `60.31` | `86.62` |
| `POST /api/v1/control/setpoints` | `1` | 20 | 0 | `164.75` | `6.04` | `8.33` |
| `POST /api/v1/control/setpoints` | `5` | 50 | 0 | `278.15` | `17.51` | `23.22` |
| `POST /api/v1/control/setpoints` | `10` | 100 | 0 | `271.63` | `35.76` | `53.84` |
| `POST /api/v1/control/setpoints` | `20` | 100 | 0 | `168.53` | `96.27` | `252.43` |
| `POST /api/v1/vision/inferir` (`asyncio.to_thread`) | `1` | 8 | 0 | `5.43` | `184.00` | `610.13` |
| `POST /api/v1/vision/inferir` (`asyncio.to_thread`) | `5` | 15 | 0 | `11.49` | `363.88` | `520.44` |
| `POST /api/v1/vision/inferir` (`asyncio.to_thread`) | `10` | 20 | 0 | **`12.97`** | `604.75` | `774.82` |

> **Observación:** Al sacar tanto el guardado de archivo en disco como `obtener_servicio_modelo` y `procesar_imagen` del event loop mediante `asyncio.to_thread`, el throughput concurrente de visión escala de `5.43 req/s` (1 cliente) a `12.97 req/s` (10 clientes, **`2.39×`**) sin bloquear `/health` ni el event loop ASGI.

---

## 3. Escalabilidad de `SupervisorWorker` (`1x` vs `10x` Nodos)

Prueba de estrés con productores concurrentes `_on_message` (`500` mensajes por nodo) ejecutándose en paralelo con `500` evaluaciones de `calcular_fusion_multimodal()` protegidas por `threading.Lock`:

| Escenario | Nodos | Mensajes Totales | Evaluaciones Fusión | Errores Concurrencia | Throughput Fusión (`eval/s`) | Prom. (`ms`) | `p95` (`ms`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Carga `1x`** | `1` | `500` | `500` | **`0`** | `36,312.5` | `0.0275` | `0.0510` |
| **Carga `10x`** | `10` | `5,000` | `500` | **`0`** | `49,274.4` | `0.0203` | `0.0427` |

---

## 4. Verificación Empírica de Seguridad, Contenedores e Integridad

| Control Verificado | Resultado Esperado | Resultado Medido |
| :--- | :---: | :---: |
| LFI en `POST /api/v1/telegram/notificar` (`ruta_foto="/etc/passwd"`) | Bloqueo `403` | **`403 Forbidden`** |
| Upload con magic bytes inválidos (`NOT_AN_IMAGE_DATA`) | Rechazo `400` | **`400 Bad Request`** |
| Upload superior a `MAX_UPLOAD_MB` | Rechazo `413` | **`413 Content Too Large`** |
| `API_AUTH_TOKEN` opt-in sin credencial / con Bearer válido / `/health` abierto | `401` / `200` / `200` | **`401` / `200` / `200`** |
| Django `POST /api/pid/` con `kp=-1.0` o `kp=NaN` | Rechazo `400` | **`400 Bad Request`** |
| `TelegramService.esta_configurado` (`"123456:AAH_real_token_ok"` vs `"tu_token_..."`) | `True` / `False` | **`True` / `False`** |
| `docker compose config --quiet` (resource limits, healthchecks, sin `.db` en Dockerfile) | Código `0` | **`0` (Válido)** |
| `simulador_esp32_mqtt.py --scale-nodos 10 --compat-esp32` (`paho-mqtt 2.1.0`) | Sin `TypeError` `on_connect` | **OK (`10` nodos simulados)** |
| Suite Pytest completa (`BASE_DIR_DATA=...`) | `>= 117 passed` | **`117 passed, 1 warning`** |
| Integridad de tesis (`verificar_integridad.py`) | `77/77` SHA-256 intactos | **`77/77` intactos** |
