# الدرس 3: Commits

[English version](../../en/github/03-commits.md)

## ما هو؟

الـ**Commit** هو لقطة (Snapshot) محفوظة من مشروعك في لحظة زمنية، مع رسالة تشرح التعديل، وصاحبه (Author)، ومعرّف فريد يسمى SHA (مثل `a1b2c3d`). تشكّل الـCommits سلسلة: كل واحد يشير إلى سابقه (Parent)، ومعًا هي تاريخ (History) الـRepository. على GitHub يمكنك تصفح الـCommits، وفحص أي الأسطر تغيّرت بالضبط، والربط بـCommit محدد إلى الأبد.

## لماذا تحتاجه؟

- تاريخ تثق به: من عدّل ماذا، ومتى، ولماذا.
- تجريب آمن: أي حالة سابقة يمكن مشاهدتها أو مقارنتها أو استعادتها.
- الـCommits الصغيرة الموصوفة جيدًا تجعل مراجعة الكود (Code Review) وصيد الأخطاء أسهل بكثير.

## مثال عملي خطوة خطوة (Practical Example)

1. عدّل ملفًا في Clone المحلي وافحص ما تغيّر بـ`git status` و`git diff`.
2. جهّز الملف (Stage) واعمل Commit برسالة واضحة: `git commit -m "fix: correct login redirect"`.
3. ادفع الـBranch إلى GitHub بـ`git push`.
4. على GitHub، افتح الـRepository واضغط رابط **commits** فوق قائمة الملفات (أو أيقونة الساعة) لترى Commit الخاص بك في أعلى القائمة.
5. اضغط رسالة الـCommit لفتح صفحته: يعرض GitHub الـDiff الكامل والصاحب والـSHA الذي يمكنك نسخه ومشاركته.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
git status                     # what changed?
git diff                       # unstaged changes, line by line
git add path/to/file           # stage one file
git commit -m "type: summary"  # save the snapshot
git log --oneline -5           # last five commits, short form
git show HEAD                  # inspect the latest commit
```

روابط الـCommits على GitHub تبدو هكذا:

```text
https://github.com/OWNER/REPO/commits/main/          history of a branch
https://github.com/OWNER/REPO/commit/<full-sha>      one specific commit
```

في الـIssues والـPull Requests، كتابة SHA أو `#123` تنشئ رابطًا تلقائيًا، وكتابة `Fixes #123` في Commit أو وصف Pull Request تغلق ذلك الـIssue عندما يندمج التعديل في الـDefault Branch.

## جرّبه على GitHub (Try it on GitHub)

تصفح تاريخ Commits في Repository هذا الدليل وافتح أي Commit لترى Diff الخاص به: [Commits on main](https://github.com/mubarak-saeed/git-github-guide-ar-en/commits/main/).

## أخطاء شائعة (Common Mistakes)

- **Commits ضخمة** تخلط تعديلات غير مترابطة: اعمل Commit لتعديل منطقي واحد في كل مرة حتى يمكن مراجعة كل واحد أو التراجع عنه (Revert) مستقلًا.
- **رسائل بلا معنى** مثل `update` أو `fix stuff`: قل ما الذي تغيّر، وعندما لا يكون واضحًا، لماذا.
- **عمل Commit لملفات مولّدة أو أسرار:** استخدم `.gitignore` لمخرجات البناء ولا تعمل Commit أبدًا لكلمات مرور أو مفاتيح.
- **بريد صاحب (Author Email) خاطئ:** لن ترتبط الـCommits بحسابك في GitHub إذا اختلف بريد Git المحلي عن المسجّل في GitHub.
- **تعديل (Amend) أو Force-Push لتاريخ مشترك:** إعادة كتابة Commits سحبها آخرون أصلًا تخلق ارتباكًا؛ احتفظ بذلك لـBranches الخاصة بك غير المشتركة.

## تمرين (Exercise)

1. اعمل تعديلين صغيرين منفصلين في Repository للتمرين واعمل Commit لكل واحد على حدة برسالة وصفية.
2. ادفع (Push)، ثم افتح صفحة الـCommits على GitHub وقارن Diff الـCommitين.
3. انسخ الـSHA القصير لأحد الـCommits والصقه في Issue جديد لترى GitHub يحوّله إلى رابط.

## المصادر الرسمية (Official References)

- [GitHub Docs: About commits](https://docs.github.com/en/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/about-commits)
- [GitHub Docs: Creating a commit with multiple authors](https://docs.github.com/en/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/creating-a-commit-with-multiple-authors)

---

[⬅ السابق: Branches](02-branches.md) · [الفهرس](README.md) · [التالي: Merge & Rebase ➡](04-merge-and-rebase.md)
