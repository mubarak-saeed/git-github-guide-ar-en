# الدرس 23: Workflows

[English version](../../en/github/23-workflows.md)

## ما هو؟

الـWorkflow هو عملية مؤتمتة (Automated Process) معرّفة في ملف YAML داخل مجلد `.github/workflows/`. يبدأ عند حدوث حدث (Event) — مثل Push أو Pull Request أو جدولة زمنية (Schedule) أو نقرة يدوية — ثم يشغّل Job واحدًا أو أكثر على Runner. كل Job يحتوي خطوات (Steps)، وكل خطوة إما تشغّل أمر Shell أو تستخدم Action جاهزًا.

## لماذا تحتاجه؟

- يكرر الفحوصات نفسها عند كل تغيير، فلا يعتمد شيء على الذاكرة.
- يكتشف الكود المعطّل قبل أن يصل إلى `main`.
- يوثّق عملية البناء (Build) والاختبار (Test) ككود، يُراجَع مثل أي ملف آخر.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: أنشئ الملف

أضف ملف `.github/workflows/ci.yml` إلى الـRepository بالمحتوى الموجود في قسم الأوامر أدناه.

### الخطوة 2: اعمل Commit وPush

ادفع الملف إلى GitHub. عملية الـPush نفسها هي التي تُشغّل الـWorkflow.

### الخطوة 3: راقب التشغيل (Run)

افتح تبويب **Actions**، واختر التشغيل، ووسّع كل خطوة لقراءة سجلّها (Log).

## أوامر / خطوات الواجهة (Commands / UI Steps)

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Show files
        run: ls -la
      - name: Run tests
        run: echo "replace with your test command"
```

## جرّبه على GitHub (Try it on GitHub)

[تبويب Actions في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions)

## أخطاء شائعة (Common Mistakes)

- وضع الملف خارج `.github/workflows/` — GitHub لا يكتشف الـWorkflows إلا في هذا المجلد.
- مسافات بادئة (Indentation) خاطئة في YAML. لغة YAML حساسة للمسافات؛ لا تستخدم Tabs أبدًا.
- منح الـWorkflow صلاحيات (`permissions`) أكثر مما يحتاج. ابدأ بـ`contents: read` ووسّع فقط عند الحاجة.
- توقّع أن يعمل Workflow أُضيف في Pull Request قادم من Fork مع الـSecrets — لأسباب أمنية، لا يعمل.

## تمرين (Exercise)

1. أنشئ Workflow يعمل عند كل Pull Request ويطبع اسم الـBranch.
2. أضف Job ثانيًا لا يعمل إلا بعد نجاح الأول (باستخدام `needs:`).

## المصادر الرسمية (Official References)

- [About workflows](https://docs.github.com/en/actions/using-workflows/about-workflows)
- [Workflow syntax for GitHub Actions](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions)
- [Events that trigger workflows](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows)

---

[⬅ السابق: GitHub Actions](22-github-actions.md) · [الفهرس](README.md) · [التالي: Reusable Workflows ➡](24-reusable-workflows.md)
