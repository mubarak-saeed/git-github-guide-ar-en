# الدرس 8: Tags & Releases

[English version](../../en/github/08-tags-and-releases.md)

## ما هو؟

الـ**Tag** هو ملصق دائم يشير إلى Commit محدد واحد، يعلّم عادة إصدارًا مثل `v1.2.0`. بخلاف الـBranch، لا يتحرك الـTag مع وصول Commits جديدة. الـ**Release** هو تغليف GitHub للـTag: صفحة بملاحظات إصدار (Release Notes)، والكود المصدري الموسوم كأرشيفات قابلة للتنزيل، وملفات مرفقة اختيارية (الدرس 9). الـTags مفهوم في Git؛ والـReleases ميزة في GitHub مبنية فوقها.

## لماذا تحتاجه؟

- يحتاج المستخدمون والأدوات أسماء إصدارات مستقرة للاعتماد عليها وتثبيتها والرجوع إليها.
- ملاحظات الإصدار تنقل ما تغيّر في كل إصدار في مكان واحد متوقع.
- الإصدار الدلالي (Semantic Versioning) (`MAJOR.MINOR.PATCH`) في الـTags يشير إلى مدى خطورة الترقية.

## مثال عملي خطوة خطوة (Practical Example)

1. تأكد أن `main` يحتوي كل شيء للإصدار الجديد وأن الفحوصات خضراء.
2. على GitHub، افتح صفحة **Releases** في الـRepository واضغط **Draft a new release**.
3. اضغط **Choose a tag**، واكتب Tag جديدًا مثل `v1.0.0`، واختر **Create new tag: v1.0.0 on publish**، مستهدفًا `main`.
4. أعطِ الـRelease عنوانًا واكتب ملاحظات: أبرز النقاط، والتعديلات الكاسرة (Breaking Changes)، وخطوات الترقية. زر **Generate release notes** يستطيع صياغتها من الـPull Requests المدمجة.
5. علّمه **pre-release** إذا لم يكن جاهزًا للإنتاج، ثم اضغط **Publish release**.
6. ينشئ GitHub الـTag وصفحة الـRelease وأرشيفات مصدر تلقائية (`.zip` و`.tar.gz`).

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Create and push an annotated tag locally
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0

# List and inspect tags
git tag --list
git show v1.0.0

# Create a release from the terminal with the GitHub CLI
gh release create v1.0.0 --title "Version 1.0.0" --generate-notes
```

| جزء الإصدار | زِده عندما |
|---|---|
| `MAJOR` (`v2.0.0`) | تعديلات كاسرة يجب أن يتأقلم معها المستخدمون |
| `MINOR` (`v1.1.0`) | ميزات جديدة، متوافقة رجعيًا |
| `PATCH` (`v1.0.1`) | إصلاحات أخطاء فقط |

## جرّبه على GitHub (Try it on GitHub)

تصفح Releases وTags هذا الدليل: [Releases](https://github.com/mubarak-saeed/git-github-guide-ar-en/releases) · [Tags](https://github.com/mubarak-saeed/git-github-guide-ar-en/tags).

## أخطاء شائعة (Common Mistakes)

- **نقل Tag منشور أو إعادة استخدامه:** قد يعتمد عليه مستخدمون أصلًا؛ انشر إصدارًا جديدًا بدلًا من ذلك.
- **وسم Commit خاطئ:** تحقق أنك على الـBranch والـCommit المقصودين قبل الوسم.
- **Releases بلا ملاحظات:** رقم الإصدار وحده لا يخبر المستخدمين شيئًا؛ لخّص التعديلات والعناصر الكاسرة.
- **إصدار غير متسق:** تخطي الأرقام أو خلط الصيغ (`v1`، `1.0`، `release-2`) يربك المستخدمين والأدوات.
- **نسيان دفع الـTag:** Tag محلي لا يراه أحد آخر غير موجود لفريقك حتى يُدفع.

## تمرين (Exercise)

1. في Repository للتمرين، أنشئ Tag موثّقًا (Annotated) `v0.1.0` محليًا وادفعه.
2. اصنع مسودة Release من ذلك الـTag بملاحظات قصيرة وانشرها.
3. نزّل أرشيف المصدر التلقائي من صفحة الـRelease وتأكد أنه يحتوي ملفات مشروعك.

## المصادر الرسمية (Official References)

- [GitHub Docs: About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
- [GitHub Docs: Managing releases in a repository](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)
- [GitHub Docs: Viewing your repository's releases and tags](https://docs.github.com/en/repositories/releasing-projects-on-github/viewing-your-repositorys-releases-and-tags)

---

[⬅ السابق: Draft Pull Requests](07-draft-pull-requests.md) · [الفهرس](README.md) · [التالي: Release Assets ➡](09-release-assets.md)
