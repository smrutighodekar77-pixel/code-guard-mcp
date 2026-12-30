# mcp-server

A Python [Model Context Protocol](https://modelcontextprotocol.io/) server built with the official SDK (`mcp` v2). Cursor (and other hosts) launch it over **stdio**.

## What it exposes

| Kind | Name | Purpose |
| --- | --- | --- |
| Tool | `add` | Add two numbers |
| Tool | `save_note` / `get_note` / `list_notes` | In-memory notes |
| Resource | `notes://all` | All notes as text |
| Resource | `info://server` | Server name, note count, UTC time |
| Prompt | `summarize_notes` | Template that asks the model to summarize notes |

Edit `src/mcp_server/server.py` to replace these with your own.

## Setup

You need [uv](https://docs.astral.sh/uv/). Then:

```powershell
cd C:\Users\dell\mcp-server
uv sync --all-groups
```

## Run

stdio (what Cursor uses; it waits on stdin, so it looks like it hangs if you run it yourself):

```powershell
uv run mcp-server
```

Inspector (interactive UI; needs `npx`):

```powershell
uv run mcp dev src/mcp_server/server.py
```

HTTP instead of stdio:

```powershell
uv run mcp run src/mcp_server/server.py --transport streamable-http
```

## Tests

```powershell
uv run pytest
```

Tests talk to the server **in memory** (`Client(mcp)`). No subprocess and no port.

## Connect in Cursor

This repo includes `.cursor/mcp.json`. After `uv sync`, reload MCP in Cursor Settings → MCP. You should see **mcp-server** with the tools above.

If it does not appear:

1. Confirm `C:\Users\dell\.local\bin\uv.exe` exists.
2. Confirm `uv run --directory C:\Users\dell\mcp-server mcp-server` sits and waits (Ctrl+C to stop).
3. Restart Cursor so it re-reads MCP config.

## Add your own tools

```python
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

mcp = MCPServer("mcp-server")

@mcp.tool()
def search(query: str) -> str:
    """Search your data."""
    if not query.strip():
        raise ToolError("query cannot be empty")
    return "results here"
```

Type hints become the JSON schema. The docstring becomes the tool description the model sees.

Docs: [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/).
