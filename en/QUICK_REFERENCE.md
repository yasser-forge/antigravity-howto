# Quick Reference — Google Antigravity (`agy`)

## 1. Customization Loading Priority (Highest to Lowest)

| Priority | Scope | Path |
| :-: | :--- | :--- |
| **1** | **Workspace Project (Hierarchical)** | `GEMINI.md`, `AGENTS.md`, `.agents/rules/*.md`, `.agents/skills/*/SKILL.md` |
| **2** | **Declared Configurations** | `skills.json` and `plugins.json` in your workspace |
| **3** | **Global Discovery** | `~/.gemini/config/` |
| **4** | **Built-in Customizations** | Bundled skills and subagents |
| **5** | **Global Declared Configs** | Explicitly declared global JSON configs |

## 2. Key Configuration Files

| Type | File / Folder | Purpose |
| :--- | :--- | :--- |
| **Project Rules** | `GEMINI.md` / `AGENTS.md` | Always-on directory-scoped guidelines |
| **Flexible Rules** | `.agents/rules/*.md` | `always_on` or `model_decision` rules |
| **Skill** | `.agents/skills/<name>/SKILL.md` | On-demand multi-step runbooks |
| **Plugin** | `plugins/<name>/plugin.json` | Shareable bundle of skills, rules, hooks, and MCP |
| **Hook** | `.agents/hooks.json` | Shell commands triggered on lifecycle events |
| **MCP Server** | `mcp_config.json` | External tool and resource integrations |

## 3. Core Slash Commands

| Command | When to Use |
| :--- | :--- |
| `/plan` | Build a step-by-step plan before complex edits |
| `/grill-me` | Interactive interview to resolve design ambiguity |
| `/goal` | Long-running tasks requiring full persistence until verified |
| `/teamwork` | Large projects suited for an autonomous team of agents |
| `/swarm` | Coordinate workers on a shared message board |
| `/schedule` | Set a one-time timer or recurring cron job |
| `/browser` | Interact with live web pages via the built-in browser |
| `/learn` | Persist a correction or complex fix for future sessions |
| `/boost` | Deep thinking, multi-angle planning, and rigorous verification |
| `/compact` | Summarize conversation history to free context window |
