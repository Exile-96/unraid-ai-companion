from __future__ import annotations

from typing import Any
import platform
import time

import psutil


def _gb(value: int | float) -> float:
    return round(float(value) / (1024 ** 3), 2)


def get_system_status() -> dict[str, Any]:
    memory = psutil.virtual_memory()
    boot_time = psutil.boot_time()

    return {
        "ok": True,
        "hostname": platform.node(),
        "platform": platform.platform(),
        "cpu": {
            "percent": psutil.cpu_percent(interval=1),
            "cores": psutil.cpu_count(logical=False),
            "threads": psutil.cpu_count(logical=True),
        },
        "memory": {
            "total_gb": _gb(memory.total),
            "used_gb": _gb(memory.used),
            "available_gb": _gb(memory.available),
            "percent": memory.percent,
        },
        "uptime_seconds": int(time.time() - boot_time),
    }
