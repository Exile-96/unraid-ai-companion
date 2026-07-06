from __future__ import annotations

import docker
from docker.errors import NotFound


def _docker_client():
    return docker.from_env()


def list_containers():
    client = _docker_client()
    containers = client.containers.list(all=True)

    results = []
    for container in containers:
        attrs = container.attrs
        results.append(
            {
                "name": container.name,
                "id": container.short_id,
                "image": attrs.get("Config", {}).get("Image"),
                "status": container.status,
                "created": attrs.get("Created"),
                "restart_policy": attrs.get("HostConfig", {}).get("RestartPolicy", {}),
                "ports": attrs.get("NetworkSettings", {}).get("Ports", {}),
                "labels": attrs.get("Config", {}).get("Labels", {}),
            }
        )

    return {"count": len(results), "containers": results}


def get_container_logs(container_name: str, tail: int = 100):
    client = _docker_client()
    try:
        container = client.containers.get(container_name)
    except NotFound as exc:
        raise ValueError(f"Container not found: {container_name}") from exc

    logs = container.logs(tail=tail, timestamps=True).decode("utf-8", errors="replace")
    return {
        "container": container.name,
        "status": container.status,
        "tail": tail,
        "logs": logs,
    }
