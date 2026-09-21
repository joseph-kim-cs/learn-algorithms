"""Paths, settings and small JSON helpers."""
import json
import os
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB_DIR = ROOT / "web"

DEFAULTS = {
    "time": "09:30",      # daily notification time (24h, local)
    "port": 8765,         # local quiz server port
    "auto_open": True,    # also open the quiz in your browser when the notification fires
    "idle_minutes": 120,  # background server exits after this much inactivity
}


def data_dir():
    """Where progress lives. Override with LEARN_ALGOS_HOME (e.g. a synced folder)."""
    d = Path(os.environ.get("LEARN_ALGOS_HOME") or Path.home() / ".learn-algorithms")
    d.mkdir(parents=True, exist_ok=True)
    return d


def read_json(path, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_json(path, obj):
    """Atomic write so a crash never leaves half a progress file."""
    path = Path(path)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, sort_keys=True)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def load_config():
    cfg = dict(DEFAULTS)
    cfg.update(read_json(data_dir() / "config.json", {}))
    return cfg


def save_config(cfg):
    write_json(data_dir() / "config.json", cfg)
