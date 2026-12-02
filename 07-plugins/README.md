# الوحدة 07: الإضافات (`Plugins`) ومتجر الإضافات

> **الهدف العملي:** حزم المهارات والقواعد والخطافات وخوادم MCP معاً في وحدة واحدة قابلة للتوزيع والتفعيل والتعطيل (`plugin.json`)، مع إدارة الحسابات المتعددة ومتجر الإضافات.

---

## 1. نظرة عامة: متى تبني `Plugin`؟

عندما تتطور تخصيصات فريقك وتصبح مكونة من عدة مهارات وقواعد وخادم MCP وخطافات مرتبطة ببعضها، فإن **الإضافة (`Plugin`)** تجمعها في حزمة معزولة بمساحة أسماء (`Namespaced`) يسهل مشاركتها أو إيقافها بضغطة زر.

---

## 2. مخطط بنية الإضافة ودورة التفعيل

```mermaid
flowchart TD
    Root["plugins/my-plugin/"] --> Manifest["plugin.json (البيان التعريفي)"]
    Root --> Skills["skills/<name>/SKILL.md"]
    Root --> Rules["rules/AGENTS.md"]
    Root --> Hooks["hooks.json (في جذر الإضافة مباشرة)"]
    Root --> MCP["mcp_config.json"]
    Manifest --> State{"config.json > plugins"}
    State -- "enabled: true" --> Active["تحميل المهارات والقواعد والخطافات وMCP"]
    State -- "enabled: false" --> Off["تظهر في القائمة دون تحميل مكوناتها"]
```

---

## 3. المفاهيم والآلية (كيف يعمل داخلياً)

### أ. هيكل مجلد الإضافة
توضع الإضافات داخل `.agents/plugins/` في المشروع أو `~/.gemini/config/plugins/` عالمياً (أو تُسجّل عبر `plugins.json`):

```text
plugins/<plugin_name>/
├── plugin.json       # إجباري: البيان التعريفي للإضافة
├── mcp_config.json   # اختياري: خوادم MCP المرفقة
├── hooks.json        # اختياري: خطافات دورة الحياة (يجب أن يكون في الجذر)
├── rules/            # اختياري: قواعد الإضافة (يُوصى بـ rules/AGENTS.md)
│   └── AGENTS.md
└── skills/           # اختياري: مهارات الإضافة
    └── <skill_name>/
        └── SKILL.md
```

### ب. التفعيل والتعطيل (`Enabling / Disabling`)
- معظم الإضافات المكتشفة تكون **مفعّلة افتراضياً**، ما لم تحدد `"disabled": true` داخل `plugin.json`.
- تُحفظ تفضيلاتك في ملف `config.json` تحت مفتاح `plugins` باسم مجلد الإضافة (مثلاً `"my-plugin": { "enabled": false }`).
- أولوية `config.json` أعلى دائماً من `plugin.json`، وتبقى محفوظة حتى بعد تحديث الإضافة أو إعادة تثبيتها.
- يمكنك التحكم بها عبر واجهة الإعدادات، أو أمر `/plugin`، أو عبر الطرفية: `agy plugin enable <name>` و`agy plugin disable <name>` و`agy plugin install`.

### ج. المتجر وتعدد الحسابات (`Marketplace & AGY_ACCOUNT`)
- يدعم Antigravity البحث في متجر الإضافات (`Agent Marketplace`) وتثبيت إضافات جاهزة (مثل Gmail وFigma وCloudflare وContext7).
- عند ربط أكثر من حساب لنفس الإضافة (مثل حساب عمل وحساب شخصي)، يمكنك اختيار الحساب لأوامر CLI عبر المتغير:
  `AGY_ACCOUNT=<account_name> <command>`

---

## 4. قوالب جاهزة للنسخ واللصق

### قالب 1: `plugin.json` أساسي
```json
{
  "name": "team-developer-kit",
  "author": {
    "name": "Engineering Team",
    "url": "https://github.com/your-org/team-developer-kit"
  },
  "repository": "https://github.com/your-org/team-developer-kit"
}
```

### قالب 2: تعطيل إضافة في `config.json`
```json
{
  "plugins": {
    "team-developer-kit": {
      "enabled": false
    }
  }
}
```

---

## 5. أفضل الممارسات والأخطاء الشائعة

- **ضع `hooks.json` في جذر الإضافة مباشرة:** الإضافات الأصلية (`Native Plugins`) لا تقرأ `hooks/hooks.json` بل تبحث عن `hooks.json` في جذر مجلد الإضافة.
- **اجمع قواعد الإضافة في `rules/AGENTS.md`:** هذا أفضل من تشتيتها في ملفات قواعد متعددة.
- **استفد من `PLUGIN_ROOT` و`PLUGIN_DATA`:** داخل `hooks.json` وخوادم MCP المرفقة، استخدم هذه المتغيرات للوصول لمجلد الإضافة ومجلد بياناتها الدائمة.

---

## 6. تمرين سريع والخطوة التالية

**تمرين عملي (3 دقائق):**
1. اكتب `/plugin` أو اطلب من الوكيل البحث في المتجر عن إضافة تهم عملك.
2. أنشئ مجلداً تجريبياً `.agents/plugins/hello-kit/` يحتوي على `plugin.json` و`rules/AGENTS.md` واختبر تفعيله.

---

- **الوحدة السابقة:** [`06-hooks/README.md`](../06-hooks/README.md) — الخطافات (`hooks.json`)
- **العودة إلى الفهرس:** [`INDEX.md`](../INDEX.md)
- **الوحدة التالية:** [`08-browser-and-sandbox/README.md`](../08-browser-and-sandbox/README.md) — المتصفح والبيئة المعزولة (`Sandbox`)
