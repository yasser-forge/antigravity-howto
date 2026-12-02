# Module 05: MCP Servers & Sidecars

> **Goal:** Connect **Google Antigravity** to external tools, databases, and services via `mcp_config.json`, understanding `Eager` vs. `Lazy` tools, `MCP Apps`, and `Sidecars`.

---

## 1. Connection & Tool Flow

```mermaid
flowchart LR
    Agent["Antigravity Agent"] --> LS["Language Server"]
    LS --> Stdio["Stdio (local: command / args / env)"]
    LS --> HTTP["Streamable HTTP (remote: url)"]
    Stdio --> Tools["Tool Discovery (Eager / Lazy) & Resources"]
    HTTP --> Tools
    Tools --> UI["MCP Apps (Interactive UI)"]
```

---

## 2. Configuration (`mcp_config.json`)

- **Global:** `~/.gemini/config/mcp_config.json`
- **Plugin-Scoped:** `plugins/<plugin_name>/mcp_config.json`
- **Inspect in UI:** **Additional Options (`...`) > MCP Servers**
- **Transports:**
  - **Stdio:** `command`, `args`, `env` for local executables.
  - **Streamable HTTP:** `url` (typically `/mcp`). Legacy HTTP+SSE (`2024-11-05`) is not supported directly; bridge it via `mcp-remote` over Stdio if needed.
- **Eager vs. Lazy & Resources:** Lazy tools are called via `call_mcp_tool` after reading their schema, keeping the context lean. Resources use `list_resources` and `read_resource`.
- **MCP Apps & Sidecars:** `MCP Apps` render rich interactive UIs in the chat or side pane; `Sidecars` run companion services alongside the agent.

---

## 3. Copy-Paste Template (`mcp_config.json`)

```json
{
  "mcpServers": {
    "sqlite-helper": {
      "command": "sqlite-mcp-server",
      "args": ["/path/to/database.db"],
      "env": { "DB_READONLY": "true" }
    },
    "remote-service": {
      "url": "https://mcp.mycompany.com/mcp"
    }
  }
}
```

---

- **Previous:** [`04-subagents-and-swarms/README.md`](../04-subagents-and-swarms/README.md)
- **Index:** [`INDEX.md`](../INDEX.md)
- **Next:** [`06-hooks/README.md`](../06-hooks/README.md)
