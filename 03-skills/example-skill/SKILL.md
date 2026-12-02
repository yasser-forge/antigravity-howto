---
name: release-checklist
description: >-
  Use this skill when the user asks to prepare a release, verify build
  readiness, or run pre-release checks before tagging a version.
---

# Release Checklist

اتبع هذه الخطوات بالترتيب عند تجهيز أي إصدار جديد:

## الخطوات
1. تحقق من نظافة المستودع عبر `git status -s`.
2. شغّل الاختبارات ومحلل الكود الخاص بالمشروع وتأكد من نجاحها دون أخطاء.
3. تحقق من تحديث رقم الإصدار وسجل التغييرات (`CHANGELOG.md`) إن وُجد.
4. اعرض تقريراً مختصراً بنتيجة كل خطوة قبل إنشاء أي Tag أو Release.
