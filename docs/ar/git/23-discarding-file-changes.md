# الدرس 23: Discarding File Changes — `git restore`

[English version](../../en/git/23-discarding-file-changes.md)

## ما هو؟

أمر `git restore <file>` يرمي تعديلاتك غير المحفوظة في Commit على ملف Tracked ويعيد النسخة من آخر Commit (بدقة أكبر، من Staging Area، التي تطابق آخر Commit عادة).

> ⚠️ **تحذير — هذا مدمّر.** التعديلات المرمية **تضيع**. لم يُعمل لها Commit قط، فليس لدى Git نسخة منها ولا يوجد تراجع. اقرأ Diff الملف قبل رميه.

```mermaid
flowchart LR
    A["آخر Commit<br/>النسخة المحفوظة"] -->|"git restore file.txt"| B["Working Directory<br/>تعديلات استُبدلت بالنسخة المحفوظة"]
    C["تعديلاتك غير المحفوظة في Commit"] -.->|"تُرمى للأبد"| D["🗑"]
```

## لماذا تحتاجه؟

- تجربة ساءت وتريد الملف عائدًا كما كان بالضبط عند آخر Commit.
- عدّلت ملفًا بالخطأ (تغيير عابر، بحث واستبدال خاطئ) وتريد نسخة نظيفة.
- تريد بدء ملف من جديد من حالة معروفة الجودة بدل فك تعديلات سيئة يدويًا.

## مثال عملي خطوة خطوة (Practical Example)

1. عملت تعديلات على `app.txt` لم تعد تريدها. أولًا، **انظر ما أنت على وشك فقدانه**:

   ```bash
   git diff -- app.txt
   ```

2. إن كنت متأكدًا، ارمِ التعديلات:

   ```bash
   git restore app.txt
   git status -s
   ```

   لم يعد الملف يظهر في `git status`: يطابق آخر Commit مجددًا، والتعديلات ضاعت.

3. لرمي التغييرات في **كل** الملفات الـTracked دفعة واحدة:

   ```bash
   git restore .
   ```

   > ⚠️ **تحذير:** يرمي `git restore .` كل تعديل غير محفوظ في Commit في المجلد الحالي وما تحته، دون تأكيد ودون تراجع. شغّل `git status` و`git diff` أولًا.

4. لاستعادة ملف كما كان في **Commit أقدم** (بدل الأحدث):

   ```bash
   git restore --source=HEAD~1 -- app.txt
   ```

   ينسخ هذا محتوى الملف من الـCommit السابق إلى Working Directory كتغيير خارج Staging Area. راجعه بـ`git diff`، ثم إما اعمل له Commit أو ارمه بـ`git restore app.txt`.

5. إن كان تغيير في **Staging Area** وتريد رميه بالكامل، أخرجه وارمه في خطوة واحدة:

   ```bash
   git restore --staged --worktree app.txt
   ```

   > ⚠️ **تحذير:** يحذف هذا نسخة Staging Area ونسخة Working Directory من تعديلاتك معًا.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git diff -- file.txt` | مراجعة التعديلات قبل رميها |
| `git restore file.txt` | رمي تعديلات غير محفوظة في Commit على ملف واحد |
| `git restore file1.txt file2.txt` | رمي تعديلات على ملفات عدة |
| `git restore .` | رمي كل التعديلات غير المحفوظة في Commit هنا وما تحت |
| `git restore --source=HEAD~1 -- file.txt` | نسخ نسخة الملف من Commit أقدم |
| `git restore --staged --worktree file.txt` | رمي تعديلات Staging Area وخارجها معًا |

## أخطاء شائعة (Common Mistakes)

- **الرمي دون مراجعة:** بمجرد الاستعادة، لا يمكن استرداد التعديلات غير المحفوظة في Commit — ولا حتى بـ`git reflog`، لأنها لم تدخل في Commit قط. شغّل دائمًا `git diff` أولًا؛ وإن شككت، احفظ العمل بـStash بدلًا من ذلك (الدرس 20).
- **توقّع أن `git restore` يحذف الملفات الـUntracked:** يؤثر على الملفات الـTracked فقط. الملفات الجديدة الـUntracked (`??`) لا تُمسّ؛ إزالتها هي `git clean` (الدرس 30).
- **استعادة ملف في Staging Area والتساؤل لماذا لم يتغير شيء:** يستعيد `git restore file.txt` العادي من Staging Area، فيبقى التغيير في Staging Area. أخرجه أولًا (الدرس السابق) أو استخدم `--staged --worktree`.
- **الخلط بين `git restore` و`git restore --staged`:** دون `--staged` تُحذف تعديلاتك؛ ومع `--staged` تُزال علامة Staging Area فقط وتبقى التعديلات.

## تمرين (Exercise)

1. في مشروع تجريبي، عدّل ملفًا Tracked واعرض التغيير بـ`git diff`.
2. ارمه بـ`git restore <file>` وتأكد أن `git status` نظيف وأن الملف يطابق آخر Commit.
3. عدّل ملفين، ثم ارمِ كليهما بـ`git restore .`.
4. أنشئ ملفًا Untracked جديدًا، وشغّل `git restore .`، وتأكد أن الملف الجديد ما زال هناك. لماذا؟
5. استخدم `git restore --source=HEAD~1 -- <file>` لإعادة نسخة أقدم، وراجعها، ثم ارمها مجددًا.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-restore](https://git-scm.com/docs/git-restore)
- [Pro Git: Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

---

[السابق: إخراج ملف من Staging Area — `git restore --staged`](22-unstaging-a-file.md) · [فهرس مسار Git](README.md) · [التالي: تعديل آخر Commit — `git commit --amend`](24-amending-the-last-commit.md)
