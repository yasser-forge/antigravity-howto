# Module 09: Workflows (`run_workflow`) & Automation

> **Goal:** Orchestrate many agents programmatically in Python using `run_workflow`, and schedule recurring or delayed tasks via `schedule` and `/automation`.

---

## 1. `run_workflow` Execution Flow

```mermaid
flowchart LR
    Script["Python Script (run_workflow)"] --> P1["phase('Analysis')"]
    P1 --> Par["parallel(items, fn)"]
    Par --> Agg["Aggregate JSON Schema Results"]
    Agg --> P2["phase('Fixes')"]
    P2 --> Pipe["pipeline(fixes, fn)"]
```

---

## 2. Primitives & Scheduling

- **Python Primitives (`3.8+`):** `phase(name)`, `log(*args)`, `agent(prompt, schema, role, type_name, workspace, model)`, `parallel(items, fn)`, and `pipeline(items, fn)`. Every awaited `agent()` returns a JSON-Schema-validated result via its `finish` tool.
- **`schedule` & `/automation`:**
  - **One-shot timer:** `DurationSeconds` with optional `TimerCondition` (`'never'`, `'any'`, or sender ID).
  - **Recurring cron:** 5-field `CronExpression` with `IsDaemon`, `ExactTiming`, and `MaxIterations`, managed via `manage_task`.

---

## 3. Copy-Paste Template (`run_workflow` Python)

```python
phase("Parallel Review")
files = args.get("files", ["src/auth.py", "src/api.py"])

async def review_file(path):
    return await agent(
        prompt=f"Review {path} and list potential bugs concisely.",
        schema={"type": "array", "items": {"type": "string"}},
        role=f"Reviewer: {path}",
        model="flash",
    )

results = await parallel(files, review_file)
for path, issues in zip(files, results):
    log(f"{path}: {len(issues)} findings")
```

---

- **Previous:** [`08-browser-and-sandbox/README.md`](../08-browser-and-sandbox/README.md)
- **Index:** [`INDEX.md`](../INDEX.md)
- **Next:** [`10-cli-and-sdk/README.md`](../10-cli-and-sdk/README.md)
