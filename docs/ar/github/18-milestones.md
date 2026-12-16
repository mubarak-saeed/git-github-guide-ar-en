# الدرس 18: Milestones

[English version](../../en/github/18-milestones.md)

## ما هو؟

الـ**Milestone** يجمّع Issues وPull Requests في Repository نحو هدف مشترك، عادة Release أو موعد نهائي، مثل `v1.0` أو `Q3 launch`. لكل Milestone عنوان، ووصف وتاريخ استحقاق اختياريان، وشريط تقدم يعرض نسبة عناصره المغلقة. الـMilestones تعيش داخل Repository واحد.

## لماذا تحتاجه؟

- تجيب "هل نحن جاهزون للإصدار؟" برقم بدل تخمين.
- تحدّد نطاق Release: ما يجب إنجازه الآن مقابل ما يستطيع الانتظار للإصدار التالي.
- التصفية حسب Milestone تركّز الفرز (Triage) على العمل الذي يحظر الهدف.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح تبويب **Issues** في الـRepository واضغط **Milestones**، ثم **New milestone**.
2. سمّه باسم الهدف، مثل `v1.0.0`، وأضف وصفًا لهدف الـRelease، واضبط تاريخ استحقاق.
3. كلّف Issues وPull Requests بالـMilestone من شريطها الجانبي، أو جماعيًا من قائمة الـIssues.
4. شاهد شريط التقدم كلما أُغلقت العناصر؛ صفِّ قائمة الـIssues حسب الـMilestone لترى ما يتبقى.
5. عندما ينتهي كل شيء، أغلق الـMilestone وانشر الـRelease المطابق (الدرس 8).

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Create an issue already assigned to a milestone (GitHub CLI)
gh issue create --title "Finalize onboarding flow" --milestone "v1.0.0"

# List open items in a milestone
gh issue list --milestone "v1.0.0" --state open
gh pr list --search "milestone:v1.0.0"
```

عمليات بحث Issues مفيدة:

```text
is:open milestone:"v1.0.0"
is:open milestone:"v1.0.0" label:bug
is:open no:milestone
```

## جرّبه على GitHub (Try it on GitHub)

شاهد كيف يُجمَّع عمل هذا الدليل في Milestones: [Milestones](https://github.com/mubarak-saeed/git-github-guide-ar-en/milestones).

## أخطاء شائعة (Common Mistakes)

- **Milestones بلا تاريخ استحقاق أو هدف:** دون هدف تصبح حاويات غامضة لا يثق بها أحد.
- **تكليف كل شيء بالـMilestone التالي:** إذا كان كله يجب أن يُشحن، لا شيء له أولوية؛ كن انتقائيًا.
- **عدم إغلاق Milestones منتهية أبدًا:** Milestones مفتوحة قديمة تخفي الهدف الحالي.
- **استخدام Milestones كـLabels:** الـMilestones لمجموعات مرتبطة بوقت أو Release؛ استخدم Labels (الدرس 19) لفئات مثل `bug` أو `docs`.
- **توقّع Milestones عبر Repositories:** إنها لكل Repository؛ استخدم Projects (الدرس 17) للتخطيط عبر Repositories.

## تمرين (Exercise)

1. في Repository للتمرين، أنشئ Milestone باسم `v0.1.0` بتاريخ استحقاق بعد أسبوعين.
2. كلّف ثلاثة Issues به، ثم أغلق واحدًا وافحص نسبة التقدم.
3. صفِّ قائمة الـIssues إلى العناصر المفتوحة في الـMilestone وتأكد أن العمل المتبقي فقط يظهر.

## المصادر الرسمية (Official References)

- [GitHub Docs: About milestones](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones)
- [GitHub Docs: Creating and editing milestones for issues and pull requests](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/creating-and-editing-milestones-for-issues-and-pull-requests)

---

[⬅ السابق: Projects](17-projects.md) · [الفهرس](README.md) · [التالي: Labels ➡](19-labels.md)
