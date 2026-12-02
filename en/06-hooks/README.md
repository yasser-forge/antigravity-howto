# Module 06: Lifecycle Hooks (`hooks.json`)

> **Goal:** Execute deterministic shell commands or scripts at specific points in the **Google Antigravity** agent loop for linting, safety guards, and diagnostics.

---

## 1. Hook Lifecycle

```mermaid
flowchart LR
    S["SessionStart"] --> PreInv["PreInvocation"]
    PreInv --> PreTool["PreToolUse (+ matcher)"]
    PreTool --> Exec["Tool Execution"]
    Exec --> PostTool["PostToolUse (+ matcher)"]
    PostTool --> PostInv["PostInvocation"]
    PostInv --> Stop["Stop"]
```

---

## 2. Events & Structure (`.agents/hooks.json`)

- **Flat events:** `SessionStart`, `PreInvocation`, `PostInvocation`, `Stop`
- **Grouped events (with `matcher` regex):** `PreToolUse`, `PostToolUse` (e.g., `"matcher": "run_command"`, `"*"`, or `"browser_.*"`)
- **Handler fields:** `type` (`"command"`), `command` (runs from the `hooks.json` directory via `sh -c` / `cmd /c`), `timeout` (default `30`s), and `"enabled": false` to disable a hook.
- **I/O Contract:** Context is passed as **camelCase** JSON on `stdin` (e.g., `conversationId`, `stepIdx`), and results are returned as JSON on `stdout`. Plugins also receive `PLUGIN_ROOT` and `PLUGIN_DATA`.

---

## 3. Copy-Paste Template (`.agents/hooks.json`)

```json
{
  "lint-checker": {
    "PostToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          { "type": "command", "command": "./scripts/lint.sh", "timeout": 10 }
        ]
      }
    ]
  }
}
```

---

- **Previous:** [`05-mcp-and-sidecars/README.md`](../05-mcp-and-sidecars/README.md)
- **Index:** [`INDEX.md`](../INDEX.md)
- **Next:** [`07-plugins/README.md`](../07-plugins/README.md)
