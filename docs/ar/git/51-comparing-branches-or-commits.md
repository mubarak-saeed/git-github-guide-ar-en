# الدرس 51: Comparing Branches or Commits

[English version](../../en/git/51-comparing-branches-or-commits.md)

## ما هو؟

أمر `git diff` يقارن نقطتين في History، و`git log` مع نطاق (Range) يعرض Commits بينهما. المفتاح هو كتابة النطاق:

- `A..B` (نقطتان): لـ`git log`، Commits في `B` وليست في `A`. ولـ`git diff`، الفرق المباشر بين النسختين.
- `A...B` (ثلاث نقاط): لـ`git diff`، الفرق بين Merge Base (السلف المشترك) و`B` — بمعنى آخر، فقط ما غيّره `B` نفسه منذ انقسم الـBranchين.

```mermaid
flowchart LR
    Base["Merge Base<br/>3a63a77"] --> Main["main<br/>docs: update manual"]
    Base --> Feature["feature<br/>feat: add feature line"]
    Main -. "git diff main..feature<br/>فرق مباشر بين النسختين" .-> Feature
    Base -. "git diff main...feature<br/>تغييرات feature نفسه فقط" .-> Feature
```

## لماذا تحتاجه؟

- لمراجعة ما سيجلبه Branch قبل دمجه.
- لترى أي Commits عندك وليست عند Branch آخر، والعكس.
- للتحقق كم Branch عندك متقدم أو متأخر.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن `main` و`feature` انقسما من Commit مشترك. على `feature`، اكتسب `src/app.txt` سطرًا وأُضيف `src/feature.txt`. وعلى `main`، اكتسب `docs/manual.md` سطرًا.

1. اعرض Commits التي عند `feature` وليست عند `main`:

   ```bash
   git log --oneline main..feature
   ```

   ```text
   1c2dedc feat: add feature line
   ```

   والعكس — ما عند `main` وليس عند `feature`:

   ```bash
   git log --oneline feature..main
   ```

   ```text
   341c725 docs: update manual on main
   ```

2. قارن النسختين مباشرة (نقطتان):

   ```bash
   git diff --stat main..feature
   ```

   ```text
    docs/manual.md  | 1 -
    src/app.txt     | 1 +
    src/feature.txt | 1 +
    3 files changed, 2 insertions(+), 1 deletion(-)
   ```

   لاحظ `docs/manual.md | 1 -`: بالذهاب من `main` إلى `feature`، السطر المضاف على `main` يظهر كحذف، لأن `feature` ليس عنده. هذا الفرق المباشر، لا "ماذا فعل feature".

3. قارن فقط ما غيّره `feature` منذ الانقسام (ثلاث نقاط):

   ```bash
   git diff --stat main...feature
   ```

   ```text
    src/app.txt     | 1 +
    src/feature.txt | 1 +
    2 files changed, 2 insertions(+)
   ```

   هذه هي النظرة التي تريدها عادة قبل Merge أو فتح Pull Request. والسلف المشترك الذي يقارن منه هو Merge Base:

   ```bash
   git merge-base main feature
   git log --oneline -1 $(git merge-base main feature)
   ```

4. قارن أي Commitين بنفس الطريقة، مثلًا آخر اثنين:

   ```bash
   git diff HEAD~1 HEAD
   ```

   ```text
   diff --git a/docs/manual.md b/docs/manual.md
   index 293c08b..c1899ab 100644
   --- a/docs/manual.md
   +++ b/docs/manual.md
   @@ -3,3 +3,4 @@ welcome
    common line one
    common line two
    common line three
   +main update
   ```

5. عدّ كم يبعد الـBranchين:

   ```bash
   git rev-list --left-right --count main...feature
   ```

   ```text
   1	1
   ```

   ‏`main` متقدم Commit واحدًا عن نقطة الانقسام، و`feature` متقدم Commit واحدًا — لا يحتوي أيهما الآخر.

6. اعرض الملفات المتغيرة مع أحرف حالتها:

   ```bash
   git diff --name-status main..feature
   ```

   ```text
   M	docs/manual.md
   M	src/app.txt
   A	src/feature.txt
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git log --oneline main..feature` | Commits في `feature` وليست في `main` |
| `git log --oneline feature..main` | Commits في `main` وليست في `feature` |
| `git diff main..feature` | الفرق المباشر بين النسختين |
| `git diff main...feature` | ما غيّره `feature` منذ Merge Base |
| `git diff --stat main...feature` | نفس الشيء، كملخص ملفات |
| `git diff HEAD~1 HEAD` | الفرق بين آخر Commitين |
| `git diff --name-status main..feature` | الملفات المتغيرة مع الحالة (A/M/D) |
| `git merge-base main feature` | Commit السلف المشترك |
| `git rev-list --left-right --count main...feature` | كم Commit كل طرف متقدم |

## أخطاء شائعة (Common Mistakes)

- **قراءة Diff ‏`main..feature` كـ"ماذا فعل feature":** Diff النقطتين يعرض أيضًا تغييرات `main` نفسه بالعكس، مثل سطر `docs/manual.md | 1 -` أعلاه. استخدم ثلاث نقاط لمراجعة Branch.
- **تبديل الترتيب:** ‏`git diff feature..main` هو عكس `git diff main..feature` بالضبط — الإضافات تصبح حذوفًا. الاسم الأول هو طرف "من".
- **الخلط بين نطاقات `log` ونطاقات `diff`:** ‏`git log main..feature` و`git log main...feature` مجموعتا Commits مختلفتان (Log ثلاث النقاط يعرض الطرفين). أما لـ`git diff`، فثلاث نقاط تعني "من Merge Base".
- **المقارنة بـBranch قديم:** إذا تحرك `main` على Remote، اعمل Fetch أولًا، وإلا ستقارن بنسخة قديمة.
- **الظن أن المقارنة تغيّر شيئًا:** ‏`git diff` و`git log` و`git merge-base` كلها للقراءة فقط.

## تمرين (Exercise)

1. أنشئ Branch، واعمل Commit لتغيير عليه، ثم اعمل Commit لتغيير مختلف على `main`.
2. اعرض Commits كل طرف بـ`git log --oneline main..feature` و`git log --oneline feature..main`.
3. قارن `git diff --stat main..feature` بـ`git diff --stat main...feature` واشرح الفرق.
4. شغّل `git rev-list --left-right --count main...feature` وتحقق من الأرقام مقابل Logs.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-diff](https://git-scm.com/docs/git-diff)
- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Git documentation: git-merge-base](https://git-scm.com/docs/git-merge-base)
- [Git documentation: git-rev-list](https://git-scm.com/docs/git-rev-list)

---

[السابق: History ملف محدد](50-history-of-a-specific-file.md) · [فهرس مسار Git](README.md) · [التالي: عرض Branch Graph](52-viewing-the-branch-graph.md)
