# الدرس 1: Repositories

[English version](../../en/github/01-repositories.md)

## ما هو؟

الـ**Repository** (يُختصر غالبًا إلى "repo") هو مجلد مشروع يتتبّعه Git ومستضاف على GitHub. يحتوي ملفاتك، والتاريخ الكامل لكل تعديل عليها، وأدوات تعاون مبنية حول هذا التاريخ: Issues وPull Requests وReleases وإعدادات (Settings). ينتمي الـRepository إلى مستخدم (User) أو منظمة (Organization)، وعنوانه بصيغة `OWNER/REPO`، مثل `mubarak-saeed/git-github-guide-ar-en`.

## لماذا تحتاجه؟

- هو وحدة العمل الأساسية في GitHub: كل الميزات الأخرى تقريبًا تعيش داخل Repository.
- يعطي مشروعك مقرًّا دائمًا مع تاريخ إصدارات (Version History) ونسخ احتياطية (Backups) ورابط قابل للمشاركة.
- يتيح للآخرين مشاهدة عملك وعمل Clone وFork والمساهمة فيه وفق قواعد تتحكم بها أنت.

## مثال عملي خطوة خطوة (Practical Example)

1. سجّل الدخول إلى GitHub واضغط قائمة **+** في الزاوية العلوية اليمنى، ثم **New repository**.
2. اختر المالك (Owner)، واكتب اسمًا قصيرًا وصفيًا مثل `my-first-repo`، وأضف وصفًا من سطر واحد.
3. اختر ظهور (Visibility) **Public** أو **Private** (الدرس 10 يشرح الفرق).
4. فعّل **Add a README file** حتى يبدأ الـRepository بصفحة شرح، ويمكنك اختياريًا إضافة قالب `.gitignore` وترخيص (License).
5. اضغط **Create repository**. يفتح GitHub الصفحة الرئيسية للـRepository عارضًا ملفاتك وREADME معروضًا أسفلها.

## أوامر / خطوات الواجهة (Commands / UI Steps)

أنشئه من الطرفية (Terminal) بدلًا من ذلك، باستخدام GitHub CLI (`gh`)، ثم ادفع مشروعًا محليًا موجودًا:

```bash
cd my-project
git init -b main
git add .
git commit -m "Initial commit"
gh repo create my-first-repo --public --source=. --remote=origin --push
```

روابط الـRepository المفيدة تتبع نمطًا متوقعًا:

```text
https://github.com/OWNER/REPO            home page and files
https://github.com/OWNER/REPO/issues     issue tracker
https://github.com/OWNER/REPO/pulls      pull requests
https://github.com/OWNER/REPO/settings   settings (owner/admins only)
```

## جرّبه على GitHub (Try it on GitHub)

افتح Repository هذا الدليل نفسه واستكشف تبويباته (Code وIssues وPull requests وActions): [mubarak-saeed/git-github-guide-ar-en](https://github.com/mubarak-saeed/git-github-guide-ar-en). ثم ابدأ Repository خاصًّا بك من [github.com/new](https://github.com/new).

## أخطاء شائعة (Common Mistakes)

- **إنشاء Repository فارغ وعدم معرفة كيف تملؤه:** إما هيّئه بـREADME، أو اتبع أوامر الـPush التي يعرضها GitHub في صفحة الـRepository الفارغ.
- **أسماء غامضة** مثل `test1` أو `project-final-2`: استخدم اسمًا واضحًا بأحرف صغيرة وشرطات؛ يمكنك إعادة التسمية لاحقًا، لكن الروابط والـClones ستحتاج عندها إلى تحديث.
- **عمل Commit لأسرار (Secrets)** مثل كلمات المرور أو مفاتيح API: أي شيء يُدفع إلى Repository عام (Public) يجب التعامل معه كأنه نُشر إلى الأبد، حتى لو حذفته لاحقًا.
- **Repository واحد لمشاريع غير مترابطة:** اجعل مشروعًا واحدًا لكل Repository حتى يبقى التاريخ والـIssues والـReleases ذات معنى.

## تمرين (Exercise)

1. أنشئ Repository عامًّا (Public) باسم `github-practice` مع README.
2. عدّل README في محرر الويب، واعمل Commit للتعديل، وشاهده في الصفحة الرئيسية للـRepository.
3. افتح تبويب **Insights** ولاحظ الإحصائيات التي يعرضها GitHub عن Repository الخاص بك.

## المصادر الرسمية (Official References)

- [GitHub Docs: About repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)
- [GitHub Docs: Creating a new repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)

---

[⬅ السابق: فهرس مسار GitHub](README.md) · [الفهرس](README.md) · [التالي: Branches ➡](02-branches.md)
