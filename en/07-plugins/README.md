# Module 07: Plugins & Marketplace

> **Goal:** Package **Skills**, **Rules**, **Hooks**, and **MCP Server Configurations** into a single namespaced bundle (`plugin.json`), and manage Marketplace accounts.

---

## 1. Plugin Structure & Activation

```mermaid
flowchart TD
    Root["plugins/my-plugin/"] --> Manifest["plugin.json"]
    Root --> Skills["skills/<name>/SKILL.md"]
    Root --> Rules["rules/AGENTS.md"]
    Root --> Hooks["hooks.json (at plugin root)"]
    Root --> MCP["mcp_config.json"]
    Manifest --> State{"config.json > plugins"}
    State -- "enabled: true" --> Active["Loads all bundled components"]
    State -- "enabled: false" --> Off["Listed but components unloaded"]
```

---

## 2. Key Mechanics

- **Directory Layout:** `.agents/plugins/<name>/` or `~/.gemini/config/plugins/<name>/`. Native plugins **must** place `hooks.json` directly at the plugin root and consolidate rules in `rules/AGENTS.md`.
- **Enabling / Disabling:** Controlled via UI Settings, `/plugin`, or `agy plugin enable <name>` / `agy plugin disable <name>` (persisted in `config.json` under `plugins.<dir>.enabled`).
- **Multi-Account CLI (`AGY_ACCOUNT`):** When multiple accounts are connected for a plugin, select one with `AGY_ACCOUNT=<account_name> <command>`.

---

## 3. Copy-Paste Template (`plugin.json`)

```json
{
  "name": "team-developer-kit",
  "author": { "name": "Engineering Team" }
}
```

---

- **Previous:** [`06-hooks/README.md`](../06-hooks/README.md)
- **Index:** [`INDEX.md`](../INDEX.md)
- **Next:** [`08-browser-and-sandbox/README.md`](../08-browser-and-sandbox/README.md)
