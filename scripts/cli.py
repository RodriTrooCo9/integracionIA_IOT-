#!/usr/bin/env python3
"""
CLI Operativa Unificada (rich + argparse)
Proyecto de Tesis: Sistema Integrado IoT-PID-IA para Invernadero de Papa (La Paz, Bolivia)

Un comando claro por tarea sin alterar el comportamiento por defecto de la tesis.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import secrets
import shutil
import subprocess
import sys
import tempfile
import webbrowser
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

BASE_DIR = Path(__file__).resolve().parent.parent
CANONICAL_ROOT = Path(os.getenv("IOT_PROJECT_ROOT", str(BASE_DIR)))
console = Console()


def _resolve_data_dir() -> Path:
    """Resuelve el directorio data/ respetando BASE_DIR_DATA y fallback canónico."""
    env_data = os.getenv("BASE_DIR_DATA")
    if env_data:
        return Path(env_data)
    local_data = BASE_DIR / "data"
    if (local_data / "models" / "entrenados_colab").is_dir():
        return local_data
    canonical_data = CANONICAL_ROOT / "data"
    if canonical_data.is_dir():
        return canonical_data
    return local_data


def _resolve_script(rel_path: str) -> Path:
    """Resuelve un script relativo al repo o al árbol canónico."""
    local = BASE_DIR / rel_path
    if local.is_file():
        return local
    canonical = CANONICAL_ROOT / rel_path
    if canonical.is_file():
        return canonical
    return local


def _read_meminfo_gb() -> Dict[str, Optional[float]]:
    """Lee RAM total y disponible desde /proc/meminfo sin dependencias externas."""
    meminfo = Path("/proc/meminfo")
    if not meminfo.is_file():
        return {"total_gb": None, "available_gb": None}
    values_kb: Dict[str, int] = {}
    for line in meminfo.read_text(encoding="utf-8").splitlines():
        if ":" not in line:
            continue
        key, rest = line.split(":", 1)
        parts = rest.strip().split()
        if parts and parts[0].isdigit():
            values_kb[key] = int(parts[0])
    total = values_kb.get("MemTotal")
    avail = values_kb.get("MemAvailable")
    return {
        "total_gb": round(total / (1024 * 1024), 2) if total else None,
        "available_gb": round(avail / (1024 * 1024), 2) if avail else None,
    }


def _git_info() -> Dict[str, str]:
    """Obtiene rama, commit y estado del tag tesis-v1."""
    def _run_git(args: List[str]) -> str:
        res = subprocess.run(
            ["git", *args],
            cwd=BASE_DIR,
            capture_output=True,
            text=True,
            check=False,
        )
        return res.stdout.strip() if res.returncode == 0 else "desconocido"

    return {
        "branch": _run_git(["rev-parse", "--abbrev-ref", "HEAD"]),
        "commit": _run_git(["rev-parse", "--short", "HEAD"]),
        "tesis_v1": _run_git(["rev-parse", "--short", "tesis-v1"]),
    }


def _parse_env_file(env_path: Path) -> Dict[str, str]:
    """Lee pares KEY=VALUE de un archivo .env sin exportar secretos al entorno."""
    parsed: Dict[str, str] = {}
    if not env_path.is_file():
        return parsed
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        parsed[key.strip()] = val.strip().strip('"').strip("'")
    return parsed


def _run_python_script(script_path: Path, args: List[str], extra_env: Optional[Dict[str, str]] = None) -> int:
    """Ejecuta un script Python usando sys.executable en subproceso."""
    if not script_path.is_file():
        console.print(f"[red]Error: no existe el script {script_path}[/red]")
        return 1
    env = os.environ.copy()
    if extra_env:
        env.update(extra_env)
    cmd = [sys.executable, str(script_path), *args]
    res = subprocess.run(cmd, cwd=BASE_DIR, env=env, check=False)
    return int(res.returncode)


def cmd_status(args: argparse.Namespace) -> int:
    """Muestra estado de entorno Python, RAM, Git, modelos y flags de modo."""
    data_dir = _resolve_data_dir()
    ram = _read_meminfo_gb()
    git = _git_info()

    model_targets = {
        "yolo26n_plantvillage_classify": (
            data_dir / "models" / "entrenados_colab" / "yolo26n_plantvillage_classify" / "weights" / "best.pt"
        ),
        "yolo26n_plantdoc_detect": (
            data_dir / "models" / "entrenados_colab" / "yolo26n_plantdoc_detect" / "weights" / "best.pt"
        ),
        "yolo11n_plantdoc_detect": (
            data_dir / "models" / "entrenados_colab" / "yolo11n_plantdoc_detect" / "weights" / "best.pt"
        ),
        "onnx_plantdoc": (
            CANONICAL_ROOT / "mejoras" / "benchmarks" / "modelos_onnx" / "yolo26n_plantdoc_detect.onnx"
        ),
        "onnx_plantvillage": (
            CANONICAL_ROOT / "mejoras" / "benchmarks" / "modelos_onnx" / "yolo26n_plantvillage_classify.onnx"
        ),
        "xgb_riesgo_mejorado": (
            CANONICAL_ROOT / "mejoras" / "benchmarks" / "xgb_riesgo_mejorado.pkl"
        ),
    }

    models_status = {
        name: {
            "exists": path.is_file(),
            "size_mb": round(path.stat().st_size / (1024 * 1024), 2) if path.is_file() else 0.0,
            "path": str(path),
        }
        for name, path in model_targets.items()
    }

    db_path = data_dir / "invernadero_relacional.db"
    passwd_path = BASE_DIR / "config" / "mosquitto" / "passwd"
    env_path = BASE_DIR / ".env"

    payload: Dict[str, Any] = {
        "python": sys.version.split()[0],
        "executable": sys.executable,
        "cpu_count": os.cpu_count(),
        "ram": ram,
        "git": git,
        "data_dir": str(data_dir),
        "sqlite_db": {"exists": db_path.is_file(), "path": str(db_path)},
        "env_file": env_path.is_file(),
        "mosquitto_passwd": passwd_path.is_file(),
        "flags": {
            "VISION_LAZY_LOAD": os.getenv("VISION_LAZY_LOAD", "false"),
            "VISION_BACKEND": os.getenv("VISION_BACKEND", "pytorch"),
            "WORKER_USE_XGBOOST": os.getenv("WORKER_USE_XGBOOST", "false"),
            "MQTT_COMPAT_ESP32_LEGACY": os.getenv("MQTT_COMPAT_ESP32_LEGACY", "false"),
            "API_AUTH_TOKEN_SET": bool(os.getenv("API_AUTH_TOKEN", "")),
        },
        "models": models_status,
    }

    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    console.print(Panel.fit(
        f"[bold cyan]Invernadero IoT-PID-IA (La Paz)[/bold cyan]\n"
        f"Python: [green]{payload['python']}[/green] | CPUs: {payload['cpu_count']} | "
        f"RAM: {ram['available_gb']} / {ram['total_gb']} GB\n"
        f"Git: [yellow]{git['branch']}[/yellow] @ {git['commit']} (tag tesis-v1: {git['tesis_v1']})\n"
        f"DATA_DIR: {data_dir}\n"
        f".env: {'OK' if payload['env_file'] else 'Falta (copiar .env.example)'} | "
        f"Mosquitto passwd: {'OK' if payload['mosquitto_passwd'] else 'Falta (ejecutar gen-passwd)'} | "
        f"SQLite: {'OK' if db_path.is_file() else 'Falta (make init-db)'}",
        title="Estado del Sistema",
    ))

    table = Table(title="Modelos y Artefactos IA")
    table.add_column("Artefacto", style="cyan")
    table.add_column("Estado", style="bold")
    table.add_column("Tamaño (MB)", justify="right")
    table.add_column("Ruta")
    for name, info in models_status.items():
        badge = "[green]OK[/green]" if info["exists"] else "[yellow]Ausente[/yellow]"
        table.add_row(name, badge, f"{info['size_mb']:.2f}", info["path"])
    console.print(table)
    return 0


def cmd_verify_tesis(_: argparse.Namespace) -> int:
    """Ejecuta el verificador criptográfico de integridad de la tesis (77/77 SHA-256)."""
    verifier = _resolve_script("mejoras/_baseline/verificar_integridad.py")
    console.print(f"[cyan]Ejecutando verificador de tesis:[/cyan] {verifier}")
    rc = _run_python_script(verifier, [])
    if rc == 0:
        console.print("[bold green]✔ Integridad de la tesis verificada (código 0).[/bold green]")
    else:
        console.print(f"[bold red]✘ Verificación falló con código {rc}.[/bold red]")
    return rc


def cmd_tesis_fase5(args: argparse.Namespace) -> int:
    """Reproduce Fase 5 en --modo tesis sin sobrescribir artefactos congelados."""
    data_dir = args.data_dir or (_resolve_data_dir() / "synthetic")
    out_dir = args.out_dir or (BASE_DIR / "mejoras" / "benchmarks" / "fase5_tesis")
    script = _resolve_script("scripts/ejecutar_fase5_riesgo_fusion.py")
    console.print(f"[cyan]Reproduciendo Fase 5 (--modo tesis)[/cyan] -> out-dir: {out_dir}")
    return _run_python_script(
        script,
        ["--modo", "tesis", "--data-dir", str(data_dir), "--out-dir", str(out_dir)],
    )


def cmd_mejorado_fase5(args: argparse.Namespace) -> int:
    """Ejecuta Fase 5 en --modo mejorado con Optuna, CV temporal y exportación."""
    data_dir = args.data_dir or (_resolve_data_dir() / "synthetic")
    out_dir = args.out_dir or (BASE_DIR / "mejoras" / "benchmarks" / "fase5_mejorado")
    export_path = args.export_model or (BASE_DIR / "mejoras" / "benchmarks" / "xgb_riesgo_mejorado.pkl")
    script = _resolve_script("scripts/ejecutar_fase5_riesgo_fusion.py")
    cmd_args = [
        "--modo",
        "mejorado",
        "--data-dir",
        str(data_dir),
        "--out-dir",
        str(out_dir),
        "--cv-folds",
        str(args.cv_folds),
        "--tune-optuna-trials",
        str(args.tune_optuna_trials),
        "--export-model",
        str(export_path),
    ]
    console.print(f"[cyan]Ejecutando Fase 5 (--modo mejorado)[/cyan] -> export: {export_path}")
    return _run_python_script(script, cmd_args)


def cmd_bench_onnx(args: argparse.Namespace) -> int:
    """Ejecuta dry-run o benchmark CPU ONNX vs PyTorch en scripts/mejora_entrenamiento_vision.py."""
    data_dir = _resolve_data_dir()
    script = _resolve_script("scripts/mejora_entrenamiento_vision.py")
    cmd_args = [
        "--modo",
        args.modo,
        "--processed-dir",
        str(data_dir / "processed"),
        "--models-dir",
        str(data_dir / "models" / "entrenados_colab"),
    ]
    if args.out_json is not None:
        cmd_args.extend(["--out-json", str(args.out_json)])
    console.print(f"[cyan]Ejecutando visión ({args.modo})[/cyan] usando {data_dir}")
    return _run_python_script(script, cmd_args)


def cmd_pipeline(args: argparse.Namespace) -> int:
    """Delega ejecución a scripts/pipeline_datos.py."""
    script = _resolve_script("scripts/pipeline_datos.py")
    forwarded = list(args.pipeline_args or [])
    if forwarded and forwarded[0] == "--":
        forwarded = forwarded[1:]
    if not forwarded:
        forwarded = ["--help"]
    return _run_python_script(script, forwarded)


def _mosquitto_pbkdf2_hash(password: str) -> str:
    """Genera hash PBKDF2-SHA512 idéntico al formato $7$101$ de eclipse-mosquitto."""
    salt = secrets.token_bytes(12)
    dk = hashlib.pbkdf2_hmac("sha512", password.encode("utf-8"), salt, 101, dklen=64)
    salt_b64 = base64.b64encode(salt).decode("ascii")
    dk_b64 = base64.b64encode(dk).decode("ascii")
    return f"$7$101${salt_b64}${dk_b64}"


def _extract_example_users(example_path: Path) -> List[str]:
    """Extrae los nombres de usuario declarados en config/mosquitto/passwd.example."""
    users: List[str] = []
    if not example_path.is_file():
        return ["admin_iot", "esp32_nodo", "fastapi_server", "telegraf_worker"]
    for raw_line in example_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        user = line.split(":", 1)[0].strip()
        if user and user not in users:
            users.append(user)
    return users or ["admin_iot", "esp32_nodo", "fastapi_server", "telegraf_worker"]


def _resolve_mqtt_credentials(
    users: List[str],
    env_vars: Dict[str, str],
) -> List[Tuple[str, str, str]]:
    """Resuelve usuario, contraseña y origen sin imprimir secretos."""
    mapping = {
        "admin_iot": ("MQTT_ADMIN_PASSWORD", "MQTT_PASSWORD"),
        "esp32_nodo": ("ESP32_MQTT_PASSWORD", "MQTT_PASSWORD"),
        "fastapi_server": ("FASTAPI_MQTT_PASSWORD", "MQTT_PASSWORD"),
        "telegraf_worker": ("MQTT_PASSWORD", "TELEGRAF_MQTT_PASSWORD"),
    }
    resolved: List[Tuple[str, str, str]] = []
    extra_user = env_vars.get("MQTT_USER", "").strip()
    target_users = list(users)
    if extra_user and extra_user not in target_users:
        target_users.append(extra_user)

    for user in target_users:
        keys = mapping.get(user, ("MQTT_PASSWORD",))
        pwd = ""
        source = "aleatoria_segura"
        for k in keys:
            candidate = os.getenv(k) or env_vars.get(k, "")
            if candidate:
                pwd = candidate
                source = f".env ({k})"
                break
        if not pwd:
            pwd = secrets.token_urlsafe(18)
        resolved.append((user, pwd, source))
    return resolved


def cmd_gen_passwd(args: argparse.Namespace) -> int:
    """Genera config/mosquitto/passwd local desde .env / passwd.example sin exponer secretos."""
    env_path = args.env_file if args.env_file.is_file() else (BASE_DIR / ".env.example")
    env_vars = _parse_env_file(env_path)
    example_path = BASE_DIR / "config" / "mosquitto" / "passwd.example"
    out_path = args.output
    users = _extract_example_users(example_path)
    creds = _resolve_mqtt_credentials(users, env_vars)

    if args.dry_run:
        table = Table(title="Vista previa gen-passwd (sin escribir ni mostrar claves)")
        table.add_column("Usuario")
        table.add_column("Origen contraseña")
        for user, _, source in creds:
            table.add_row(user, source)
        console.print(table)
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    if args.use_docker:
        if shutil.which("docker") is None:
            console.print("[red]Error: docker no está disponible en PATH.[/red]")
            return 1
        out_path.write_text("", encoding="utf-8")
        for idx, (user, pwd, _) in enumerate(creds):
            flag = "-bc" if idx == 0 else "-b"
            res = subprocess.run(
                [
                    "docker", "run", "--rm",
                    "-v", f"{out_path.parent.resolve()}:/mosquitto/config",
                    "eclipse-mosquitto:2.0.18",
                    "mosquitto_passwd", flag, f"/mosquitto/config/{out_path.name}", user, pwd,
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            if res.returncode != 0:
                console.print(f"[red]Error ejecutando mosquitto_passwd en Docker: {res.stderr.strip()}[/red]")
                return int(res.returncode)
    else:
        lines = [f"{user}:{_mosquitto_pbkdf2_hash(pwd)}" for user, pwd, _ in creds]
        out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    os.chmod(out_path, 0o600)
    console.print(
        f"[bold green]✔ Archivo Mosquitto generado en {out_path}[/bold green] "
        f"({len(creds)} usuarios, permisos 0600, origen env: {env_path.name})."
    )
    return 0


def cmd_dashboard_mejoras(args: argparse.Namespace) -> int:
    """Genera o sirve el panel HTML interactivo de mejoras y benchmarks."""
    script = _resolve_script("scripts/dashboard_mejoras.py")
    cmd_args = ["--out", str(args.out)]
    if args.json_out is not None:
        cmd_args.extend(["--json-out", str(args.json_out)])
    if args.serve:
        cmd_args.extend(["--serve", "--port", str(args.port)])
        return _run_python_script(script, cmd_args)

    rc = _run_python_script(script, cmd_args)
    if rc == 0 and args.open:
        webbrowser.open(args.out.resolve().as_uri())
    return rc


def build_parser() -> argparse.ArgumentParser:
    """Construye la interfaz CLI unificada con todos los subcomandos."""
    parser = argparse.ArgumentParser(
        prog="cli.py",
        description="CLI Operativa del Sistema IoT-PID-IA para Invernadero de Papa (La Paz).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_status = sub.add_parser("status", help="Estado del entorno, RAM, Git, modelos y flags.")
    p_status.add_argument("--json", action="store_true", help="Emite salida estructurada en JSON.")
    p_status.set_defaults(func=cmd_status)

    p_verify = sub.add_parser("verify-tesis", help="Verifica integridad SHA-256 de la tesis (77/77).")
    p_verify.set_defaults(func=cmd_verify_tesis)

    p_tesis5 = sub.add_parser("tesis-fase5", help="Reproduce Fase 5 en --modo tesis de forma segura.")
    p_tesis5.add_argument("--data-dir", type=Path, default=None)
    p_tesis5.add_argument("--out-dir", type=Path, default=None)
    p_tesis5.set_defaults(func=cmd_tesis_fase5)

    p_mej5 = sub.add_parser("mejorado-fase5", help="Ejecuta Fase 5 --modo mejorado con exportación.")
    p_mej5.add_argument("--data-dir", type=Path, default=None)
    p_mej5.add_argument("--out-dir", type=Path, default=None)
    p_mej5.add_argument("--export-model", type=Path, default=None)
    p_mej5.add_argument("--cv-folds", type=int, default=5)
    p_mej5.add_argument("--tune-optuna-trials", type=int, default=20)
    p_mej5.set_defaults(func=cmd_mejorado_fase5)

    p_onnx = sub.add_parser("bench-onnx", help="Ejecuta dry-run o benchmark CPU ONNX de visión.")
    p_onnx.add_argument(
        "--modo",
        choices=("dry-run-check", "benchmark-onnx"),
        default="dry-run-check",
        help="Modo de ejecución en mejora_entrenamiento_vision.py",
    )
    p_onnx.add_argument("--out-json", type=Path, default=None)
    p_onnx.set_defaults(func=cmd_bench_onnx)

    p_pipe = sub.add_parser("pipeline", help="Ejecuta scripts/pipeline_datos.py con sus subcomandos.")
    p_pipe.add_argument("pipeline_args", nargs=argparse.REMAINDER)
    p_pipe.set_defaults(func=cmd_pipeline)

    p_pass = sub.add_parser("gen-passwd", help="Genera config/mosquitto/passwd local desde .env.")
    p_pass.add_argument("--env-file", type=Path, default=BASE_DIR / ".env")
    p_pass.add_argument("--output", type=Path, default=BASE_DIR / "config" / "mosquitto" / "passwd")
    p_pass.add_argument("--use-docker", action="store_true", help="Usa eclipse-mosquitto:2.0.18 en Docker.")
    p_pass.add_argument("--dry-run", action="store_true", help="Muestra usuarios y origen sin escribir.")
    p_pass.set_defaults(func=cmd_gen_passwd)

    p_dash = sub.add_parser("dashboard-mejoras", help="Genera o sirve el panel HTML de mejoras.")
    p_dash.add_argument("--out", type=Path, default=Path(tempfile.gettempdir()) / "panel_mejoras.html")
    p_dash.add_argument("--json-out", type=Path, default=None)
    p_dash.add_argument("--serve", action="store_true", help="Inicia servidor HTTP local en --port.")
    p_dash.add_argument("--port", type=int, default=8050)
    p_dash.add_argument("--open", action="store_true", help="Abre el archivo HTML en el navegador.")
    p_dash.set_defaults(func=cmd_dashboard_mejoras)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """Punto de entrada de la CLI unificada."""
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
