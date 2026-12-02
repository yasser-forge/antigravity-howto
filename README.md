# دليل Antigravity العملي (`antigravity-howto`)

> **دليل عملي تفاعلي ومنظّم لإتقان Google Antigravity (`agy`)** — من أوامر الـ Slash والقواعد والمهارات، إلى الوكلاء الفرعيين، الأسراب (`Swarms`)، بروتوكول MCP، الأتمتة، و`agy CLI` / `Python SDK`.

---

## لماذا هذا المشروع؟

**Google Antigravity** منصة تطوير تعتمد على الذكاء الاصطناعي أولاً (AI-first)، لكن قوتها الحقيقية تظهر عندما تتقن تخصيصها وتنسيق وكلائها. يقدّم هذا الدليل **10 وحدات متدرّجة** مع مخططات `Mermaid` وقوالب جاهزة للنسخ واللصق لتنتقل من الاستخدام اليومي البسيط إلى بناء فرق وكلاء ذاتية التشغيل.

---

## الوحدات التعليمية (10 وحدات)

| # | الوحدة | المسار | التركيز الأساسي |
| :-: | :--- | :--- | :--- |
| **01** | **أوامر الـ Slash** | [`01-slash-commands/`](01-slash-commands/README.md) | `/plan`, `/goal`, `/teamwork`, `/swarm`, `/schedule`, `/browser`, `/grill-me`, `/learn`, `/boost`, `/compact` |
| **02** | **القواعد والذاكرة** | [`02-rules-and-memory/`](02-rules-and-memory/README.md) | `GEMINI.md`, `AGENTS.md`, `.agents/rules/*.md`، وأولويات التحميل الهرمية |
| **03** | **المهارات (Skills)** | [`03-skills/`](03-skills/README.md) | بناء `SKILL.md`، الكشف التدريجي (`Progressive Disclosure`)، والملفات الملحقة |
| **04** | **الوكلاء الفرعيون والأسراب** | [`04-subagents-and-swarms/`](04-subagents-and-swarms/README.md) | `define_subagent`, `invoke_subagent`، الوكلاء المدمجون، ولوحة `/swarm` |
| **05** | **خوادم MCP والمرافقات** | [`05-mcp-and-sidecars/`](05-mcp-and-sidecars/README.md) | `mcp_config.json`، أدوات `Eager` و`Lazy`، و`MCP Apps` و`Sidecars` |
| **06** | **الخطافات (Hooks)** | [`06-hooks/`](06-hooks/README.md) | `hooks.json` وأحداث دورة حياة الوكيل |
| **07** | **الإضافات والمتجر (Plugins)** | [`07-plugins/`](07-plugins/README.md) | حزم `plugin.json`، الحسابات المتعددة (`AGY_ACCOUNT`)، ولوحات الواجهة |
| **08** | **المتصفح والبيئة المعزولة** | [`08-browser-and-sandbox/`](08-browser-and-sandbox/README.md) | وكيل المتصفح `browser`، `Terminal Sandbox`، الصلاحيات، والـ `Artifacts` |
| **09** | **مسارات العمل والأتمتة** | [`09-workflows-and-automation/`](09-workflows-and-automation/README.md) | تنسيق Python عبر `run_workflow`، والجدولة التلقائية (`schedule` / Cron) |
| **10** | **الواجهات، CLI وPython SDK** | [`10-cli-and-sdk/`](10-cli-and-sdk/README.md) | `agy` CLI، وAntigravity IDE / 2.0 App، و`antigravity-sdk-python` |

---

## أدلة سريعة في المستودع

- [**الفهرس الشامل (`INDEX.md`)**](INDEX.md) — خريطة تفصيلية لجميع الملفات والموضوعات.
- [**خارطة التعلم (`LEARNING-ROADMAP.md`)**](LEARNING-ROADMAP.md) — مسار مقترح حسب مستواك (مبتدئ، متقدم، قائد فريق).
- [**المرجع السريع (`QUICK_REFERENCE.md`)**](QUICK_REFERENCE.md) — ورقة غش سريعة للأوامر والمسارات والملفات.
- [**دليل الأسلوب (`STYLE_GUIDE.md`)**](STYLE_GUIDE.md) — المعايير والمصطلحات المعتمدة في المشروع.

---

## الترخيص

هذا المشروع مفتوح المصدر تحت رخصة [MIT](LICENSE).
