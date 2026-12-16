# الدرس 26: Actions Cache & Artifacts

[English version](../../en/github/26-actions-cache-and-artifacts.md)

## ما هو؟

الميزتان تحفظان ملفات بين التشغيلات (Runs)، لكن لأغراض مختلفة. الـ**Cache** يحفظ الاعتماديات (Dependencies) مثل `node_modules` حتى تتخطى التشغيلات اللاحقة إعادة تنزيلها. أما الـ**Artifact** فهو مخرَج (Output) من تشغيل — ملف تنفيذي مبني، أو تقرير اختبارات، أو ملف تغطية (Coverage) — تنزّله أو تمرّره إلى Job آخر.

## لماذا تحتاجه؟

- الـCaching يجعل الـWorkflows أسرع بشكل ملحوظ وأرخص.
- الـArtifacts تتيح فحص ما أنتجه التشغيل بالضبط.
- الـArtifacts هي الطريقة الآمنة لتسليم الملفات من Job إلى الذي بعده.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: خزّن الاعتماديات في Cache

استخدم `actions/cache` بمفتاح (Key) مبني من بصمة (Hash) ملف القفل (Lock File)، حتى يتجدد الـCache عند تغيّر الاعتماديات.

### الخطوة 2: ارفع Artifact

بعد البناء، ارفع مجلد المخرجات باستخدام `actions/upload-artifact`.

### الخطوة 3: نزّله

افتح التشغيل المنتهي في تبويب Actions ونزّل الـArtifact، أو اجلبه في Job لاحق باستخدام `actions/download-artifact`.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```yaml
steps:
  - uses: actions/checkout@v4
  - uses: actions/cache@v4
    with:
      path: ~/.npm
      key: ${{ runner.os }}-npm-${{ hashFiles('package-lock.json') }}
      restore-keys: |
        ${{ runner.os }}-npm-
  - run: npm ci && npm run build
  - uses: actions/upload-artifact@v4
    with:
      name: build-output
      path: dist/
      retention-days: 7
```

## جرّبه على GitHub (Try it on GitHub)

[تبويب Actions في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions)

## أخطاء شائعة (Common Mistakes)

- استخدام الـCache لمخرجات بناء تحتاج الاحتفاظ بها — الـCaches قد تُحذف (Evicted)؛ أما الـArtifacts فهي سجل التشغيل.
- مفتاح Cache لا يتغير أبدًا، فتُستعاد اعتماديات قديمة إلى الأبد. ضمّن بصمة ملف القفل.
- رفع Secrets أو مجلدات ضخمة كـArtifacts. كل من له وصول إلى التشغيل يستطيع تنزيلها.

## تمرين (Exercise)

1. أضف Caching للاعتماديات إلى Workflow وقارن مدة تشغيلين.
2. ارفع تقرير اختبارات كـArtifact ونزّله من صفحة التشغيل.

## المصادر الرسمية (Official References)

- [Caching dependencies to speed up workflows](https://docs.github.com/en/actions/using-workflows/caching-dependencies-to-speed-up-workflows)
- [Storing workflow data as artifacts](https://docs.github.com/en/actions/using-workflows/storing-workflow-data-as-artifacts)

---

[⬅ السابق: Matrix Jobs](25-matrix-jobs.md) · [الفهرس](README.md) · [التالي: Self-hosted Runners ➡](27-self-hosted-runners.md)
