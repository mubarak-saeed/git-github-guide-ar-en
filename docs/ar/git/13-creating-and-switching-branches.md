# الدرس 13: Creating and Switching Branches — `git branch` و`git switch`

[English version](../../en/git/13-creating-and-switching-branches.md)

## ما هو؟

الـBranch مؤشر (Pointer) قابل للحركة يشير إلى Commit. إنشاء Branch لا ينسخ ملفاتك؛ بل يضيف اسمًا جديدًا يشير إلى الـCommit الحالي فقط. وعندما تعمل Commit وأنت على Branch، يتحرك مؤشر ذلك الـBranch إلى الأمام، وتبقى الـBranches الأخرى حيث كانت.

- `git branch` يعرض الـBranches وينشئها ويعيد تسميتها ويحذفها.
- `git switch` ينقلك من Branch إلى آخر، ويحدّث الملفات في مجلدك لتطابق ذلك الـBranch.

```mermaid
flowchart LR
    C1["Commit 1"] --> C2["Commit 2"]
    C2 --> M["main"]
    C2 --> F["feature/login"]
    F --> C3["Commit 3<br/>(على feature/login فقط)"]
```

## لماذا تحتاجه؟

- لبناء ميزة (Feature) جديدة أو إصلاح خطأ (Bug) دون المساس بالكود المستقر على `main`.
- للعمل على مهام عدة بالتوازي والتنقل بينها.
- للتجربة بأمان: إن فشلت الفكرة، احذف الـBranch ولن يتغير شيء على `main`.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن لديك Repository فيه Commit واحد على الأقل على `main`.

1. اعرض الـBranches الموجودة. علامة `*` تشير إلى الـBranch الذي أنت عليه:

   ```bash
   git branch
   ```

   ```text
   * main
   ```

2. أنشئ Branch وانتقل إليه في خطوة واحدة:

   ```bash
   git switch -c feature/login
   ```

   ```text
   Switched to a new branch 'feature/login'
   ```

   خيار `-c` يعني «create». وبدونه، `git switch feature/login` ينتقل فقط إلى Branch موجود أصلًا. ويمكنك أيضًا إنشاء Branch دون الانتقال إليه بـ`git branch feature/login`.

3. اعمل واعمل Commit كالمعتاد. الـCommits الجديدة تخص `feature/login` فقط:

   ```bash
   echo "login page" > login.txt
   git add login.txt
   git commit -m "feat: add login page"
   ```

4. ارجع إلى `main`. لاحظ أن `login.txt` يختفي من مجلدك، لأنه غير موجود على `main` بعد:

   ```bash
   git switch main
   ```

   وللعودة إلى الـBranch الذي كنت عليه قبل ذلك، استخدم شرطة:

   ```bash
   git switch -
   ```

5. اعرض الـBranches مع أحدث Commit لكل منها:

   ```bash
   git branch -vv
   ```

6. أعد تسمية Branch:

   ```bash
   git branch -m feature/login feature/sign-in
   ```

7. احذف Branch دُمج عمله أصلًا. يرفض Git حذف Branch فيه Commits غير مدمجة، وهذا يحميك من فقدان العمل:

   ```bash
   git branch -d feature/sign-in
   ```

   وإن كنت متأكدًا أن العمل غير لازم، افرض الحذف بـ`git branch -D feature/sign-in`.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git branch` | عرض الـBranches المحلية؛ `*` هو الحالي |
| `git branch -a` | عرض الـBranches المحلية وRemote-tracking |
| `git branch -vv` | عرض الـBranches مع أحدث Commit لكل منها |
| `git branch feature/login` | إنشاء Branch دون الانتقال إليه |
| `git switch feature/login` | الانتقال إلى Branch موجود |
| `git switch -c feature/login` | إنشاء Branch والانتقال إليه |
| `git switch -` | العودة إلى الـBranch السابق |
| `git branch --show-current` | طباعة اسم الـBranch الحالي |
| `git branch -m old new` | إعادة تسمية Branch |
| `git branch -d feature/login` | حذف Branch مدمج |
| `git branch -D feature/login` | فرض حذف Branch حتى لو لم يكن مدمجًا |
| `git branch --merged` | الـBranches المدمجة أصلًا في الحالي |
| `git branch --no-merged` | الـBranches غير المدمجة بعد في الحالي |

## أخطاء شائعة (Common Mistakes)

- **الانتقال إلى Branch غير موجود:** يفشل `git switch nope` برسالة `fatal: invalid reference: nope`. أنشئه أولًا بـ`git switch -c nope`. ولاحظ أن `git switch -c` باسم موجود أصلًا يفشل أيضًا: `fatal: a branch named 'main' already exists`.
- **عمل Commit على الـBranch الخطأ:** تحقق أين أنت بـ`git branch --show-current` (أو `git status`) قبل الـCommit، خصوصًا قبل بدء عمل جديد.
- **تغييرات غير محفوظة في Commit تمنع الانتقال:** إن كانت تغييراتك المحلية ستُستبدل بالانتقال، يرفض Git برسالة `error: Your local changes to the following files would be overwritten by checkout` ويطلب منك عمل Commit أو Stash لها أولًا. أما التغييرات التي لا تتعارض فتنتقل معك ببساطة إلى الـBranch الآخر.
- **حذف الـBranch الذي أنت عليه:** يرفض Git برسالة `error: cannot delete branch 'main' used by worktree`. انتقل إلى Branch آخر أولًا.
- **استخدام `-D` بلا حذر:** خيار `-d` آمن لأنه يحذف الـBranches المدمجة فقط. أما `-D` فيحذف حتى العمل غير المدمج؛ وقد تبقى الـCommits قابلة للاسترداد لفترة عبر Reflog (درس لاحق)، لكن لا تعتمد على ذلك.
- **الخلط بين `git switch` والأمر الأقدم `git checkout`:** ما زال `git checkout` يعمل ويفعل مهام عدة (التنقل بين الـBranches واستعادة الملفات). أما `git switch` فأُضيف ليفعل مهمة الـBranch فقط، ما يجعله أوضح وأكثر أمانًا.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ Branch باسم `feature/profile` وانتقل إليه بـ`git switch -c`.
2. أضف ملفًا واعمل له Commit، ثم ارجع إلى `main` وتأكد أن الملف اختفى من مجلدك.
3. ارجع بـ`git switch -`، ثم اعرض الـBranches بـ`git branch -vv`.
4. أعد تسمية الـBranch بـ`git branch -m`، ثم جرّب حذفه بـ`git branch -d` وأنت على `main` واقرأ رسالة رفض Git.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-branch](https://git-scm.com/docs/git-branch)
- [Git documentation: git-switch](https://git-scm.com/docs/git-switch)
- [Pro Git: Branches in a Nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)

---

[السابق: حذف ونقل الملفات — `git rm` و`git mv`](12-removing-and-moving-files.md) · [فهرس مسار Git](README.md) · [التالي: دمج الـBranches — `git merge`](14-merging-branches.md)
