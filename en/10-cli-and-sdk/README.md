# Module 10: Surfaces, `agy` CLI & `Python SDK`

> **Goal:** Choose the right surface for each workflow across **Antigravity 2.0**, **Antigravity IDE**, **`agy` CLI**, and the **`google-antigravity` Python SDK**.

---

## 1. Four Surfaces, One Engine

```mermaid
flowchart TD
    Core["Antigravity Engine & .agents/ Customizations"] --> App["Antigravity 2.0 (Desktop App)"]
    Core --> IDE["Antigravity IDE (VS Code-based)"]
    Core --> CLI["agy CLI (Terminal TUI)"]
    Core --> SDK["Python SDK (pip install google-antigravity)"]
```

---

## 2. Surfaces Overview

- **Antigravity 2.0:** Standalone Electron desktop app with Left-hand Sidebar (Projects, Scheduled Tasks, Skills & Customizations, Settings), Chat Canvas (`/`, `@`, media uploads), and Auxiliary Pane.
- **Antigravity IDE:** AI-first IDE with **Antigravity Tab** (`Autocomplete`, `Supercomplete`, `Tab to Jump`, `Tab to Import`), **Inline Command** (`Ctrl+I` / `Cmd+I`), **Sidebar Chat & Agent Mode**, `Code Lenses`, and `Visual Diff Overlays`.
- **`agy` CLI:** Launch with `agy`, see flags via `agy --help`, run `/help` or `/exit` / `/quit` (`Ctrl+D` twice) inside TUI; configured via `~/.gemini/antigravity-cli/settings.json`.
- **Python SDK (`google-antigravity`):** Install via `pip install google-antigravity`. Defaults to read-only; pass `capabilities=CapabilitiesConfig()` to enable write/exec tools.

---

## 3. Copy-Paste Template (`Python SDK`)

```python
import asyncio
import sys
from google.antigravity import Agent, LocalAgentConfig, CapabilitiesConfig

async def main():
    config = LocalAgentConfig(
        system_instructions="You are an expert assistant for codebase navigation.",
        capabilities=CapabilitiesConfig(),
    )
    async with Agent(config) as agent:
        response = await agent.chat("Write a short python script to list files.")
        async for token in response:
            sys.stdout.write(token)
            sys.stdout.flush()
        print()

if __name__ == "__main__":
    asyncio.run(main())
```

---

- **Previous:** [`09-workflows-and-automation/README.md`](../09-workflows-and-automation/README.md)
- **Index:** [`INDEX.md`](../INDEX.md)
- **Home:** [`README.md`](../README.md)
