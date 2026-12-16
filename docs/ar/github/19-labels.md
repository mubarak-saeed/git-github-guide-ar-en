# الدرس 19: Labels

[English version](../../en/github/19-labels.md)

## ما هو؟

**Labels** ملصقات ملوّنة تُطبَّق على Issues وPull Requests لتصنيفها: `bug`، `enhancement`، `documentation`، `good first issue`، `priority: high`، وهكذا. لكل Label اسم ولون ووصف اختياري. الـLabels تشغّل التصفية والبحث، وتستطيع قيادة أتمتة — مثل Workflow يتفاعل عندما يُضاف Label `needs-triage`.

## لماذا تحتاجه؟

- يصبح الفرز (Triage) سريعًا: صفِّ قائمة الـIssues إلى أخطاء أو أسئلة أو مهام مناسبة للمبتدئين فورًا.
- يستطيع المساهمون إيجاد عمل مناسب، خاصة عبر `good first issue` و`help wanted`.
- Labels متسقة تجعل صحة المشروع قابلة للقياس: كم خطأ مفتوحًا، وكم دين توثيق.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح تبويب **Issues** في الـRepository واضغط **Labels** لترى المجموعة الافتراضية التي ينشئها GitHub.
2. اضغط **New label**، وأعطه اسمًا مثل `priority: high`، واختر لونًا، وأضف وصفًا قصيرًا يشرح متى يُستخدم.
3. طبّق Labels على Issues وPull Requests من شريطها الجانبي، أو جماعيًا من عرض القائمة.
4. صفِّ قائمة الـIssues بـLabel واحد أو أكثر للتركيز على فئة.
5. راجع قائمة الـLabels دوريًا: ادمج المكررة، واحذف غير المستخدمة، وأبقِ التسمية متسقة.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Create and apply labels with the GitHub CLI
gh label create "priority: high" --color "d73a4a" --description "Needs attention soon"
gh issue edit 42 --add-label "bug,priority: high"
gh issue list --label bug --state open
gh label list
```

مخطط Labels صغير ومنضبط قد يبدو هكذا:

| المجموعة | أمثلة |
|---|---|
| Type | `bug`، `enhancement`، `documentation`، `question` |
| Priority | `priority: high`، `priority: low` |
| Status | `needs-triage`، `blocked`، `in-progress` |
| Community | `good first issue`، `help wanted` |

## جرّبه على GitHub (Try it on GitHub)

تصفح الـLabels المستخدمة لتنظيم عمل هذا الدليل: [Labels](https://github.com/mubarak-saeed/git-github-guide-ar-en/labels).

## أخطاء شائعة (Common Mistakes)

- **Labels كثيرة جدًا:** خمسون Label شبه مكررة تضمن ألا يطبّقها أحد باتساق.
- **تسمية غير متسقة:** خلط `Bug` و`bug` و`type: bug` يفتّت التصفية؛ اختر اتفاقًا واحدًا.
- **Labels بلا أوصاف:** المساهمون الجدد لا يستطيعون تخمين متى ينطبق كل Label.
- **استخدام Labels لأهداف Release:** هذا ما الـMilestones لأجله (الدرس 18).
- **حذف Label بلا مبالاة:** الحذف يزيله من كل Issue وPull Request دفعة واحدة؛ أعد التسمية بدلًا من ذلك عندما يمكن.

## تمرين (Exercise)

1. في Repository للتمرين، راجع الـLabels الافتراضية واحذف أو أعد تسمية اثنين لن تستخدمهما.
2. أنشئ Label `priority: high` بوصف وطبّقه على Issue.
3. صفِّ قائمة الـIssues بذلك الـLabel وتأكد أن استعلام بحث الرابط يعكس المرشح.

## المصادر الرسمية (Official References)

- [GitHub Docs: Managing labels](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels)
- [GitHub Docs: About labels](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-labels)

---

[⬅ السابق: Milestones](18-milestones.md) · [الفهرس](README.md) · [التالي: Issue Forms & PR Templates ➡](20-issue-forms-and-pr-templates.md)
