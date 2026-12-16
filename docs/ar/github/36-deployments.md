# الدرس 36: Deployments

[English version](../../en/github/36-deployments.md)

## ما هو؟

الـDeployment هو سجل GitHub بأن Commit معينًا نُشر إلى Environment، مع سجل حالاته: في الانتظار (Queued)، قيد التنفيذ (In Progress)، نجاح (Success)، أو فشل (Failure). عندما يستخدم Job في Workflow قيمة `environment:`، ينشئ GitHub الـDeployment تلقائيًا؛ وتستطيع الأدوات أيضًا إنشاء Deployments عبر REST API.

## لماذا تحتاجه؟

- تستطيع الإجابة عن «ما الذي يعمل في Production، ومنذ متى؟» من صفحة واحدة.
- يرتبط كل Deployment بالـCommit وتشغيل الـWorkflow والرابط الحي.
- تجعل الحالات عمليات النشر الفاشلة أو الجزئية ظاهرة بدل صامتة.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: انشر عبر Environment

امنح Job النشر قيمة `environment:` باسم ورابط (انظر الدرس 28).

### الخطوة 2: راقب الحالة

تُظهر صفحة التشغيل والصفحة الرئيسية للـRepository تقدم الـDeployment نحو النجاح أو الفشل.

### الخطوة 3: راجِع السجل

افتح صفحة **Deployments** (أو الـEnvironment) لرؤية عمليات النشر السابقة وأي Commit شحنه كل منها.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```text
Repository → (right sidebar) Deployments → choose an environment
```

```bash
# سرد الـDeployments باستخدام GitHub CLI
gh api repos/OWNER/REPO/deployments --jq '.[].environment'
```

الـDeployment مجرد سجل — شيء ما (عادةً الـWorkflow عندك) يجب أن ينفّذ الإصدار فعليًا ويبلّغ عن الحالة.

## جرّبه على GitHub (Try it on GitHub)

[Deployments هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/deployments)

## أخطاء شائعة (Common Mistakes)

- الخلط بين سجل الـDeployment والنشر نفسه؛ GitHub يتتبّعه، والـWorkflow عندك ينفّذه.
- النشر دون Environment، فلا يُسجَّل سجل ولا رابط.
- ترك Deployments قديمة معلّمة نشطة (Active) بعد تراجع (Rollback)، مما يضلّل السجل.

## تمرين (Exercise)

1. شغّل Job في Workflow يستهدف Environment واعثر على الـDeployment الذي ينشئه.
2. افتح الـDeployment وتتبّعه رجوعًا إلى الـCommit والتشغيل.

## المصادر الرسمية (Official References)

- [Deploying with GitHub Actions](https://docs.github.com/en/actions/deployment/about-deployments/deploying-with-github-actions)
- [Viewing deployment history](https://docs.github.com/en/actions/deployment/about-deployments/viewing-deployment-history)
- [REST API: Deployments](https://docs.github.com/en/rest/deployments/deployments)

---

[⬅ السابق: Container Registry](35-container-registry.md) · [الفهرس](README.md) · [التالي: README.md ➡](37-readme-file.md)
