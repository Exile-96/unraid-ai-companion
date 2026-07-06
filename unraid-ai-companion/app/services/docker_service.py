from __future__ import annotations

from typing import Any
import docker
from docker.errors import DockerException, NotFound


def _client() -> docker.DockerClient:
    return docker.from_env()


def list_containers() -> dict[str, Any]:
    """Return a read-only summary of Docker containers."""
    try:
        client = _client()
        containers = client.containers.list(all=True)
        result: list[dict[str, Any]] = []

        for container in containers:
            attrs = container.attrs or {}
            state = attrs.get("State", {})
            config = attrs.get("Config", {})
            host_config = attrs.get("HostConfig", {})
            network_settings = attrs.get("NetworkSettings", {})

            result.append(
                {
                    "name": container.name,
                    "id": container.short_id,
                    "image": config.get("Image"),
                    "status": container.status,
                    "running": bool(state.get("Running")),
                    "started_at": state.get("StartedAt"),
                    "finished_at": state.get("FinishedAt"),
                    "exit_code": state.get("ExitCode"),
                    "restart_policy": host_config.get("RestartPolicy"),
                    "ports": network_settings.get("Ports"),
                }
            )

        return {"ok": True, "count": len(result), "containers": result}
    except DockerException as exc:
        return {"ok": False, "error": str(exc)}


def get_container_logs(name: str, tail: int = 100) -> dict[str, Any]:
    """Return recent logs for a Docker container."""
    safe_tail = max(1, min(int(tail), 1000))
    try:
        client = _client()
        container = client.containers.get(name)
        logs = container.logs(tail=safe_tail, timestamps=True).decode("utf-8", errors="replace")
        return {"ok": True, "container": name, "tail": safe_tail, "logs": logs}
    except NotFound:
        return {"ok": False, "error": f"Container not found: {name}"}
    except DockerException as exc:
        return {"ok": False, "error": str(exc)}
