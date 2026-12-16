# الدرس 28: Environments

[English version](../../en/github/28-environments.md)

## ما هو؟

الـEnvironment هو هدف نشر (Deployment Target) له اسم — مثل `staging` أو `production` — يُعرَّف في إعدادات الـRepository. يعلن الـJob عن الـEnvironment الذي ينشر إليه، ويمكن أن يحمل ذلك الـEnvironment أسراره (Secrets) ومتغيراته (Variables) ورابطه (URL) وقواعد حمايته (Protection Rules) الخاصة.

## لماذا تحتاجه؟

- يستطيع الـWorkflow نفسه النشر إلى Staging وProduction بإعدادات مختلفة.
- تبقى أسرار Production منفصلة عن أسرار Staging.
- يُسجَّل كل نشر (Deployment) مقابل الـEnvironment، مع رابطه.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: أنشئ الـEnvironment

اذهب إلى **Settings → Environments → New environment** وسمّه، مثلًا `production`.

### الخطوة 2: أضف أسرار الـEnvironment

داخل الـEnvironment، أضف الـSecrets والمتغيرات التي يحتاجها ذلك الهدف فقط.

### الخطوة 3: أشِر إليه في Job

أضف `environment:` إلى Job النشر، مع رابط الموقع اختياريًا.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```text
Repository → Settings → Environments → New environment
```

```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment:
      name: production
      url: https://example.com
    steps:
      - run: ./deploy.sh
        env:
          API_KEY: ${{ secrets.API_KEY }}
```

## جرّبه على GitHub (Try it on GitHub)

[إعدادات الـEnvironments في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/environments)

## أخطاء شائعة (Common Mistakes)

- وضع أسرار Production على مستوى الـRepository، حيث يستطيع كل Job قراءتها، بدل وضعها داخل Environment الـProduction.
- تسمية الـEnvironments بشكل غير متسق (`prod` و`production` و`Production`) فتفوت قواعد الحماية الهدف الحقيقي.
- توقّع أن الـEnvironment موجود لمجرد أن Workflow ذكره — الـJob الذي يشير إلى اسم جديد ينشئه دون قواعد حماية، فأنشئه واحمِه في الإعدادات أولًا.

## تمرين (Exercise)

1. أنشئ Environmentين `staging` و`production` بمتغيرات مختلفة.
2. انشر Job وهميًا إلى كل منهما وتحقق من سجل النشر (Deployment History).

## المصادر الرسمية (Official References)

- [Using environments for deployment](https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment)
- [Managing environments for deployment](https://docs.github.com/en/actions/deployment/targeting-different-environments/managing-environments-for-deployment)

---

[⬅ السابق: Self-hosted Runners](27-self-hosted-runners.md) · [الفهرس](README.md) · [التالي: Deployment Protection ➡](29-deployment-protection.md)
