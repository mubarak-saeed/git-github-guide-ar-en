# الدرس 34: GitHub Packages

[English version](../../en/github/34-github-packages.md)

## ما هو؟

GitHub Packages هو سجل حزم (Package Registry) مستضاف مع الكود. تنشر مكتبات وحاويات (Containers) — npm وMaven وNuGet وRubyGems وصور OCI/Docker — وتثبّتها مشاريع أخرى بمدير الحزم (Package Manager) المعتاد عندها، باستخدام مصادقة GitHub وصلاحياته.

## لماذا تحتاجه؟

- تعيش الحزم بجانب المصدر، بتحكم الوصول نفسه.
- تبقى الحزم الخاصة داخل حسابك أو منظمتك.
- تستطيع الـWorkflows النشر بالـ`GITHUB_TOKEN` المدمج، دون حساب سجل إضافي.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: هيّئ الحزمة

لـnpm، سمِّ الحزمة `@OWNER/name` ووجّه السجل إلى `https://npm.pkg.github.com`.

### الخطوة 2: صادِق

استخدم Token بصلاحيات الحزم محليًا، أو `GITHUB_TOKEN` داخل Actions.

### الخطوة 3: انشر وثبّت

شغّل أمر النشر في مدير الحزم عندك؛ ويضيف المستهلكون إعداد السجل نفسه ويثبّتون بشكل طبيعي.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```ini
# .npmrc
@OWNER:registry=https://npm.pkg.github.com
```

```bash
npm publish
npm install @OWNER/your-package
```

في Workflow، امنح الـJob صلاحية `packages: write` وصادِق باستخدام `${{ secrets.GITHUB_TOKEN }}`.

## جرّبه على GitHub (Try it on GitHub)

[حزم مالك الـRepository](https://github.com/mubarak-saeed?tab=packages)

## أخطاء شائعة (Common Mistakes)

- نسيان نطاق (Scope) `@OWNER/` لحزم npm — GitHub Packages يشترطه.
- النشر بـToken يفتقر نطاق `write:packages`.
- افتراض أن الحزمة عامة لأن الـRepository عام؛ ظهور الحزمة (Visibility) يُدار منفصلًا.

## تمرين (Exercise)

1. انشر حزمة اختبار صغيرة من Workflow.
2. ثبّتها في مشروع ثانٍ وتأكد أنها تُجلَب من GitHub Packages.

## المصادر الرسمية (Official References)

- [Introduction to GitHub Packages](https://docs.github.com/en/packages/learn-github-packages/introduction-to-github-packages)
- [Publishing a package](https://docs.github.com/en/packages/learn-github-packages/publishing-a-package)

---

[⬅ السابق: GitHub Pages](33-github-pages.md) · [الفهرس](README.md) · [التالي: Container Registry ➡](35-container-registry.md)
