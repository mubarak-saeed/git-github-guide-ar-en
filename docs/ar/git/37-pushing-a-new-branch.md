# الدرس 37: Pushing a New Branch — `git push -u origin branch`

[English version](../../en/git/37-pushing-a-new-branch.md)

## ما هو؟

Branch تنشئه محليًا يوجد على جهازك فقط. ولنشره — من أجل Pull Request، أو ليجرّبه زميل، أو كنسخة احتياطية (Backup) — تدفعه إلى Remote، فينشئ Branch بنفس الاسم هناك.

أول Push لBranch يستخدم خيار `-u` (اختصار `--set-upstream`):

```bash
git push -u origin feature/login
```

هذا يفعل شيئين دفعة واحدة: ينشئ `feature/login` على `origin`، ويسجّل `origin/feature/login` كـ**Upstream** لBranch المحلي عندك. ومن بعدها، يعرف `git push` و`git pull` وحدهما على ذلك Branch أين يذهبان (الدرس 39).

```mermaid
flowchart LR
    A["Local feature/login<br/>على جهازك فقط"] -->|"git push -u origin feature/login"| B["origin/feature/login<br/>منشور + Upstream محدّد"]
    B -.->|"لاحقًا: git push / git pull وحدهما"| A
```

## لماذا تحتاجه؟

- لفتح Pull Request: GitHub لا يستطيع مراجعة إلا Branch موجود على Remote.
- لمشاركة عمل قيد التنفيذ مع زميل أو أخذ ملاحظات قبل Merge.
- لعمل نسخة احتياطية من Branch استثمرت فيه أيامًا، بدل إبقاء النسخة الوحيدة محليًا.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: أنشئ Branch واعمل Commit عليه

```bash
git switch -c feature/login
git add login.txt
git commit -m "feat: login page"
```

### الخطوة 2: جرّب Push وحده — واقرأ التلميح (Hint)

```bash
git push
```

```text
fatal: The current branch feature/login has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin feature/login
```

يرفض Git لأنه لا يعرف بعد أي Remote Branch ينتمي إليه هذا Local Branch — ويطبع الأمر الدقيق الذي يصلح ذلك.

### الخطوة 3: ادفع بـ`-u`

```bash
git push -u origin feature/login
```

```text
To https://github.com/username/repository.git
 * [new branch]      feature/login -> feature/login
branch 'feature/login' set up to track 'origin/feature/login'.
```

‏`[new branch]` يؤكد أن Branch أُنشئ على Remote، والسطر الأخير يؤكد رابط Upstream. وعلى GitHub، يجعل هذا Push الـBranch يظهر أيضًا مع تنبيه **Compare & pull request**.

### الخطوة 4: تحقق، ثم استخدم Push وحده

```bash
git branch -vv
```

```text
* feature/login 9656198 [origin/feature/login] feat: login page
  main          6152013 [origin/main] Merge branch 'main'
```

جزء `[origin/feature/login]` هو Upstream. اعمل Commit لعمل إضافي وانشره بـ`git push` وحده — دون حاجة لاسم Remote أو Branch:

```bash
git commit -am "fix: login validation"
git push
```

### عرض ما على Remote (Listing What Is on the Remote)

```bash
git ls-remote --heads origin
git branch -r
```

أمر `git ls-remote` يسأل Remote مباشرة أي Branches عنده؛ و`git branch -r` يعرض سجلاتك المحلية لها، المحدّثة بـ`git fetch`.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git switch -c feature/login` | إنشاء Local Branch جديد والتنقل إليه |
| `git push -u origin feature/login` | نشر Branch وتحديد Upstream الخاص به |
| `git push --set-upstream origin feature/login` | نفس الشيء، مكتوبًا كاملًا |
| `git push` | Push لاحق لنفس Branch، بعد تحديد Upstream |
| `git branch -vv` | عرض كل Local Branch وUpstream الخاص به |
| `git branch -r` | عرض Remote-tracking Branches من آخر Fetch |
| `git ls-remote --heads origin` | سؤال Remote أي Branches عنده فعلًا |

## أخطاء شائعة (Common Mistakes)

- **نسيان `-u` في أول Push:** ‏`git push origin feature/login` ينشر Branch لكن لا يحدّد Upstream، فيبقى `git push` و`git pull` وحدهما يفشلان حتى تضيفه. فضّل `git push -u origin <branch>` في المرة الأولى.
- **دفع `main` بالصدفة:** إذا نسيت التنقل إلى Feature Branch عندك، تهبط Commits عندك على `main`. تحقق بـ`git status -sb` — سطره الأول يسمّي Branch الحالي — قبل الدفع.
- **توقّع أن يرى الزملاء Branch فورًا في Clone عندهم:** يرونه بعد `git fetch`، باسم `origin/feature/login`.
- **إعادة تسمية Local Branch بعد النشر:** Remote Branch يبقى بالاسم القديم. ادفع الاسم الجديد بـ`-u`، ثم احذف Remote Branch القديم (الدرس التالي).
- **افتراض أن دفع Branch يدمجه:** النشر يجعل Branch متاحًا فقط. Merge ما زال يحدث عبر Merge أو Pull Request.

## تمرين (Exercise)

1. في Repository تجريبي، أنشئ `feature/profile`، واعمل Commit لملف عليه، وشغّل `git push` وحده. اقرأ التلميح الذي يطبعه Git.
2. انشره بـ`git push -u origin feature/profile` وتحقق بـ`git branch -vv` و`git ls-remote --heads origin`.
3. أضف Commit آخر وانشره بـ`git push` وحده.
4. في Clone ثانٍ، شغّل `git fetch` وتأكد أن `origin/feature/profile` يظهر في `git branch -r`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Pro Git: Remote Branches](https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches)

---

[السابق: دفع التغييرات — `git push`](36-pushing-changes.md) · [فهرس مسار Git](README.md) · [التالي: حذف Remote Branch](38-deleting-a-remote-branch.md)
