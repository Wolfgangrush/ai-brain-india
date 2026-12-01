# MCP Integration — Claude Code

## Setup

Run the MCP server:

```bash
python mcp_server.py
```

Or add to Claude Code:

```bash
claude mcp add mempal -- python /path/to/brain/mcp_server.py
```

## Available Tools

- **brain_status** — palace stats (wings, rooms, drawer counts)
- **brain_search** — semantic search across all memories
- **brain_list_wings** — list all projects in the palace

## Usage in Claude Code

Once configured, Claude Code can search your memories directly during conversations.
