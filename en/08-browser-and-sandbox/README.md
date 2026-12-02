# Module 08: Browser, Sandbox & Permissions

> **Goal:** Run **Google Antigravity** safely with `Terminal Sandbox`, granular permission policies, the `browser` subagent, and isolated `Artifacts`.

---

## 1. Security & Execution Layers

```mermaid
flowchart TD
    Req["Agent Action"] --> Type{"Action Type"}
    Type -- "Terminal / Files" --> Policy["Tool Execution Policy (always-proceed | request-review | strict | proceed-in-sandbox)"]
    Policy --> Scope["Project Overrides > Global Settings"]
    Type -- "Live Web UI" --> Browser["browser subagent (browser_sandbox)"]
    Browser --> HostCheck["Verified via BROWSER_HOST_FACTS + Browser Allowlist"]
    Type -- "Reports / Temp" --> Artifacts["Artifact Directory / scratch/"]
```

---

## 2. Core Controls

- **Execution Policies:** `always-proceed`, `request-review`, `strict`, and `proceed-in-sandbox` (runs terminal commands inside a restricted **Terminal Sandbox**).
- **Access & Allowlists:** `Non-Workspace File Access` (`allow`/`ask`/`deny`), `Internet Access Policy` (`allow`/`ask`/`deny`), `Command Allowlist/Denylist`, and `Browser Allowlist`. Project-level settings override global defaults.
- **`browser` Subagent (`/browser`):** Operates in `browser_sandbox` (`uploads/` and `references/`), verified by host-injected `BROWSER_HOST_FACTS`, and pauses for user login, payment (`PAYMENT_REQUIRED`), or `CAPTCHA` without bypassing them.
- **`Artifacts` & `scratch/`:** Stored under `<appDataDir>\brain\<conversation-id>` to keep your repository clean.

---

- **Previous:** [`07-plugins/README.md`](../07-plugins/README.md)
- **Index:** [`INDEX.md`](../INDEX.md)
- **Next:** [`09-workflows-and-automation/README.md`](../09-workflows-and-automation/README.md)
