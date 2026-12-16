# الدرس 65: Insights

[English version](../../en/github/65-insights.md)

## ما هو؟

Insights هي منطقة Repository التي تلخّص النشاط والصحة: **Pulse** (أحدث Pull Requests وIssues وCommits)، و**Contributors**، و**Traffic** (المشاهدات (Views) وعمليات الاستنساخ (Clones))، و**Commits**، و**Code frequency**، و**Dependency graph**، و**Network**، و**Forks**. ما تراه يعتمد على صلاحيتك؛ فمثلًا Traffic لا تظهر إلا لمن لديهم صلاحية Push، وتغطي نافذة زمنية حديثة محدودة.

## لماذا تحتاجه؟

- معرفة ما إذا كان المشروع نشطًا دون قراءة كل Pull Request.
- العثور على أكثر المناطق تغييرًا والأشخاص الذين يقومون بالعمل.
- التحقق مما إذا كانت الوثائق أو إصدار ما قد جذب فعلًا زوّارًا وعمليات Clone.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح هذا Repository واختر **Insights**.
2. ابدأ بـ**Pulse** واختر فترة مثل الأسبوع الماضي أو الشهر الماضي.
3. افتح **Contributors** لمقارنة الإضافات والحذف وCommits لكل شخص.
4. إذا كانت لديك صلاحية Push، افتح **Traffic** ولاحظ المشاهدات (Views) والزوّار الفريدين (Unique Visitors) وعمليات Clone والمُحيلات الشائعة (Referrers).
5. استخدم **Code frequency** و**Network** لاكتشاف التغييرات الكبيرة أو Forks المتباعدة، ثم تحقق من التفاصيل في Commits الفعلية.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Repository → Insights → Pulse / Contributors / Traffic / Commits / Code frequency / Network / Forks`. لا يوجد أمر Git لهذه الرسوم؛ ويعرض REST API بعض بيانات Traffic وContributors للأتمتة (Automation).

## جرّبه على GitHub (Try it on GitHub)

افتح [Insights (Pulse) لهذا Repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulse)، ثم قارنها مع [Contributors](https://github.com/mubarak-saeed/git-github-guide-ar-en/graphs/contributors) وإذا كانت لديك صلاحية Push مع [Traffic](https://github.com/mubarak-saeed/git-github-guide-ar-en/graphs/traffic).

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| التعامل مع المشاهدات (Views) على أنها مستخدمون | المشاهدات تعدّ مرات تحميل الصفحة؛ استخدم الزوّار الفريدين (Unique Visitors)، وتذكّر أن الروبوتات (Bots) وزياراتك الخاصة قد تشوّه الأرقام الصغيرة. |
| الحكم على الأشخاص بعدد الأسطر المضافة فقط | الملفات المولّدة (Generated Files) وتغييرات التنسيق (Formatting) تضخّم الأعداد. اقرأ Pull Requests خلف الأرقام. |
| توقّع سجل Traffic دائم | Traffic تقرير لفترة حديثة، وليس أرشيف تحليلات (Analytics). صدّره أو سجّله إذا احتجت اتجاهات طويلة المدى. |

## تمرين (Exercise)

افتح Pulse للشهر الماضي واكتب: Pull Requests المدمجة، وIssues المفتوحة، وأبرز مساهم (Contributor). ثم افتح Pull Request مدمجًا واحدًا وتأكد أن الملخص يطابق الواقع.

## المصادر الرسمية (Official References)

- [GitHub Docs: About repository graphs](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/about-repository-graphs)
- [GitHub Docs: Viewing traffic to a repository](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)

---

[⬅ السابق: Copilot Coding Agent](64-copilot-coding-agent.md) · [الفهرس](README.md) · [التالي: Gists ➡](66-gists.md)
