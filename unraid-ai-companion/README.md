# Unraid AI Companion

Read-only API for exposing Unraid server status to AI assistants such as Open WebUI.

## Current endpoints

- `GET /health`
- `GET /system`
- `GET /docker`
- `GET /docker/{container_name}/logs?tail=100`

## Run locally with Docker Compose

```bash
docker compose up -d --build
```

## Test

```bash
curl http://localhost:8088/health
curl http://localhost:8088/system
curl http://localhost:8088/docker
```

## Unraid notes

The container mounts Docker's socket as read-only:

```yaml
/var/run/docker.sock:/var/run/docker.sock:ro
```

This first version is intended to be read-only. Do not add write actions until confirmation and permission controls exist.
