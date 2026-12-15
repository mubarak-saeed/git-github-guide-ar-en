# دليل Git وGitHub (EN/AR)

مشروع محتوى تعليمي مفتوح المصدر يشرح **Git** و**GitHub** من الصفر إلى الاحتراف، بأسلوب عملي بسيط، داخل مستودع GitHub نفسه دون الحاجة إلى موقع خارجي.

النسخة الإنجليزية هي النسخة الرسمية الأساسية لهذا المشروع، وهذه النسخة العربية تتبعها بنفس البنية والترتيب. الشرح بالعربية، وكل المصطلحات التقنية بالإنجليزية مثل Repository وBranch وCommit وPull Request وMerge وStaging Area؛ وإن كُتب مصطلح بالعربية فيوضع المقابل الإنجليزي بين قوسين بجانبه.

> هذا المشروع يُبنى خطوة خطوة. الفهارس الحالية تعرض خطة المحتوى المعتمدة، وستُضاف الدروس تباعًا عبر Issues وBranches وPull Requests حقيقية. أول 12 درسًا في مسار Git متاحة بالإنجليزية، والنسخة العربية قيد الإعداد.

[English version](README.md)

## اختر مسارك

| المسار | ماذا ستتعلم؟ | ابدأ من هنا |
|---|---|---|
| **Git** | إدارة الكود محليًا: Repository وBranch وMerge والتراجع وHistory وسير العمل الاحترافي | [فهرس Git بالعربية](docs/ar/git/README.md) |
| **GitHub** | التعاون والنشر والأتمتة والأمان وإدارة المشاريع والفرق على منصة GitHub | [فهرس GitHub بالعربية](docs/ar/github/README.md) |

إذا كنت مبتدئًا، ابدأ بمسار **Git** أولًا، ثم انتقل إلى **GitHub**. أما إذا كنت تعرف أساسيات Git، فيمكنك البدء مباشرة بمسار GitHub.

## كيف تتنقل في الدليل؟

- كل مسار له فهرس مرقّم يعرض المواضيع بترتيب تعليمي.
- كل درس في ملف Markdown مستقل داخل مجلد المسار.
- في نهاية كل درس ستجد روابط إلى الدرس السابق، والفهرس، والدرس التالي.
- الدروس المترابطة ترتبط ببعضها بروابط داخلية.
- عند شرح ميزة في GitHub، يتضمن الدرس — عند الإمكان — رابطًا مباشرًا إلى الميزة نفسها، مثل Issues أو Pull Requests أو Actions أو Releases أو Security أو Settings، حتى تجرّب ما تتعلمه.
- الصور والمخططات تُحفظ في مجلد [`assets`](assets/README.md) وتُستخدم داخل الدروس مع نص بديل واضح.

## ماذا سيحتوي كل درس؟

يتبع كل درس بنية موحدة قدر الإمكان:

1. ما هذا الموضوع؟
2. لماذا تحتاجه؟
3. شرح مبسط خطوة خطوة.
4. مثال عملي أو أوامر جاهزة للنسخ.
5. صورة أو مخطط عند الحاجة.
6. أخطاء شائعة وكيفية تجنبها.
7. تمرين صغير أو مهمة تطبيقية.
8. روابط للدرس السابق والتالي والمواضيع ذات العلاقة.

## خطة المحتوى

### مسار Git

يشمل 90 موضوعًا موزعة على:

- الأساسيات (Basics)
- Branches and Merge
- التراجع والإصلاح (Undo and Recovery)
- Remote Repositories
- Tags and Releases
- البحث والفحص (Search and Inspection)
- إعدادات المشروع (Project Configuration)
- Large Files and Composite Projects
- Advanced History
- سير العمل الاحترافي (Professional Workflows)

[عرض قائمة مواضيع Git كاملة](docs/ar/git/README.md)

### مسار GitHub

يشمل 85 موضوعًا موزعة على:

- إدارة الكود والمشاريع (Code and Project Management)
- التعاون والمراجعة (Collaboration and Review)
- الأتمتة وCI/CD
- النشر والحزم (Publishing and Packages)
- التوثيق والمجتمع (Documentation and Community)
- الأمان (Security)
- الميزات المتقدمة (Advanced Features)
- الشركات والفرق (Organizations and Teams)

[عرض قائمة مواضيع GitHub كاملة](docs/ar/github/README.md)

## بنية المشروع

```text
git-github-guide-ar-en/
├── README.md
├── README.ar.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── LICENSE
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── pull_request_template.md
├── docs/
│   ├── en/
│   │   ├── git/
│   │   └── github/
│   └── ar/
│       ├── git/
│       └── github/
└── assets/
```

## النسخة الإنجليزية

النسخة الإنجليزية هي الأساس الرسمي للمشروع:

- [README in English](README.md)
- [Git index in English](docs/en/git/README.md)
- [GitHub index in English](docs/en/github/README.md)

## المساهمة

المساهمات مرحب بها: تصحيح، تبسيط شرح، إضافة مثال، تحسين صورة، أو ترجمة درس. اقرأ [دليل المساهمة](CONTRIBUTING.md) (بالإنجليزية) قبل البدء، والتزم بـ[مدونة قواعد السلوك](CODE_OF_CONDUCT.md). وللإبلاغ عن مشكلة أمنية أو سر مسرب، راجع [سياسة الأمان](SECURITY.md).

## الترخيص

هذا المشروع مرخّص برخصة [MIT](LICENSE).

## المصادر الرسمية (Official Sources)

يتبع محتوى الدروس توثيق [Git الرسمي](https://git-scm.com/docs) و[GitHub Docs](https://docs.github.com/)، ويرتبط كل درس بمصدره الرسمي عند الحاجة.
