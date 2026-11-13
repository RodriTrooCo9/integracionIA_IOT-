#!/usr/bin/env python3
"""Local, zero-dependency experiment tracker backed by SQLite (WAL) and JSON export.

Stores runs, hyperparameters, step/final metrics, and artifact checksums under
`mejoras/benchmarks/experimentos_tracking.db` (or a custom path) without
requiring external tracking servers.
"""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import time
from typing import Any, Iterator
import uuid

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_TRACKING_DB = BASE_DIR / "mejoras" / "benchmarks" / "experimentos_tracking.db"

_SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS runs (
    run_id TEXT PRIMARY KEY,
    experiment_name TEXT NOT NULL,
    run_name TEXT,
    status TEXT NOT NULL,
    seed INTEGER,
    git_commit TEXT,
    started_at TEXT NOT NULL,
    finished_at TEXT,
    duration_s REAL,
    tags_json TEXT,
    notes TEXT
);

CREATE TABLE IF NOT EXISTS params (
    run_id TEXT NOT NULL REFERENCES runs(run_id) ON DELETE CASCADE,
    key TEXT NOT NULL,
    value TEXT NOT NULL,
    PRIMARY KEY (run_id, key)
);

CREATE TABLE IF NOT EXISTS metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id TEXT NOT NULL REFERENCES runs(run_id) ON DELETE CASCADE,
    key TEXT NOT NULL,
    value REAL NOT NULL,
    step INTEGER NOT NULL DEFAULT 0,
    recorded_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS artifacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id TEXT NOT NULL REFERENCES runs(run_id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    path TEXT NOT NULL,
    sha256 TEXT,
    size_bytes INTEGER
);

CREATE INDEX IF NOT EXISTS idx_runs_experiment ON runs(experiment_name, started_at);
CREATE INDEX IF NOT EXISTS idx_metrics_run ON metrics(run_id, key, step);
"""


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def file_sha256(path: Path) -> str:
    """Compute SHA-256 hex digest of a file in streaming chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _detect_git_commit(repo_dir: Path) -> str | None:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=str(repo_dir),
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=2,
        )
        return out.strip() or None
    except Exception:
        return None


class ExperimentTracker:
    """Lightweight local ML experiment tracker using SQLite WAL + JSON export."""

    def __init__(self, db_path: str | Path = DEFAULT_TRACKING_DB) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._start_monotime: dict[str, float] = {}
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), timeout=20.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode = WAL;")
        conn.execute("PRAGMA synchronous = NORMAL;")
        conn.execute("PRAGMA busy_timeout = 5000;")
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.executescript(_SCHEMA_SQL)

    def start_run(
        self,
        experiment_name: str,
        run_name: str | None = None,
        seed: int | None = None,
        tags: dict[str, Any] | None = None,
        notes: str | None = None,
    ) -> str:
        """Register a new experiment run and return its unique run_id."""
        run_id = f"{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
        self._start_monotime[run_id] = time.monotonic()
        git_commit = _detect_git_commit(BASE_DIR)
        tags_json = json.dumps(tags or {}, ensure_ascii=False, sort_keys=True)
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO runs (
                    run_id, experiment_name, run_name, status, seed,
                    git_commit, started_at, tags_json, notes
                ) VALUES (?, ?, ?, 'RUNNING', ?, ?, ?, ?, ?)
                """,
                (run_id, experiment_name, run_name, seed, git_commit, _utc_now_iso(), tags_json, notes),
            )
        return run_id

    def log_params(self, run_id: str, params: dict[str, Any]) -> None:
        """Persist key-value hyperparameters for a run."""
        if not params:
            return
        rows = []
        for key, val in params.items():
            serialized = json.dumps(val, ensure_ascii=False) if isinstance(val, (dict, list, tuple)) else str(val)
            rows.append((run_id, str(key), serialized))
        with self._connect() as conn:
            conn.executemany(
                "INSERT OR REPLACE INTO params (run_id, key, value) VALUES (?, ?, ?)",
                rows,
            )

    def log_metric(self, run_id: str, key: str, value: float, step: int = 0) -> None:
        """Record a single scalar metric."""
        self.log_metrics(run_id, {key: value}, step=step)

    def log_metrics(self, run_id: str, metrics: dict[str, float], step: int = 0) -> None:
        """Record multiple scalar metrics at a given step."""
        if not metrics:
            return
        now = _utc_now_iso()
        rows = [(run_id, str(k), float(v), int(step), now) for k, v in metrics.items()]
        with self._connect() as conn:
            conn.executemany(
                "INSERT INTO metrics (run_id, key, value, step, recorded_at) VALUES (?, ?, ?, ?, ?)",
                rows,
            )

    def log_artifact(self, run_id: str, path: str | Path, name: str | None = None) -> None:
        """Record an output artifact path along with its SHA-256 and byte size."""
        artifact_path = Path(path)
        sha256 = file_sha256(artifact_path) if artifact_path.is_file() else None
        size_bytes = artifact_path.stat().st_size if artifact_path.is_file() else None
        artifact_name = name or artifact_path.name
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO artifacts (run_id, name, path, sha256, size_bytes) VALUES (?, ?, ?, ?, ?)",
                (run_id, artifact_name, str(artifact_path), sha256, size_bytes),
            )

    def end_run(self, run_id: str, status: str = "FINISHED", notes: str | None = None) -> None:
        """Mark a run as FINISHED or FAILED and compute total duration."""
        t0 = self._start_monotime.pop(run_id, None)
        duration_s = round(time.monotonic() - t0, 4) if t0 is not None else None
        with self._connect() as conn:
            if notes is not None:
                conn.execute(
                    "UPDATE runs SET status = ?, finished_at = ?, duration_s = COALESCE(?, duration_s), notes = ? WHERE run_id = ?",
                    (status, _utc_now_iso(), duration_s, notes, run_id),
                )
            else:
                conn.execute(
                    "UPDATE runs SET status = ?, finished_at = ?, duration_s = COALESCE(?, duration_s) WHERE run_id = ?",
                    (status, _utc_now_iso(), duration_s, run_id),
                )

    @contextmanager
    def run(
        self,
        experiment_name: str,
        run_name: str | None = None,
        seed: int | None = None,
        tags: dict[str, Any] | None = None,
        notes: str | None = None,
    ) -> Iterator[str]:
        """Context manager that starts a run and finalizes status automatically."""
        run_id = self.start_run(
            experiment_name=experiment_name,
            run_name=run_name,
            seed=seed,
            tags=tags,
            notes=notes,
        )
        try:
            yield run_id
        except Exception as exc:
            self.end_run(run_id, status="FAILED", notes=f"{type(exc).__name__}: {exc}")
            raise
        else:
            self.end_run(run_id, status="FINISHED")

    def get_run(self, run_id: str) -> dict[str, Any]:
        """Fetch full details (metadata, params, metrics, artifacts) for one run."""
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM runs WHERE run_id = ?", (run_id,)).fetchone()
            if row is None:
                raise KeyError(f"Run no encontrado: {run_id}")
            params = {
                r["key"]: r["value"]
                for r in conn.execute("SELECT key, value FROM params WHERE run_id = ?", (run_id,))
            }
            metrics_rows = conn.execute(
                "SELECT key, value, step, recorded_at FROM metrics WHERE run_id = ? ORDER BY id ASC",
                (run_id,),
            ).fetchall()
            artifacts_rows = conn.execute(
                "SELECT name, path, sha256, size_bytes FROM artifacts WHERE run_id = ? ORDER BY id ASC",
                (run_id,),
            ).fetchall()
        latest_metrics = {}
        history = []
        for m in metrics_rows:
            latest_metrics[m["key"]] = m["value"]
            history.append({"key": m["key"], "value": m["value"], "step": m["step"], "recorded_at": m["recorded_at"]})
        return {
            "run_id": row["run_id"],
            "experiment_name": row["experiment_name"],
            "run_name": row["run_name"],
            "status": row["status"],
            "seed": row["seed"],
            "git_commit": row["git_commit"],
            "started_at": row["started_at"],
            "finished_at": row["finished_at"],
            "duration_s": row["duration_s"],
            "tags": json.loads(row["tags_json"] or "{}"),
            "notes": row["notes"],
            "params": params,
            "latest_metrics": latest_metrics,
            "metrics_history": history,
            "artifacts": [dict(a) for a in artifacts_rows],
        }

    def list_runs(self, experiment_name: str | None = None, limit: int = 50) -> list[dict[str, Any]]:
        """List recent runs optionally filtered by experiment_name."""
        with self._connect() as conn:
            if experiment_name:
                rows = conn.execute(
                    "SELECT run_id FROM runs WHERE experiment_name = ? ORDER BY started_at DESC LIMIT ?",
                    (experiment_name, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT run_id FROM runs ORDER BY started_at DESC LIMIT ?",
                    (limit,),
                ).fetchall()
        return [self.get_run(r["run_id"]) for r in rows]

    def export_json(self, out_path: str | Path, experiment_name: str | None = None, limit: int = 200) -> Path:
        """Export tracked runs to a structured JSON file."""
        target = Path(out_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "exported_at": _utc_now_iso(),
            "db_path": str(self.db_path),
            "runs": self.list_runs(experiment_name=experiment_name, limit=limit),
        }
        target.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        return target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspector CLI para tracking_experimentos.py")
    parser.add_argument("--db", type=Path, default=DEFAULT_TRACKING_DB, help="Ruta a la base SQLite de tracking")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="Listar corridas registradas")
    p_list.add_argument("--experiment", type=str, default=None)
    p_list.add_argument("--limit", type=int, default=20)

    p_export = sub.add_parser("export", help="Exportar corridas a JSON")
    p_export.add_argument("--out", type=Path, required=True)
    p_export.add_argument("--experiment", type=str, default=None)

    args = parser.parse_args(argv)
    tracker = ExperimentTracker(args.db)
    if args.cmd == "list":
        runs = tracker.list_runs(experiment_name=args.experiment, limit=args.limit)
        print(json.dumps(runs, indent=2, ensure_ascii=False))
    elif args.cmd == "export":
        out = tracker.export_json(args.out, experiment_name=args.experiment)
        print(f"Exportado: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
