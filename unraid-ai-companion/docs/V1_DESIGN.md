# RackGPT v1 Design

RackGPT is an AI companion for Unraid and homelab servers.

## Goals

- Provide safe, read-only system insight first
- Expose clean AI tools through MCP
- Support Open WebUI
- Use structured data, not shell-output guessing
- Be secure by default
- Grow into a Community Applications installable project

## v1 Core Services

1. DockerService
   - list containers
   - container stats
   - container logs

2. SystemService
   - CPU
   - RAM
   - uptime
   - load

3. StorageService
   - mount usage
   - cache usage
   - share usage

4. LogService
   - syslog tail
   - recent warnings
   - recent errors

5. GpuService
   - NVIDIA GPU stats
   - VRAM usage
   - temperature

## v1 MCP Tools

- health_check
- system_status
- list_containers
- container_stats
- container_logs
- storage_usage
- cache_usage
- syslog_recent
- syslog_errors
- gpu_status

## Permissions

v1 is read-only.

No container restarts, file deletion, script execution, or configuration changes.

Write actions will be added later behind explicit confirmation.

## Architecture

```text
backend/
  api/
  services/
  tools/
  mcp/
  models/
  config/
  main.py

docs/
tests/
docker/
.github/
