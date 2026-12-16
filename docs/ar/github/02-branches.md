# الدرس 2: Branches

[English version](../../en/github/02-branches.md)

## ما هو؟

الـ**Branch** هو خط تطوير مستقل داخل Repository. تقنيًا هو مجرد مؤشر (Pointer) متحرك إلى Commit، لذا إنشاؤه رخيص وفوري. الـDefault Branch (عادة `main`) يحمل النسخة المستقرة القابلة للنشر من المشروع، بينما تحمل Branches قصيرة العمر العمل الجاري: ميزة (Feature) أو إصلاح خطأ (Bug Fix) أو تجربة.

## لماذا تحتاجه؟

- يمكنك تطوير التعديلات واختبارها دون كسر النسخة المستقرة التي يعتمد عليها الجميع.
- يستطيع عدة أشخاص العمل بالتوازي دون الكتابة فوق عمل بعضهم غير المنتهي.
- الـBranch هو الوحدة التي تُراجع وتُدمج (Merge) عبر Pull Request (الدرس 6).

## مثال عملي خطوة خطوة (Practical Example)

1. افتح Repository على GitHub واضغط محدّد الـBranch فوق قائمة الملفات (يعرض اسم الـBranch الحالي، مثل `main`).
2. اكتب اسمًا جديدًا مثل `feature/login-page` واختر **Create branch: feature/login-page from 'main'**.
3. عدّل ملفًا بينما هذا الـBranch محدد واعمل Commit؛ التعديل موجود على Branch الخاص بك فقط، لا على `main`.
4. ارجع إلى `main` في المحدّد وتأكد أن الملف لم يتغير هناك.
5. عندما ينتهي العمل، افتح Pull Request لدمج الـBranch، ثم احذف الـBranch.

## أوامر / خطوات الواجهة (Commands / UI Steps)

نفس التدفق من جهازك:

```bash
git switch main
git pull                       # start from the latest main
git switch -c feature/login-page
# ... edit files ...
git add .
git commit -m "feat: add login page"
git push -u origin feature/login-page
```

| الإجراء | الأمر (Command) |
|---|---|
| عرض الـBranches المحلية | `git branch` |
| عرض الـBranches البعيدة (Remote) | `git branch -r` |
| التبديل إلى Branch موجود | `git switch feature/login-page` |
| حذف Branch محلي تم دمجه | `git branch -d feature/login-page` |
| حذف Branch بعيد (Remote) | `git push origin --delete feature/login-page` |

## جرّبه على GitHub (Try it on GitHub)

شاهد كل Branches في Repository هذا الدليل، بما فيها أيها مدمج أو قديم (Stale): [Branches in mubarak-saeed/git-github-guide-ar-en](https://github.com/mubarak-saeed/git-github-guide-ar-en/branches).

## أخطاء شائعة (Common Mistakes)

- **العمل مباشرة على `main`:** كل تعديل يجب أن يسافر عبر Branch وPull Request حتى يمكن مراجعته وفحصه.
- **إنشاء Branch من `main` قديم:** اعمل Pull أولًا، وإلا ستدمج مقابل كود قديم وتدعو التعارضات (Conflicts).
- **Branches طويلة العمر:** الـBranch الذي يعيش أسابيع يبتعد كثيرًا عن `main`؛ اجعل الـBranches صغيرة وادمجها خلال أيام.
- **أسماء غير واضحة** مثل `fix` أو `new-branch`: استخدم بادئة وموضوعًا، مثل `fix/login-redirect` أو `docs/readme-typos`.
- **الاحتفاظ بالـBranches المدمجة إلى الأبد:** احذفها بعد الدمج؛ الـPull Request وMerge Commit يحفظان السجل.

## تمرين (Exercise)

1. في Repository للتمرين، أنشئ Branch باسم `feature/about-page` من `main`، إما في واجهة الويب أو بـ`git switch -c`.
2. اعمل Commit لتعديل صغير على ذلك الـBranch وادفعه (Push).
3. افتح صفحة **Branches** في الـRepository وابحث عن Branch الخاص بك؛ لاحظ كيف يعرض GitHub حالته متقدمًا/متأخرًا (Ahead/Behind) مقابل `main`.

## المصادر الرسمية (Official References)

- [GitHub Docs: About branches](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches)
- [GitHub Docs: Creating and deleting branches within your repository](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-and-deleting-branches-within-your-repository)

---

[⬅ السابق: Repositories](01-repositories.md) · [الفهرس](README.md) · [التالي: Commits ➡](03-commits.md)
