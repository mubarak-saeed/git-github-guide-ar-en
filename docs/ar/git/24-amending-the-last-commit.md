# الدرس 24: Amending the Last Commit — `git commit --amend`

[English version](../../en/git/24-amending-the-last-commit.md)

## ما هو؟

أمر `git commit --amend` يستبدل **أحدث Commit** لديك بـCommit جديد مصحّح. يمكنك استخدامه لإصلاح رسالة الـCommit، أو إضافة ملف نسيته، أو شمول إصلاح صغير — دون إنشاء Commit إضافي من نوع «oops».

تقنيًا، لا يعدّل Git الـCommit القديم: ينشئ Commit جديدًا تمامًا (بـHash جديد) وينقل الـBranch إليه. ويُهجر الـCommit القديم.

```mermaid
flowchart LR
    A["... → C1 → C2<br/>(آخر Commit)"] -->|"git commit --amend"| B["... → C1 → C2'<br/>(مصحّح، Hash جديد)"]
```

## لماذا تحتاجه؟

- عملت Commit، ثم لاحظت فورًا خطأ مطبعيًا في رسالة الـCommit.
- نسيت وضع ملف واحد ينتمي إلى الـCommit نفسه في Staging Area.
- رأيت خطأ صغيرًا في الكود الذي عملت له Commit للتو وتريد Commit واحدًا نظيفًا بدل اثنين.

## مثال عملي خطوة خطوة (Practical Example)

1. عملت Commit لميزة، ثم أدركت أن سطرًا ناقص:

   ```bash
   git add feature.txt
   git commit -m "feat: add feature"
   ```

2. أضف السطر الناقص، وضعه في Staging Area، وعدّل — مع إبقاء الرسالة نفسها:

   ```bash
   git add feature.txt
   git commit --amend --no-edit
   ```

   تعني `--no-edit` «إبقاء الرسالة الموجودة». ما زال `git log --oneline` يُظهر Commit ميزة واحدًا، يحتوي الآن الجزأين.

3. لإصلاح الرسالة فقط، عدّل برسالة جديدة:

   ```bash
   git commit --amend -m "feat: add complete feature"
   ```

   دون `-m` ودون `--no-edit`، يفتح Git محرّرك بالرسالة الحالية لتعدّلها.

4. إن كان للـCommit المؤلف الخطأ (مثلًا، عملت Commit قبل إعداد اسمك وبريدك)، أصلحه أثناء التعديل:

   ```bash
   git commit --amend --reset-author --no-edit
   ```

> ⚠️ **تحذير — لا تعدّل أبدًا Commit منشورًا.** إن كنت دفعت الـCommit أصلًا وقد يكون آخرون سحبوه، فالتعديل يعيد كتابة الـHistory: سيتباعد الـBranch الخاص بك والخاص بهم، وسيتطلب الدفع Force Push. عدّل فقط الـCommits الموجودة على جهازك وحده. ولـCommit منشور، استخدم `git revert` (الدرس 28).

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git commit --amend` | تعديل آخر Commit، مع تعديل رسالته في المحرّر |
| `git commit --amend --no-edit` | تعديل آخر Commit، مع إبقاء رسالته |
| `git commit --amend -m "new message"` | تعديل آخر Commit برسالة جديدة |
| `git commit --amend --reset-author --no-edit` | التعديل وإعادة تعيين المؤلف إلى هويتك المُعدّة |
| `git log --oneline` | التحقق أنه ما زال Commit واحدًا مصحّحًا بالضبط |

## أخطاء شائعة (Common Mistakes)

- **تعديل Commit دفعته أصلًا:** هذا يعيد كتابة History منشور ويجبر كل شخص آخر على التوفيق بين Branches متباعدة. عدّل فقط الـCommits المحلية غير المدفوعة.
- **نسيان وضع الإصلاح في Staging Area أولًا:** يشمل `--amend` ما في Staging Area فقط، كـCommit عادي تمامًا. ضع الملف المنسي بـ`git add` قبل التعديل.
- **محاولة تعديل Commit أقدم:** يمسّ `--amend` **آخر** Commit فقط دائمًا. تغيير Commits أقدم يحتاج Interactive Rebase (الدرس 17).
- **الظن أن الـCommit القديم يُعدّل في مكانه:** يُستبدل بـCommit جديد بـHash جديد. إن عدّلت بالخطأ، يمكن عادة العثور على الـCommit القديم مجددًا بـ`git reflog` (الدرس 29).

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ `feature.txt`، وضعه في Staging Area، واعمل له Commit برسالة غامضة عمدًا مثل `"update"`.
2. أضف سطرًا آخر إلى الملف، وضعه في Staging Area، وشغّل `git commit --amend --no-edit`. تحقق من `git log --oneline` — كم Commit يوجد؟
3. أصلح الرسالة بـ`git commit --amend -m "feat: add feature"` وتأكد بـ`git log -1`.
4. لاحظ Hash الـCommit قبل التعديل وبعده. ما الذي تغيّر، ولماذا؟

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Pro Git: Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

---

[السابق: تجاهل تغييرات ملف — `git restore`](23-discarding-file-changes.md) · [فهرس مسار Git](README.md) · [التالي: Soft Reset — `git reset --soft`](25-soft-reset.md)
