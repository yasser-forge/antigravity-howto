# Module 02: Rules & Memory (`GEMINI.md` & `AGENTS.md`)

> **Goal:** Guide **Google Antigravity**'s coding standards, tool commands, and safety constraints automatically using hierarchical rule files without repeating yourself.

---

## 1. Hierarchical Discovery & Context Budget

```mermaid
flowchart TD
    CWD["Current Working Directory (CWD)"] --> Walk["Walk up to repository root (.git)"]
    Walk --> DirRules["GEMINI.md / AGENTS.md / .agents/rules/*.md"]
    DirRules --> Declared["Declared configs (skills.json / plugins.json)"]
    Declared --> Global["Global discovery (~/.gemini/config/)"]
    Global --> Builtin["Built-in customizations"]
    Builtin --> Dedup["Deduplicate by resolved file path"]
    Dedup --> Budget{"Over 20,000-token rules budget?"}
    Budget -- "No" --> Inline["Inline full text in context"]
    Budget -- "Yes" --> Pointer["Demote excess rules to on-demand file pointers"]
```

---

## 2. How Rules Work

- **Directory-Based Rules (`GEMINI.md` / `AGENTS.md`):** Placed in any directory; the agent walks up from `CWD` to the repository root. Standalone `GEMINI.md` / `AGENTS.md` files do **not** support frontmatter and are always active for their directory scope.
- **Scoped `.agents/rules/*.md`:** Shared via Git under `.agents/`. Supports `always_on` or `model_decision` triggers.
- **Global Rules (`~/.gemini/config/`):** Applied across all workspaces on your machine.
- **Includes & Limits:**
  - Expand external files with `@[label](path)`.
  - Each rule file is capped at **`24 KB` (`24,000` bytes)** after expanding includes.
  - Always-on and global rules share a **`20,000`-token** budget (`defaultRulesBudget`); over-budget rules become file pointers read on demand.

---

## 3. Copy-Paste Templates

### `GEMINI.md` (Project Root)
```markdown
# Project Rules
- Stack: Python 3.12+, FastAPI, Pydantic v2.
- Use `uv` for dependencies and `pytest -q` for tests.
- Never modify already-published `migrations/`; always create a new migration.
```

### `.agents/rules/security.md`
```markdown
---
description: "Security guidelines for auth, secrets, and environment variables"
trigger: model_decision
---
- Never hardcode API keys or secrets in source code or logs.
- Verify `.env` is listed in `.gitignore`.
```

---

- **Previous:** [`01-slash-commands/README.md`](../01-slash-commands/README.md)
- **Index:** [`INDEX.md`](../INDEX.md)
- **Next:** [`03-skills/README.md`](../03-skills/README.md)
