# الدرس 12: Removing and Moving Files — `git rm` و`git mv`

[English version](../../en/git/12-removing-and-moving-files.md)

## ما هو؟

- `git rm` يحذف ملفًا Tracked من المشروع (Project) ومن Git معًا، ويضع الحذف (Deletion) في Staging Area للـCommit التالي.
- `git mv` ينقل ملفًا Tracked أو يعيد تسميته، ويضع النقل (Move) في Staging Area للـCommit التالي.

بمعنى آخر: كل أمر منهما يفعل خطوتين في خطوة واحدة: تغيير الملف (File) على القرص (Disk)، ووضع التغيير في Staging Area.

```mermaid
flowchart LR
    A["git rm old.txt"] --> B["حذف من القرص<br/>+ Staging للحذف"]
    C["git mv old.txt new.txt"] --> D["نقل على القرص<br/>+ Staging للنقل"]
    B --> E["git commit"]
    D --> E
```

## لماذا تحتاجه؟

- لحذف ملفات لم تعد لازمة بطريقة نظيفة يفهمها Git ويسجّلها في History.
- لإخراج ملف من Tracking دخل بالخطأ في Commit، مثل `.env`، مع بقائه على جهازك.
- لإعادة تسمية ملف أو نقله إلى مجلد آخر مع بقاء History الخاص به متصلًا عند البحث بـ`git log --follow`.

## مثال عملي خطوة خطوة (Practical Example)

### Removing a File

1. احذف الملف:

   ```bash
   git rm old.txt
   ```

   سيختفي الملف من مجلدك، وسيظهر الحذف في Staging Area عند تشغيل `git status` بحالة `deleted`.

2. اعمل Commit للحذف:

   ```bash
   git commit -m "chore: remove old file"
   ```

   الحذف لا يصبح جزءًا من History إلا بعد Commit. وقبل ذلك يمكنك التراجع عنه بأدوات درس Restore لاحقًا.

3. لحذف مجلد كامل بملفاته الـTracked:

   ```bash
   git rm -r docs/
   ```

   وللتجربة دون تنفيذ فعلي أضف `-n`:

   ```bash
   git rm -r -n docs/
   ```

### Untracking a File Without Deleting It

إذا دخل `.env` في Commit بالخطأ وتريد بقاءه على جهازك فقط:

```bash
git rm --cached .env
echo ".env" >> .gitignore
git add .gitignore
git commit -m "chore: stop tracking env file"
```

خيار `--cached` يزيل الملف من الـIndex (Staging Area) فقط ويبقيه على القرص، فيخرج من Tracking بعد Commit التالي. وإضافته إلى `.gitignore` (الدرس السابق) تمنع عودته. وتذكّر: النسخ القديمة تبقى في Commits السابقة، فغيّر أي سرّ كان فيه.

### Moving or Renaming a File

1. أعد تسمية ملف:

   ```bash
   git mv app.txt main.txt
   ```

2. أو انقله إلى مجلد موجود:

   ```bash
   git mv docs/guide.md notes/
   ```

   مجلد الوجهة `notes/` يجب أن يكون موجودًا قبل النقل.

3. تحقق واعمل Commit:

   ```bash
   git status
   git commit -m "refactor: rename app and move guide"
   ```

   سيُظهر `git status` النقل بحالة `renamed: app.txt -> main.txt`.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git rm file.txt` | حذف ملف من القرص ومن Git ووضع الحذف في Staging Area |
| `git rm -r folder/` | حذف مجلد بكل ملفاته الـTracked |
| `git rm -n file.txt` | تجربة الحذف دون تنفيذ |
| `git rm --cached .env` | إخراج الملف من Tracking مع بقائه على القرص |
| `git mv old.txt new.txt` | إعادة تسمية ملف ووضع النقل في Staging Area |
| `git mv file.txt folder/` | نقل ملف إلى مجلد موجود |
| `git log --follow -- main.txt` | History ملف عبر إعادة التسمية |

## أخطاء شائعة (Common Mistakes)

- **الخلط بين `git rm` و`git rm --cached`:** الأول يحذف الملف من جهازك أيضًا، والثاني يبقيه. اختر بوعي، خصوصًا مع ملفات الإعدادات (Configuration).
- **حذف أو نقل الملف يدويًا ثم نسيان Git:** الحذف اليدوي يظهر في `git status` كحذف Unstaged، وتحتاج `git add -A` لعمل Stage له. النقل اليدوي يظهر كحذف ملف وإضافة ملف جديد، وGit يكتشف إعادة التسمية عادة من تشابه المحتوى (Content) عند Commit، لكن `git mv` أوضح وأضمن.
- **النقل إلى مجلد غير موجود:** أنشئ المجلد (Folder) أولًا بـ`mkdir notes` ثم انقل.
- **تغيير حالة الأحرف فقط في الاسم:** على Windows وmacOS قد لا يلاحظ Git الفرق بين `App.txt` و`app.txt`. الحل: انقل لاسم مؤقت ثم للاسم النهائي:
  `git mv App.txt temp.txt` ثم `git mv temp.txt app.txt`.
- **الظن أن الحذف يمحو History:** الملف المحذوف يبقى موجودًا في Commits القديمة ويمكن عرضه بـ`git show` كما تعلمت. حذف ملف حساس من كل History موضوع متقدم لاحقًا.
- **حذف ملف فيه تعديلات لم تدخل في Commit:** سيرفض Git حمايةً لعملك. راجع التعديلات (Changes) أولًا، ولا تستخدم `git rm -f` إلا إذا كنت متأكدًا أنك لا تحتاجها.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ `old.txt` واعمل له Commit، ثم احذفه بـ`git rm` واعمل Commit للحذف.
2. أنشئ `.env` واعمل له Commit (في المشروع التجريبي فقط)، ثم أخرجه من Tracking بـ`git rm --cached .env` وأضفه إلى `.gitignore` واعمل Commit، وتأكد أن الملف ما زال على جهازك.
3. أعد تسمية ملف بـ`git mv`، ولاحظ حالة `renamed` في `git status` قبل Commit.
4. اعرض History الملف بعد إعادة التسمية بـ`git log --follow --oneline -- <new-name>`.

> **التالي في الخطة:** الدرس 13 «إنشاء Branches والتنقل بينها — `git branch` و`git switch`» قادم قريبًا، وسيبدأ به قسم Branches وMerge.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-rm](https://git-scm.com/docs/git-rm)
- [Git documentation: git-mv](https://git-scm.com/docs/git-mv)

---

[السابق: تجاهل الملفات — `.gitignore`](11-ignoring-files.md) · [فهرس مسار Git](README.md) · [التالي في الخطة: فهرس مسار Git — الدرس 13 قادم](README.md)
