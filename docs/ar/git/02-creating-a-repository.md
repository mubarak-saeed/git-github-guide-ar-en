# الدرس 2: Creating a Repository — `git init`

[English version](../../en/git/02-creating-a-repository.md)

## ما هو؟

الـRepository هو مجلد مشروعك بعد أن يبدأ Git بتتبّع تعديلاته.
أمر `git init` يحوّل أي مجلد عادي إلى Repository، بأن ينشئ داخله مجلدًا مخفيًا اسمه `.git` يحفظ فيه تاريخ التعديلات (Changes) (History).

## لماذا تحتاجه؟

- هو نقطة البداية لأي مشروع جديد تريد تتبّع تعديلاته.
- بدونه لا تعمل أوامر Git الأخرى داخل المجلد (Folder)، وسترى خطأ مثل: `fatal: not a git repository`.
- History كله يعيش في مجلد `.git`؛ ملفاتك نفسها لا تتغيّر.

```mermaid
flowchart LR
    A[مجلد عادي<br/>my-project] -->|git init| B[Repository]
    B --> C[ملفاتك كما هي]
    B --> D[مجلد مخفي .git<br/>يحفظ History]
```

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: أنشئ Project Folder وادخل إليه

```bash
mkdir my-project
cd my-project
```

### الخطوة 2: حوّله إلى Repository

```bash
git init
```

سترى رسالة مثل:

```text
Initialized empty Git repository in /path/to/my-project/.git/
```

كلمة `empty` تعني أن الـRepository جديد ولا توجد فيه أي Commits بعد، وهذا طبيعي.

### الخطوة 3: تأكد من وجود `.git` Folder

في Linux وmacOS:

```bash
ls -a
```

في Windows PowerShell:

```powershell
Get-ChildItem -Force
```

يجب أن ترى `.git` ضمن القائمة. لا تعدّل محتوياته يدويًا أبدًا.

### الخطوة 4: أنشئ أول File

```bash
echo "# My Project" > README.md
```

هذا الملف (File) لم يدخل في History بعد؛ إنشاء Commit موضوع دروس قادمة. الآن يكفي أن تعرف أن الـRepository جاهز.

> عندك مشروع موجود أصلًا؟ ادخل مجلده ونفّذ `git init` داخله مباشرة، دون إنشاء مجلد جديد. لن يمسّ Git ملفاتك الموجودة.

## أوامر جاهزة (Commands)

```bash
# مشروع جديد من الصفر
mkdir my-project
cd my-project
git init

# أو: إنشاء المجلد والـRepository بأمر واحد
git init my-project
cd my-project

# إنشاء Repository بـMain Branch اسمه main صراحة
git init -b main
```

> ملاحظة: خيار `-b main` يحدّد اسم أول Branch. إذا ضبطت `init.defaultBranch` في الدرس السابق فلن تحتاجه كل مرة.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| تنفيذ `git init` في المجلد الخطأ (مثل مجلدك الرئيسي) | يصبح كل ما تحته داخل Repository واحد ضخم. تأكد أين أنت بـ `pwd` قبل التنفيذ، ونفّذه داخل مجلد المشروع (Project) فقط. |
| إنشاء Repository داخل Repository | تنفيذ `git init` في مجلد داخل مشروع آخر يربك التتبّع. Repository واحد لكل مشروع يكفي عادة. |
| حذف مجلد `.git` بالخطأ | حذف `.git` يعني حذف History المشروع كله، وتبقى الملفات فقط. لا تحذفه إلا إذا قصدت إلغاء التتبّع نهائيًا. |
| ظهور Branch باسم `master` بدل `main` | لم تضبط Default Branch. نفّذ `git config --global init.defaultBranch main` ثم أنشئ الـRepository من جديد، أو استخدم `git init -b main`. |
| إعادة تنفيذ `git init` خوفًا من الخطأ | لا ضرر: إعادة التنفيذ داخل Repository قائم آمنة ولا تمسح History، وسترى رسالة `Reinitialized existing Git repository`. |

## تمرين (Exercise)

1. أنشئ مجلدًا اسمه `practice-repo` وادخل إليه.
2. نفّذ `git init` واقرأ الرسالة التي ظهرت.
3. اعرض الملفات المخفية وتأكد من وجود `.git`.
4. أنشئ ملف `README.md` فيه سطر واحد عن مشروعك.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-init](https://git-scm.com/docs/git-init)
- [Pro Git: Getting a Git Repository](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository)

---

[⬅ السابق: التثبيت (Installation) والإعداد](01-installation-and-configuration.md) · [الفهرس](README.md) · [التالي: عمل Clone لـRepository ➡](03-cloning-a-repository.md)
