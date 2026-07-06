# Unraid AI Companion

Read-only MCP tool server for connecting Open WebUI to an Unraid server.

## Current tools

- `health`
- `system_status`
- `list_containers`
- `container_logs`

## Run on Unraid

```bash
git clone https://github.com/Exile-96/unraid-ai-companion.git
cd unraid-ai-companion
docker compose up -d --build
```

The MCP SSE endpoint will be available on:

```text
http://YOUR_UNRAID_IP:8000/sse
```

## Open WebUI

In Open WebUI, add an MCP server / external tool pointing to:

```text
http://YOUR_UNRAID_IP:8000/sse
```

## Security

This first version is read-only. It mounts Docker's socket as read-only and exposes only status/logging tools.
