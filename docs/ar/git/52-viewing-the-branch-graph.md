# الدرس 52: Viewing the Branch Graph

[English version](../../en/git/52-viewing-the-branch-graph.md)

## ما هو؟

أمر `git log --graph` يرسم History كرسم ASCII ‏(Graph): كل Commit علامة `*`، وخطوط تصل Commits بآبائها (Parents)، فتصبح Branches المنقسمة والمدموجة مرئية. ومع `--oneline` و`--all` و`--decorate`، هو الصورة القياسية بأمر واحد لـRepository.

- `--graph` يرسم الخطوط.
- `--oneline` يبقي سطرًا واحدًا لكل Commit.
- `--all` يشمل كل Branch، لا الحالي فقط.
- `--decorate` يوسم Commits بأسماء Branches وTags، مثل `(HEAD -> main)`.

```mermaid
flowchart LR
    A["git log --graph --oneline<br/>--all --decorate"] --> B["ASCII Graph:<br/>* Commits، وخطوط | و/،<br/>ووسوم (Branch)"]
```

## لماذا تحتاجه؟

- لترى كيف انقسمت Branches وتباعدت ودُمجت، قبل Merge أو Rebase.
- للتأكد أين يشير `HEAD` وكل Branch وكل Tag حاليًا.
- لفهم لماذا نطاق مثل `main..feature` (الدرس السابق) يحتوي Commits التي يحتويها.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن عند `feature` و`main` كلٌّ Commit واحد بعد الانقسام، كما في الدرس السابق.

1. ارسم Graph كله:

   ```bash
   git log --graph --oneline --all --decorate
   ```

   ```text
   * 1c2dedc (feature) feat: add feature line
   | * 341c725 (HEAD -> main) docs: update manual on main
   |/
   * 3a63a77 docs: clarify TODO wording
   * 9a3b8c7 docs: rename guide to manual
   * f718860 refactor: rename login to signin
   * 1aa91f9 feat: add app and guide
   ```

   اقرأه من الأعلى إلى الأسفل، الأحدث أولًا. عمود `|` هو خط `feature` مستمرًا إلى الأسفل بينما Commit الخاص بـ`main` معروض في العمود الثاني؛ و`|/` حيث يجتمع الخطان عائدين عند نقطة الانقسام، `3a63a77`.

2. بعد دمج `feature` في `main` بـMerge Commit، يعرض Graph شكل المعيّن (Diamond):

   ```bash
   git log --graph --oneline --all --decorate
   ```

   ```text
   *   10624c8 (HEAD -> main) merge: feature into main
   |\
   | * 1c2dedc (feature) feat: add feature line
   * | 341c725 docs: update manual on main
   |/
   * 3a63a77 docs: clarify TODO wording
   ```

   ‏`|\\` يعرض أن Merge Commit عنده أبوان: Commit السابق لـ`main` تحته، وCommit الخاص بـ`feature` في العمود الثاني.

3. حدّد Graph بـBranches مسماة بدل كل شيء:

   ```bash
   git log --graph --oneline --decorate main feature
   ```

4. اعرض فقط خط First-parent لـ`main` — المسار الذي جُلبت Merges إليه، متخطيًا Commits الداخلية للـBranches الجانبية:

   ```bash
   git log --graph --oneline --first-parent main
   ```

   ```text
   * 341c725 docs: update manual on main
   * 3a63a77 docs: clarify TODO wording
   * 9a3b8c7 docs: rename guide to manual
   * f718860 refactor: rename login to signin
   * 1aa91f9 feat: add app and guide
   ```

5. اعرض فقط Commits التي تحمل وسم Branch أو Tag، لرؤية المعالم:

   ```bash
   git log --graph --oneline --all --decorate --simplify-by-decoration
   ```

6. حدّد Graph طويلًا بأحدث Commits:

   ```bash
   git log --graph --oneline --all --decorate -n 10
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git log --graph --oneline --all --decorate` | Branch Graph كامل مع الوسوم |
| `git log --graph --oneline --decorate main feature` | Graph لBranchين مسميين |
| `git log --graph --oneline --first-parent main` | خط First-parent لـ`main` فقط |
| `git log --graph --oneline --all --decorate -n 10` | أحدث 10 Commits في Graph |
| `git log --graph --oneline --all --decorate --simplify-by-decoration` | Commits الموسومة فقط (Branches/Tags) |
| `git log --graph --all --decorate` | Graph مع تفاصيل Commit كاملة |

## أخطاء شائعة (Common Mistakes)

- **نسيان `--all`:** دونه، يعرض Graph فقط History الذي يمكن الوصول إليه من `HEAD`، فتبدو Branches أخرى مختفية.
- **نسيان `--decorate`:** دون وسوم ترى الشكل لكن لا أي Commit يشير إليه كل Branch.
- **قراءة Graph من الأسفل إلى الأعلى:** هو الأحدث أولًا، مثل كل `git log`. نقطة الانقسام *تحت* Commits الخاصة بـBranch.
- **توقّع خط مستقيم بعد Merge:** Merge Commit ينشئ معيّن `|\\` … `|/`. خط مستقيم يعني أن Merge كان Fast-forward أو أن History عمل له Rebase.
- **استخدام Graph على History ضخم دون حد:** أضف `-n` أو اسم Branch لإبقائه مقروءًا؛ اضغط `q` لمغادرة Pager.

## تمرين (Exercise)

1. في Repository عنده Branchين على الأقل، شغّل `git log --graph --oneline --all --decorate` وجد أين انقسم الـBranchين.
2. ادمج Branch في الآخر بـ`--no-ff`، ثم ارسم Graph من جديد وجد معيّن Merge.
3. قارن بـ`--first-parent` على `main` ولاحظ أي Commits اختفت.
4. شغّل Graph دون `--all` واشرح ما المفقود.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Pro Git: Viewing the Commit History](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)

---

[السابق: مقارنة Branches أو Commits](51-comparing-branches-or-commits.md) · [فهرس مسار Git](README.md) · [التالي: إحصائيات التغييرات — `git diff --stat`](53-change-statistics.md)
