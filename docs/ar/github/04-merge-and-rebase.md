# الدرس 4: Merge & Rebase

[English version](../../en/github/04-merge-and-rebase.md)

## ما هو؟

الـ**Merge** والـ**Rebase** هما الطريقتان لدمج Branch في آخر. الـMerge يجمع التاريخين بـMerge Commit مخصص، حافظًا بالضبط متى تفرّع الـBranchan ومتى اجتمعا مجددًا. الـRebase يعيد تشغيل Commits الـBranch الخاص بك فوق الـBranch الهدف، منتجًا تاريخًا مستقيمًا خطيًا (Linear) — لكنه يعيد كتابة تلك الـCommits بـSHAs جديدة. على GitHub، يقدّم الـPull Request ثلاث طرق دمج: Merge Commit، وSquash and Merge، وRebase and Merge.

## لماذا تحتاجه؟

- الدمج (Merging) هو كيف يصل العمل المنتهي إلى `main` بأمان وقابلية تتبّع.
- الـRebasing يبقي الـBranch محدّثًا مع `main` وينتج تاريخًا نظيفًا قابلًا للقراءة.
- الاختيار المتعمد يتجنب تاريخًا متشابكًا أو، أسوأ، تاريخًا معاد كتابته يكسر Clones زملاء الفريق.

## مثال عملي خطوة خطوة (Practical Example)

1. أنهِ Feature Branch وافتح Pull Request إلى `main`.
2. إذا أبلغ GitHub عن تعارضات (Conflicts)، حدّث Branch الخاص بك أولًا: محليًا نفّذ `git fetch origin`، ثم `git rebase origin/main`، وحلّ أي تعارضات، وادفع بـ`git push --force-with-lease`.
3. عندما تنجح الفحوصات (Checks) ويُعتمد الـPull Request، اضغط القائمة المنسدلة لزر الدمج واختر طريقة: **Create a merge commit** للتاريخ الكامل، أو **Squash and merge** لطيّ الـBranch في Commit واحد، أو **Rebase and merge** لإعادة تشغيل Commits الخاصة به على `main`.
4. أكّد الدمج، ثم احذف الـBranch عندما يعرض GitHub ذلك.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Merge a branch into main locally
git switch main
git pull
git merge feature/login-page

# Rebase your branch onto the latest main
git switch feature/login-page
git fetch origin
git rebase origin/main
git push --force-with-lease    # safe force push after rewriting your own branch

# Abort a rebase that goes wrong
git rebase --abort
```

| الطريقة (Method) | نتيجة التاريخ | مناسبة لـ |
|---|---|---|
| Merge commit | بنية الـBranch محفوظة | فرق تريد قابلية تتبّع كاملة |
| Squash and merge | Commit واحد لكل Pull Request | Commits عمل جارٍ فوضوية |
| Rebase and merge | خطي (Linear)، كل Commit محفوظ | سلاسل Commits نظيفة ومصنوعة بعناية |

## جرّبه على GitHub (Try it on GitHub)

استخدم عرض المقارنة (Compare) في Repository هذا الدليل لترى كيف يختلف Branchan أو Commitan قبل الدمج: [Compare changes](https://github.com/mubarak-saeed/git-github-guide-ar-en/compare).

## أخطاء شائعة (Common Mistakes)

- **عمل Rebase لـBranch مشترك:** لا تعمل Rebase أبدًا لـCommits سحبها أشخاص آخرون؛ إنه يعيد كتابة التاريخ تحتهم. اعمل Rebase لعملك الخاص غير المشترك فقط.
- **استخدام `--force` العادي بعد Rebase:** فضّل `--force-with-lease`، الذي يرفض الكتابة فوق عمل لم تره.
- **الدمج مع فحوصات فاشلة أو تعارضات غير محلولة:** زر الدمج ليس إجراءً شكليًا؛ الفحوصات الحمراء تعني توقّف.
- **عمل Squash عندما تهم الـCommits الفردية:** الـSquashing يفقد القصة خطوة بخطوة، التي تكون أحيانًا هي الجزء القيّم.
- **ترك الـBranches تنحرف أسابيع:** ادمج أو اعمل Rebase على `main` كثيرًا حتى تبقى التعارضات صغيرة.

## تمرين (Exercise)

1. في Repository للتمرين، أنشئ Branch واعمل Commit لتعديل، وفي الوقت نفسه اعمل Commit لتعديل مختلف على `main`.
2. اعمل Rebase للـBranch على `main` وافحص النتيجة بـ`git log --oneline --graph`.
3. كرر الإعداد في Branch ثانٍ وادمجه بدلًا من ذلك؛ قارن شكلي التاريخ.

## المصادر الرسمية (Official References)

- [GitHub Docs: About pull request merges](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges)
- [GitHub Docs: About Git rebase](https://docs.github.com/en/get-started/using-git/about-git-rebase)
- [GitHub Docs: Resolving a merge conflict on GitHub](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-on-github)

---

[⬅ السابق: Commits](03-commits.md) · [الفهرس](README.md) · [التالي: Clone & Fork ➡](05-clone-and-fork.md)
