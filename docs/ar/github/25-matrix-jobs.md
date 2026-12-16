# الدرس 25: Matrix Jobs

[English version](../../en/github/25-matrix-jobs.md)

## ما هو؟

الـMatrix يشغّل الـJob نفسه عدة مرات بتركيبات (Combinations) مختلفة من المتغيرات — مثلًا ثلاث نسخ من Node.js على نظامي تشغيل (Operating Systems). تعرّف التركيبات مرة واحدة تحت `strategy.matrix`، فينشئ GitHub Job واحدًا لكل تركيبة.

## لماذا تحتاجه؟

- تختبر التوافق (Compatibility) عبر النسخ والمنصات دون تكرار YAML.
- تشير حالات الفشل إلى التركيبة الدقيقة التي انكسرت.
- تعمل التركيبات بالتوازي (Parallel)، فيبقى الوقت الكلي قصيرًا.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: عرّف الـMatrix

أضف `strategy.matrix` بالأبعاد (Dimensions) التي تريد تغييرها.

### الخطوة 2: استخدم القيم

أشِر إليها بصيغة `${{ matrix.os }}` و`${{ matrix.node }}` داخل الـJob.

### الخطوة 3: قلّص التركيبات

استخدم `exclude:` لحذف تركيبة و`include:` لإضافة تركيبة خاصة.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```yaml
jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
        node: [18, 20, 22]
        exclude:
          - os: windows-latest
            node: 18
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node }}
      - run: npm test
```

هذا ينشئ 5 Jobs (2 × 3 ناقص التركيبة المستبعدة). وقيمة `fail-fast: false` تُبقي بقية التركيبات تعمل عند فشل إحداها.

## جرّبه على GitHub (Try it on GitHub)

[تبويب Actions في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions)

## أخطاء شائعة (Common Mistakes)

- ترك `fail-fast` على قيمته الافتراضية `true`، فيلغي فشلٌ واحد البقية ويخفي مشاكل أخرى.
- بناء Matrix ضخم يحرق الدقائق؛ اختبر النسخ التي تدعمها فعليًا.
- نسيان أن كل Matrix Job يحصل على Runner جديد — الملفات لا تُشارَك بين التركيبات.

## تمرين (Exercise)

1. ابنِ Matrix من نظامي تشغيل ونسختين من لغة برمجة.
2. استبعد تركيبة واحدة وتأكد من عدد الـJobs في تبويب Actions.

## المصادر الرسمية (Official References)

- [Using a matrix for your jobs](https://docs.github.com/en/actions/using-jobs/using-a-matrix-for-your-jobs)
- [Workflow syntax: `jobs.<job_id>.strategy`](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions#jobsjob_idstrategy)

---

[⬅ السابق: Reusable Workflows](24-reusable-workflows.md) · [الفهرس](README.md) · [التالي: Actions Cache & Artifacts ➡](26-actions-cache-and-artifacts.md)
