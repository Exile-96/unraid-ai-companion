from fastapi import FastAPI, HTTPException, Query

from app.docker_tools import get_container_logs, list_containers
from app.system_tools import get_system_status

app = FastAPI(
    title="Unraid AI Companion",
    description="Read-only tools for exposing Unraid server status to AI assistants.",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok", "service": "unraid-ai-companion", "version": "0.1.0"}


@app.get("/system")
def system():
    return get_system_status()


@app.get("/docker")
def docker():
    try:
        return list_containers()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Docker read failed: {exc}") from exc


@app.get("/docker/{container_name}/logs")
def docker_logs(container_name: str, tail: int = Query(default=100, ge=1, le=1000)):
    try:
        return get_container_logs(container_name=container_name, tail=tail)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Docker logs read failed: {exc}") from exc
