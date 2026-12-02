# Module 04: Subagents & Swarms

> **Goal:** Delegate independent tasks to specialized **Subagents** or coordinate parallel teams on a shared message board using `/swarm` and `/teamwork`.

---

## 1. Subagent vs. Swarm

```mermaid
flowchart TD
    Main["Coordinator Agent"] --> Choice{"Task Scope"}
    Choice -- "Single independent task" --> Sub["invoke_subagent / define_subagent"]
    Sub --> Builtin["Built-ins: research | browser | image-generator | self"]
    Builtin --> Reply["Reactive Wakeup on completion"]
    Choice -- "Parallel multi-role project" --> Swarm["/swarm or /teamwork"]
    Swarm --> Board["Shared message board + workspaces (inherit / share / branch)"]
```

---

## 2. Core Mechanics

- **Built-in Subagents:**
  - `research`: Read-only sandbox for broad codebase exploration without cluttering the parent context.
  - `browser`: Built-in webview browser agent (defaults to `flash` model) for live web UIs.
  - `image-generator`: Generates or edits images and returns saved paths.
  - `self`: Inherits the parent agent's full config in a separate context.
- **Custom Subagents:** `define_subagent` creates a reusable type with `SystemPrompt`, `EnableWriteTools`, `EnableMCPTools`, and `EnableSubagentTools`.
- **Workspace Modes:** `inherit` (readers/verifiers), `share` (shared repo working copy for parallel authors), `branch` (isolated clone).
- **Swarm Actions (`/swarm`):** `title`, `add` (supports `n`, `tasks`, `fork`), `status` (`working`, `waiting`, `stopped`, `killed`), `model`, `models`, and `kill` (land work before killing).
- **Reactive Wakeup:** Never poll subagents in a loop; the system wakes you automatically when a message arrives.

---

- **Previous:** [`03-skills/README.md`](../03-skills/README.md)
- **Index:** [`INDEX.md`](../INDEX.md)
- **Next:** [`05-mcp-and-sidecars/README.md`](../05-mcp-and-sidecars/README.md)
