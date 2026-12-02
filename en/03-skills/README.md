# Module 03: Skills (`SKILL.md`) & Progressive Disclosure

> **Goal:** Package specialized multi-step procedures and runbooks into modular `SKILL.md` directories that load **only when relevant**.

---

## 1. Progressive Disclosure Flow

```mermaid
flowchart LR
    Start["Session Start"] --> Meta["Inject only name + description into context"]
    Meta --> Match{"Matches user request?"}
    Match -- "No" --> Skip["SKILL.md stays unloaded (zero token waste)"]
    Match -- "Yes" --> ReadSkill["Read full SKILL.md"]
    ReadSkill --> NeedRef{"Needs scripts or extra docs?"}
    NeedRef -- "Yes" --> LoadExtra["Read references/ or run scripts/"]
    NeedRef -- "No" --> Exec["Execute & verify"]
```

---

## 2. Directory Structure & Required Fields

Store skills in `.agents/skills/<skill_name>/` (project) or `~/.gemini/config/skills/` (global):

```text
.agents/skills/<skill_name>/
├── SKILL.md          # Required: instructions + YAML frontmatter
├── scripts/          # Optional: executable helper scripts
├── examples/         # Optional: reference implementations
├── resources/        # Optional: templates or assets
└── references/       # Optional: detailed documentation
```

- **`name`** (required): Lowercase, hyphenated identifier (e.g., `release-checklist`).
- **`description`** (required): The primary agent reads this to decide when to activate the skill. State **what** it does and **when** to use it.

---

## 3. Copy-Paste Template (`SKILL.md`)

```markdown
---
name: release-checklist
description: >-
  Use this skill when the user asks to prepare a release, verify build
  readiness, or run pre-release checks before tagging a version.
---

# Release Checklist

1. Verify a clean working tree with `git status -s`.
2. Run the project's test suite and linter.
3. Confirm `CHANGELOG.md` and version numbers are updated.
4. Report check results before creating a tag.
```

---

- **Previous:** [`02-rules-and-memory/README.md`](../02-rules-and-memory/README.md)
- **Index:** [`INDEX.md`](../INDEX.md)
- **Next:** [`04-subagents-and-swarms/README.md`](../04-subagents-and-swarms/README.md)
