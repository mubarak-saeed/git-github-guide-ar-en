# الدرس 5: Staging Files in the Staging Area — `git add`

[English version](../../en/git/05-staging-files.md)

## ما هو؟

`git add` ينقل تعديلات ملف من **Working Directory** إلى **Staging Area**. الـ Staging Area هي «قائمة الانتظار» التي تختار فيها بالضبط ما سيدخل في الـ Commit القادم.

لاحظ: `git add` لا ينشئ Commit، هو فقط يضيف التعديلات (Changes) إلى Staging Area (أي يجعلها Staged). إنشاء الـ Commit نفسه يتم بـ `git commit` (الدرس التالي).

```mermaid
flowchart LR
    A["Working Directory<br/>ملفاتك المعدّلة"] -->|"git add"| B["Staging Area"]
    B -->|"git commit"| C["History<br/>Commit جديد"]
```

## لماذا تحتاجه؟

- لتختار ملفات محددة للـ Commit القادم وتترك الباقي لوقت لاحق.
- لتقسيم شغلك إلى Commits صغيرة منطقية: مثلًا Commit لإصلاح خطأ، وCommit منفصل لميزة جديدة، حتى لو عدّلت الملف (File)ات في نفس الوقت.
- الملف الجديد لا يتابعه Git أصلًا إلا بعد أول `git add`.

## مثال عملي خطوة بخطوة (Practical Example)

لنفترض أنك عدّلت ملفين: `login.html` (إصلاح جاهز) و`style.css` (تجربة لم تنتهِ بعد).

1. اعرض حالة الملفات أولًا:

```bash
git status
```

سترى الملفين ضمن «Changes not staged for commit» (تعديلات ليست Staged بعد).

2. أضف ملف الإصلاح فقط إلى Staging Area:

```bash
git add login.html
```

3. تأكد من النتيجة:

```bash
git status
```

الآن `login.html` ظهر ضمن «Changes to be committed» (Staged وجاهز للـ Commit)، و`style.css` بقي غير Staged. هذا بالضبط ما نريده.

4. أنشئ Commit بما أضفته إلى Staging Area (تفاصيله في الدرس التالي):

```bash
git commit -m "fix: correct login button alignment"
```

## أوامر جاهزة (Commands)

```bash
# إضافة ملف واحد إلى Staging Area
git add file.txt

# إضافة عدة ملفات دفعة واحدة
git add file1.txt file2.txt

# إضافة كل Changes في Current Folder وSubfolders
git add .

# إضافة كل التعديلات في المشروع كله من أي مكان
git add -A

# إضافة أجزاء من ملف فقط (يعرض Git كل جزء ويسألك: نعم أم لا؟)
git add -p file.txt

# عرض الحالة بصيغة مختصرة
git status -s
```

في `git status -s` يظهر عمودان قبل اسم الملف: الأول لحالة الـ Staging Area والثاني لحالة الـ Working Directory. مثال:

```text
M  login.html
 M style.css
?? notes.txt
```

- `M ` في العمود الأول: التعديل Staged وجاهز للـ Commit.
- ` M` في العمود الثاني: التعديل موجود في Working Directory لكنه غير Staged.
- `??`: ملف جديد Untracked، لا يتابعه Git بعد.

## أخطاء شائعة (Common Mistakes)

- **الاعتقاد أن `git add` ينشئ Commit**: لا، هو يضيف التعديلات إلى Staging Area فقط. بدون `git commit` لا يوجد Commit جديد في الـ History.
- **`git add .` دون مراجعة**: قد يضيف ملفات لا تريدها إلى Staging Area (ملفات مؤقتة، أسرار، ملفات ضخمة). راجع `git status` قبلها دائمًا، واستخدم `.gitignore` (درس لاحق) لاستبعاد ما لا يلزم.
- **تعديل الملف بعد إضافته إلى Staging Area ثم عمل Commit**: النسخة (Copy) الـ Staged هي ما كان موجودًا لحظة `git add`. أي تعديل بعدها يبقى غير Staged، ولن يدخل الـ Commit إلا إذا أعدت `git add`.
- **نسيان إضافة ملف جديد إلى Staging Area**: الملفات الجديدة (Untracked) لا تدخل أي Commit تلقائيًا؛ يجب إضافتها صراحة أول مرة.

## تمرين (Exercise)

1. أنشئ مجلدًا جديدًا وحوّله إلى Repository بـ `git init`.
2. أنشئ ملفين: `a.txt` و`b.txt`، واكتب سطرًا في كل منهما.
3. أضف `a.txt` فقط إلى Staging Area، ثم نفّذ `git status` ولاحظ الفرق بين الملفين.
4. عدّل `a.txt` بإضافة سطر جديد، ونفّذ `git status -s`. لماذا يظهر `a.txt` بحالتين معًا؟
5. أعد إضافة `a.txt` إلى Staging Area ولاحظ كيف تتغير الحالة (Status).

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-add](https://git-scm.com/docs/git-add)
- [Pro Git: Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

---

[السابق: حالة الملفات](04-checking-file-status.md) · [الفهرس](README.md) · [التالي: إنشاء Commit](06-saving-changes.md)
