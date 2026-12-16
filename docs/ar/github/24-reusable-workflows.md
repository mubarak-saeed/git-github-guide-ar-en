# الدرس 24: Reusable Workflows

[English version](../../en/github/24-reusable-workflows.md)

## ما هو؟

الـReusable Workflow هو Workflow تستطيع Workflows أخرى استدعاءه، بدل نسخ الـJobs نفسها في ملفات كثيرة. يعلن الـWorkflow المستدعَى عن مشغّل (Trigger) اسمه `workflow_call` ويستطيع قبول مدخلات (Inputs) وSecrets؛ ويستدعيه الطالب (Caller) كـJob كامل باستخدام `uses:`.

## لماذا تحتاجه؟

- إصلاح واحد في الـWorkflow المشترك يُصلح كل المستدعين.
- توحّد الفرق خطوات البناء والاختبار والنشر (Deploy) عبر الـRepositories.
- تبقى ملفات المستدعين قصيرة وسهلة القراءة.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: اكتب الـReusable Workflow

أنشئ `.github/workflows/reusable-test.yml` بمشغّل `workflow_call` ومدخلات ذات أنواع محددة (Typed Inputs).

### الخطوة 2: استدعِه من Workflow آخر

في ملف المستدعي، أضف Job يشير فيه `uses:` إلى ذلك الملف، ومرّر المدخلات باستخدام `with:`.

### الخطوة 3: مرّر الـSecrets صراحة

الـSecrets لا تُشارَك تلقائيًا؛ مرّرها بالاسم أو استخدم `secrets: inherit`.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```yaml
# .github/workflows/reusable-test.yml
name: Reusable test
on:
  workflow_call:
    inputs:
      node-version:
        required: true
        type: string
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: ${{ inputs.node-version }}
      - run: npm test
```

```yaml
# الـWorkflow المستدعي (Caller)
jobs:
  call-test:
    uses: ./.github/workflows/reusable-test.yml
    with:
      node-version: "20"
```

أما Workflow موجود في Repository آخر فيُستدعى بالصيغة `OWNER/REPO/.github/workflows/FILE.yml@REF`، حيث `REF` هو Branch أو Tag أو Commit SHA.

## جرّبه على GitHub (Try it on GitHub)

[تبويب Actions في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions)

## أخطاء شائعة (Common Mistakes)

- استخدام `uses:` داخل `steps:` — الـReusable Workflow يُستدعى على مستوى الـJob، لا كخطوة.
- نسيان أن المدخلات يجب تعريفها تحت `workflow_call` قبل أن يستطيع المستدعي تمريرها.
- استدعاء Workflow من Repository آخر دون `@REF` في نهاية المسار.
- افتراض أن الـSecrets تنتقل تلقائيًا؛ يجب تمريرها أو وراثتها (Inherit).

## تمرين (Exercise)

1. استخرج Job الاختبار عندك إلى Reusable Workflow بمدخل واحد.
2. استدعِه من Workflowين مستدعيين مختلفين بقيم مدخلات مختلفة.

## المصادر الرسمية (Official References)

- [Reusing workflows](https://docs.github.com/en/actions/using-workflows/reusing-workflows)
- [Workflow syntax: `on.workflow_call`](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions#onworkflow_call)

---

[⬅ السابق: Workflows](23-workflows.md) · [الفهرس](README.md) · [التالي: Matrix Jobs ➡](25-matrix-jobs.md)
