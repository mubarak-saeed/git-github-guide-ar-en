# الدرس 22: Unstaging a File — `git restore --staged`

[English version](../../en/git/22-unstaging-a-file.md)

## ما هو؟

أمر `git restore --staged <file>` يزيل تغييرات ملف من **Staging Area** ويعيدها إلى **Working Directory**. لا يُحذف شيء: تبقى تعديلاتك كما هي بالضبط على القرص؛ فقط لم تعد معلّمة بأنها «جاهزة للـCommit التالي».

فكّر فيه كالعكس التام لـ`git add` (الدرس 5).

```mermaid
flowchart LR
    A["Working Directory<br/>ملفاتك المعدّلة"] -->|"git add"| B["Staging Area"]
    B -->|"git restore --staged"| A
    B -->|"git commit"| C["History<br/>Commit جديد"]
```

## لماذا تحتاجه؟

- وضعت ملفًا في Staging Area بالخطأ — مثلًا بـ`git add .` — ولا ينتمي إلى الـCommit التالي.
- تريد تقسيم عملك إلى Commits أصغر ومنطقية: أخرج الملف غير المرتبط من Staging Area، واعمل Commit للبقية، ثم ضعه مجددًا لاحقًا.
- وضعت ملفًا في Staging Area، ثم أدركت أنك تريد مراجعته أو تعديله أكثر قبل دخوله في Commit.

## مثال عملي خطوة خطوة (Practical Example)

افترض أنك عدّلت `app.txt` (إصلاح منتهٍ) و`notes.txt` (مسودة)، ووضعت كليهما في Staging Area بالخطأ:

1. تحقق مما هو في Staging Area:

   ```bash
   git add app.txt notes.txt
   git status -s
   ```

   ```text
   M  app.txt
   M  notes.txt
   ```

   تعني `M` في العمود الأول أن الملفين في Staging Area.

2. أخرج المسودة فقط:

   ```bash
   git restore --staged notes.txt
   git status -s
   ```

   ```text
   M  app.txt
    M notes.txt
   ```

   الآن `app.txt` ما زال في Staging Area (`M `)، بينما عاد `notes.txt` تغييرًا خارج Staging Area (` M`). لم يُمسّ الملف نفسه — افتحه ومسودتك ما زالت هناك.

3. اعمل Commit لما في Staging Area فقط:

   ```bash
   git commit -m "fix: correct app output"
   ```

4. لإخراج كل شيء دفعة واحدة:

   ```bash
   git restore --staged .
   ```

   يعود كل تغيير في Staging Area إلى Working Directory، ولا يضيع شيء.

> **ملاحظة:** تستخدم الشروحات الأقدم `git reset HEAD -- <file>` لهذا. ما زال يعمل ويفعل الشيء نفسه، لكن `git restore --staged` هو الأمر الأوضح والأحدث.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git restore --staged file.txt` | إخراج ملف واحد، مع إبقاء تغييراته على القرص |
| `git restore --staged file1.txt file2.txt` | إخراج ملفات عدة دفعة واحدة |
| `git restore --staged .` | إخراج كل شيء في المجلد الحالي وما تحته |
| `git status -s` | التحقق: تغييرات Staging Area تظهر `M `، وخارجها تظهر ` M` |
| `git reset HEAD -- file.txt` | المكافئ الأقدم للإخراج من Staging Area |

## أخطاء شائعة (Common Mistakes)

- **الخوف أن الإخراج يحذف عملك:** لا يفعل. يغيّر `--staged` منطقة Staging Area فقط؛ والملف على القرص لا يُمسّ. حذف التغييرات أمر مختلف (الدرس التالي)، ويحتاج قرارك الصريح.
- **الخلط بين `git restore --staged` و`git restore`:** دون `--staged`، **يتجاهل** `git restore file.txt` تعديلاتك على ذلك الملف. خيار `--staged` هو ما يجعل أمر هذا الدرس آمنًا.
- **إخراج ملف جديد تمامًا:** إن لم يُعمل للملف Commit قط، يجعله الإخراج Untracked مجددًا (`??` في `git status -s`). هذا طبيعي — ضعه مجددًا بـ`git add` عندما تكون جاهزًا.
- **توقّع أن الإخراج يلغي Commit:** لا يستطيع. بمجرد عمل Commit للتغييرات، تحتاج `git reset` أو `git revert` (دروس لاحقة في هذا القسم).

## تمرين (Exercise)

1. في مشروع تجريبي، عدّل ملفين Tracked وضع كليهما في Staging Area بـ`git add .`.
2. شغّل `git status -s` وتأكد أن كليهما يُظهر `M ` في العمود الأول.
3. أخرج ملفًا واحدًا بـ`git restore --staged <file>` وتحقق من `git status -s` مجددًا. ما الذي تغيّر، وما الذي بقي كما هو؟
4. افتح الملف المُخرج وتأكد أن تعديلاتك ما زالت هناك.
5. ضع كل شيء مجددًا، ثم أخرج كل شيء بـ`git restore --staged .`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-restore](https://git-scm.com/docs/git-restore)
- [Pro Git: Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

---

[السابق: استعادة عمل الـStash — `git stash pop/apply`](21-restoring-stashed-work.md) · [فهرس مسار Git](README.md) · [التالي: تجاهل تغييرات ملف — `git restore`](23-discarding-file-changes.md)
