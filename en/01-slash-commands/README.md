# Module 01: Slash Commands (`/`) & `@` Mentions

> **Goal:** Master the `/` shortcuts that transform **Google Antigravity** from a plain chat into specialized workflows (planning, long-horizon execution, agent swarms, scheduling, and web browsing), plus `@` mentions for instant context attachment.

---

## 1. Decision Flowchart

```mermaid
flowchart TD
    Start["New Task"] --> Q1{"Complex or ambiguous?"}
    Q1 -- "Yes" --> Plan["/plan or /grill-me"]
    Q1 -- "No" --> Q2{"Needs multiple agents?"}
    Q2 -- "Yes" --> Team["/teamwork or /swarm"]
    Q2 -- "No" --> Q3{"Long-running or recurring?"}
    Q3 -- "Long-running" --> Goal["/goal or /boost"]
    Q3 -- "Scheduled" --> Sched["/schedule or /automation"]
    Q3 -- "Web UI" --> Brow["/browser"]
    Q3 -- "Direct task" --> Direct["Ask directly + @ mentions"]
```

---

## 2. Core Commands

| Command | Purpose | When to Use |
| :--- | :--- | :--- |
| `/plan` | Build a step-by-step plan before editing | Before major features or refactors |
| `/grill-me` | Interactive interview to resolve design choices | When requirements have open trade-offs |
| `/goal` | Extra-thorough persistence until verified done | Long-running or overnight tasks |
| `/boost` | Deep thinking + multi-angle planning + strict verification | Complex architectural or research tasks |
| `/teamwork` | Autonomous team of agents collaborating | Large multi-part projects |
| `/swarm` | Coordinate workers on a shared message board | Parallel sharded work with clear roles |
| `/schedule` | One-time timer or recurring cron job | Periodic checks or delayed reminders |
| `/automation` | Interactive guide to design background automations | Daily/weekly recurring workflows |
| `/browser` | Delegate live web interaction to the browser agent | Testing web UIs or interacting with web apps |
| `/learn` | Persist a correction or complex fix | After resolving a recurring mistake |
| `/compact` | Summarize conversation and free context window | When long sessions slow down |
| `/plugin` | Manage or create plugins | Installing or bundling extensions |

### CLI Session Commands (`agy`)
Inside the `agy` terminal TUI: `/help` lists available slash commands, and `/exit`, `/quit`, or `Ctrl+D` twice exits. Run `agy --help` from your shell for CLI flags and subcommands.

### `@` Mentions
Type `@` in the chat canvas to attach files/folders (`@src/app.py`), previous conversations (`@conversation:"Title"`), terminal sessions, rules, or MCP tools directly.

---

## 3. Copy-Paste Templates

```text
/grill-me We need to add RBAC permissions to the dashboard. Interview me on ambiguities first, then propose a plan.
```

```text
/goal Review all unit tests in @tests/ and fix failures until 100% pass without skipping any test.
```

---

## 4. Best Practices
- Start large tasks with `/plan` or `/grill-me` before editing code.
- Use `/compact` at phase boundaries to keep the context sharp.
- Attach files with `@` rather than describing paths in prose.

---

- **Index:** [`INDEX.md`](../INDEX.md)
- **Next:** [`02-rules-and-memory/README.md`](../02-rules-and-memory/README.md)
