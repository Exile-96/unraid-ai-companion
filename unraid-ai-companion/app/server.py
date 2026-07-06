from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from app.services.docker_service import list_containers as docker_list_containers
from app.services.docker_service import get_container_logs as docker_get_container_logs
from app.services.system_service import get_system_status as system_get_status

mcp = FastMCP("Unraid AI Companion")


@mcp.tool()
def health() -> dict[str, str]:
    """Check whether the Unraid AI Companion MCP server is running."""
    return {"status": "ok", "service": "unraid-ai-companion", "mode": "read-only"}


@mcp.tool()
def system_status() -> dict[str, Any]:
    """Get read-only CPU, memory, hostname, platform, and uptime information."""
    return system_get_status()


@mcp.tool()
def list_containers() -> dict[str, Any]:
    """List Docker containers with status, image, ports, and restart policy."""
    return docker_list_containers()


@mcp.tool()
def container_logs(container_name: str, tail: int = 100) -> dict[str, Any]:
    """Get recent logs from a Docker container. Read-only. Tail is capped at 1000 lines."""
    return docker_get_container_logs(container_name, tail)


if __name__ == "__main__":
    mcp.run(transport="sse")
