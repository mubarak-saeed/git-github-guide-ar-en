# الدرس 33: GitHub Pages

[English version](../../en/github/33-github-pages.md)

## ما هو؟

GitHub Pages ينشر موقعًا ثابتًا (Static Website) — HTML وCSS وJavaScript — مباشرة من Repository. مثالي للتوثيق ومواقع المشاريع والصفحات الشخصية. يُقدَّم الموقع من Branch ومجلد تختارهما، أو يُبنى ويُنشر بواسطة GitHub Actions Workflow.

## لماذا تحتاجه؟

- استضافة مجانية تحدّث نفسها عند كل Push.
- يعيش التوثيق بجانب الكود الذي يصفه.
- يمكن ربط نطاق مخصص (Custom Domain) عندما تكون جاهزًا.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: جهّز المحتوى

ضع ملف `index.html` (أو Markdown إن كنت تستخدم Jekyll) في جذر الـRepository أو في مجلد `docs/`.

### الخطوة 2: اختر المصدر

اذهب إلى **Settings → Pages** واختر الـBranch والمجلد، أو اختر **GitHub Actions** كمصدر.

### الخطوة 3: زر الموقع

يعرض GitHub الرابط المنشور، عادةً `https://OWNER.github.io/REPO/` لموقع مشروع.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```text
Repository → Settings → Pages
  → Build and deployment → Source: Deploy from a branch
  → Branch: main, Folder: /docs → Save
```

موقع مستخدم أو منظمة يستخدم Repository اسمه `OWNER.github.io` ويُقدَّم على `https://OWNER.github.io/`. وPages يقدّم ملفات ثابتة فقط — لا كود من جهة الخادم ولا قواعد بيانات.

## جرّبه على GitHub (Try it on GitHub)

[إعدادات Pages في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/pages)

## أخطاء شائعة (Common Mistakes)

- توقّع أن يشغّل Pages لغة PHP أو Node أو قاعدة بيانات — يقدّم ملفات ثابتة فقط.
- النشر من Branch أو مجلد خاطئ، ثم التساؤل لماذا الموقع 404.
- استخدام مسارات مطلقة (Absolute Paths) مثل `/style.css` في موقع مشروع؛ الموقع يعيش تحت `/REPO/`، ففضّل المسارات النسبية (Relative Paths).

## تمرين (Exercise)

1. انشر موقعًا من صفحة واحدة من مجلد `docs/`.
2. عدّل الصفحة وادفع (Push) وتأكد أن الموقع الحي تحدّث.

## المصادر الرسمية (Official References)

- [About GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages)
- [Creating a GitHub Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)
- [Configuring a publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

---

[⬅ السابق: CodeQL](32-codeql.md) · [الفهرس](README.md) · [التالي: GitHub Packages ➡](34-github-packages.md)
