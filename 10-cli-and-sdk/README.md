# الوحدة 10: الواجهات، `agy` CLI و`Python SDK`

> **الهدف العملي:** اختيار الواجهة الأنسب لكل مهمة في منظومة **Google Antigravity** (تطبيق سطح المكتب `Antigravity 2.0`، بيئة التطوير `Antigravity IDE`، الطرفية `agy CLI`، أو البرمجة المباشرة عبر `google-antigravity` Python SDK).

---

## 1. نظرة عامة: أربع واجهات لمنصة واحدة

تعتمد جميع واجهات Antigravity على نفس المحرك وقدرات التخصيص (`.agents/`، القواعد، المهارات، وخوادم MCP)، مع اختلاف تجربة الاستخدام حسب نوع العمل:

```mermaid
flowchart TD
    Core["محرك Antigravity والتخصيصات (.agents/)"] --> App["Antigravity 2.0 (تطبيق سطح المكتب المستقل)"]
    Core --> IDE["Antigravity IDE (محرر مبني على VS Code)"]
    Core --> CLI["agy CLI (واجهة الطرفية السريعة)"]
    Core --> SDK["Python SDK (pip install google-antigravity)"]
```

---

## 2. الواجهات الأربع بالتفصيل

### أ. تطبيق سطح المكتب `Antigravity 2.0`
تطبيق Electron مستقل لإطلاق ومراقبة الوكلاء والمهام المجدولة بشكل متوازٍ خارج المحرر:
- **الشريط الجانبي الأيسر:** المحادثات الجديدة، المشاريع، المهام المجدولة (`Scheduled Tasks`)، المهارات والتخصيصات، والإعدادات.
- **مساحة المحادثة (`Chat Canvas`):** تدعم أوامر `/`، إشارات `@`، ورفع الصور والملفات بالسحب والإفلات.
- **اللوحة المساعدة (`Auxiliary Pane`):** تعرض الوكلاء الفرعيين، المهام الخلفية، `Artifacts`، الملفات المعدّلة، والطرفيات.

### ب. بيئة التطوير `Antigravity IDE`
محرر كود متكامل مبني على VS Code بثلاثة أنماط تفاعل مع الذكاء الاصطناعي:
1. **النمط التلقائي (`Antigravity Tab`):** إكمال ذكي (`Autocomplete` و`Supercomplete`)، قفز بالمؤشر (`Tab to Jump`)، واستيراد تلقائي للحزم (`Tab to Import`).
2. **الأمر الموضعي (`Inline Command`):** عبر `Ctrl+I` (أو `Cmd+I` على macOS) لتعديل كتلة كود محددة أو توليد كود عند المؤشر.
3. **الوضع التعاوني (`Sidebar Chat & Agent Mode`):** محادثة جانبية كاملة + `Code Lenses` فوق الدوال + مؤشرات الفروقات المرئية (`Visual Diff Overlays`) والإصلاح التلقائي للأخطاء (`Diagnostic Auto-Fix`).

### ج. واجهة الطرفية `agy` CLI
واجهة خفيفة وسريعة من سطر الأوامر:
- **التشغيل:** اكتب `agy` في الطرفية (و`agy --help` لعرض جميع الأعلام والأوامر الفرعية).
- **أوامر الجلسة:** `/help` لعرض الأوامر المتاحة، و`/exit` أو `/quit` (أو `Ctrl+D` مرتين) للخروج.
- **ملف الإعدادات:** `~/.gemini/antigravity-cli/settings.json`.

### د. حزمة بايثون `Antigravity Python SDK`
تتيح لك تشغيل الوكلاء وتنسيقهم برمجياً داخل سكربتاتك واختباراتك الآلية (`google-antigravity/antigravity-sdk-python`):
- **التثبيت:** `pip install google-antigravity` *(يُثبّت معه الملف التنفيذي المترجم الخاص بنظامك)*.
- **الوضع الافتراضي الآمن:** يعمل الوكيل بوضع القراءة فقط (`read-only`) افتراضياً؛ ولتمكين أدوات الكتابة والتنفيذ مرّر `capabilities=CapabilitiesConfig()`.

---

## 3. قوالب جاهزة للنسخ واللصق

### قالب 1: تشغيل وكيل عبر `Python SDK` مع بث الاستجابة والأفكار
```python
import asyncio
import sys
from google.antigravity import Agent, LocalAgentConfig, CapabilitiesConfig

async def main():
    config = LocalAgentConfig(
        system_instructions="أنت مساعد خبير في استكشاف قواعد الشفرة البرمجية.",
        capabilities=CapabilitiesConfig(),  # لتفعيل أدوات التعديل والتنفيذ
    )

    async with Agent(config) as agent:
        response = await agent.chat("اكتب سكربت بايثون قصير لعرض ملفات المجلد الحالي.")

        async for token in response:
            sys.stdout.write(token)
            sys.stdout.flush()
        print()

if __name__ == "__main__":
    asyncio.run(main())
```

### قالب 2: متابعة تفكير الوكيل واستدعاءات الأدوات برمجياً
```python
async for thought in response.thoughts:
    print(f"[Thinking] {thought}")

async for call in response.tool_calls:
    print(f"[Tool] {call.name} -> {call.args}")
```

---

## 4. أفضل الممارسات والأخطاء الشائعة

- **اختر الواجهة المناسبة:** استخدم `Antigravity IDE` أثناء كتابة الكود الفعلي، و`Antigravity 2.0` لإدارة عدة مشاريع وأسراب ومهام مجدولة، و`agy CLI` للتدفقات السريعة داخل الطرفية.
- **ثبّت الـ SDK عبر `pip` دائماً:** لأن الحزم المنشورة على PyPI تتضمن الملف التنفيذي اللازم لعملية التشغيل المحلية.
- **لا تمنح `CapabilitiesConfig()` إلا عند الحاجة:** في المهام التحليلية البحتة عبر الـ SDK، أبقِ الوكيل في وضع القراءة فقط الافتراضي.

---

## 5. تمرين سريع والخطوة التالية

**تمرين عملي (3 دقائق):**
1. شغّل `agy --help` في الطرفية وتعرّف على الأوامر الفرعية المتوفرة على جهازك.
2. إذا كنت تستخدم `Antigravity IDE`، جرّب تحديد دالة والضغط على `Ctrl+I` (أو `Cmd+I`) لطلب إضافة توثيق مختصر لها.

---

- **الوحدة السابقة:** [`09-workflows-and-automation/README.md`](../09-workflows-and-automation/README.md) — مسارات العمل والأتمتة
- **العودة إلى الفهرس:** [`INDEX.md`](../INDEX.md)
- **المصدر الرئيسي:** [`README.md`](../README.md)
