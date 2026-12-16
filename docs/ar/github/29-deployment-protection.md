# الدرس 29: Deployment Protection

[English version](../../en/github/29-deployment-protection.md)

## ما هو؟

قواعد حماية النشر (Deployment Protection Rules) هي بوابات على الـEnvironment يجب أن يجتازها الـJob قبل أن يُسمح له بالنشر. القواعد الرئيسية هي: المراجعون المطلوبون (Required Reviewers، يجب أن يوافق شخص)، ومؤقّت الانتظار (Wait Timer)، وسياسات فروع النشر (Deployment Branch Policies) التي تحدّد أي Branches أو Tags يجوز لها النشر.

## لماذا تحتاجه؟

- تحصل عمليات نشر Production على قرار بشري، لا مجرد بناء ناجح (Green Build).
- يخلق مؤقّت الانتظار نافذة لإلغاء إصدار خاطئ.
- تمنع سياسات الفروع أي Feature Branch عشوائي من الوصول إلى Production.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: افتح الـEnvironment

اذهب إلى **Settings → Environments** واختر الـEnvironment، مثلًا `production`.

### الخطوة 2: اشترط مراجعين

تحت **Deployment protection rules**، فعّل **Required reviewers** وأضف الأشخاص أو الفرق (Teams) المخوّلة بالموافقة.

### الخطوة 3: حدّد الفروع

عيّن **Deployment branches and tags** على `main` فقط (أو وسوم الإصدار عندك).

### الخطوة 4: وافِق على نشر

عندما يصل تشغيل إلى الـJob المحمي، يتوقف مؤقتًا؛ فيوافق المراجع أو يرفض من صفحة التشغيل.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```text
Repository → Settings → Environments → production
  → Required reviewers: add reviewers
  → Wait timer: optional delay in minutes
  → Deployment branches and tags: Selected branches and tags → main
```

توفر بعض القواعد يعتمد على خطتك (Plan) وعلى كون الـRepository عامًا أم خاصًا؛ تحقق من الصفحة الرسمية أدناه للتفاصيل الحالية.

## جرّبه على GitHub (Try it on GitHub)

[إعدادات الـEnvironments في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/environments)

## أخطاء شائعة (Common Mistakes)

- حماية الـEnvironment لكن ترك Job النشر يشير إلى اسم Environment آخر غير محمي.
- جعل المراجع الوحيد هو الشخص نفسه الذي ينشر، مع السماح بالمراجعة الذاتية (Self-review)، فتصبح البوابة بلا معنى.
- نسيان أن الـJob المتوقف ينتظر الموافقة وينتهي وقته (Timeout) في النهاية إن لم يتصرف أحد.

## تمرين (Exercise)

1. احمِ Environment باسم `production` بمراجع مطلوب واحد.
2. شغّل نشرًا، ووافِق عليه من صفحة التشغيل، وراقب الـJob يكمل.

## المصادر الرسمية (Official References)

- [Using environments for deployment: protection rules](https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment#deployment-protection-rules)
- [Reviewing deployments](https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment#reviewing-deployments)

---

[⬅ السابق: Environments](28-environments.md) · [الفهرس](README.md) · [التالي: Secrets & Variables ➡](30-secrets-and-variables.md)
