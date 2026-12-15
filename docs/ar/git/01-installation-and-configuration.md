# الدرس 1: Installation and Configuration — `git config`

[English version](../../en/git/01-installation-and-configuration.md)

## ما هو؟

Git هو أداة لتتبّع تعديلات ملفات مشروعك عبر الزمن: من عدّل؟ وماذا عدّل؟ ومتى؟
قبل استعماله، تحتاج خطوتين فقط:

1. **تثبيت Git** على جهازك.
2. **إعداده** باسمك وبريدك الإلكتروني، حتى يعرف من صاحب كل تعديل.

## لماذا تحتاجه؟

- بدون التثبيت (Installation) لا توجد أوامر Git أصلًا على جهازك.
- بدون الاسم والبريد، لن يستطيع Git تسجيل صاحب كل Commit بشكل صحيح.
- الإعداد مرة واحدة يكفي لكل مشاريعك على هذا الجهاز.

```mermaid
flowchart LR
    A[تثبيت Git] --> B[التحقق من النسخة]
    B --> C[إعداد الاسم والبريد]
    C --> D[جاهز لإنشاء أول Repository]
```

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: ثبّت Git حسب Operating System

**Windows** — حمّله من [git-scm.com](https://git-scm.com/download/win) وثبّته بالإعدادات (Configuration) الافتراضية، أو من الطرفية:

```powershell
winget install --id Git.Git -e
```

**macOS**:

```bash
brew install git
```

أو بدون Homebrew:

```bash
xcode-select --install
```

**Linux** — Debian وUbuntu:

```bash
sudo apt update
sudo apt install git
```

Fedora:

```bash
sudo dnf install git
```

### الخطوة 2: تحقق أن Installation نجح

افتح طرفية جديدة (Terminal أو PowerShell أو Git Bash) واكتب:

```bash
git --version
```

إذا ظهر سطر مثل `git version 2.43.0` فالتثبيت ناجح. الرقم قد يختلف عندك، وهذا طبيعي.

### الخطوة 3: عرّف بنفسك

استبدل الاسم والبريد ببياناتك الحقيقية. يُفضّل أن يكون البريد هو نفسه بريد حسابك في GitHub:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

كلمة `--global` تعني: طبّق هذا الإعداد على كل مشاريع هذا الجهاز.

### الخطوة 4: اجعل Default Branch `main`

```bash
git config --global init.defaultBranch main
```

بهذا يبدأ كل Repository جديد بـBranch اسمه `main`، وهو الاسم الشائع اليوم.

### الخطوة 5: (اختياري) حدّد Text Editor

إذا كنت تستخدم VS Code:

```bash
git config --global core.editor "code --wait"
```

### الخطوة 6: راجع Configuration

```bash
git config --global --list
```

سترى سطورًا مثل:

```text
user.name=Your Name
user.email=you@example.com
init.defaultbranch=main
```

## أوامر جاهزة (Commands)

```bash
# التحقق من التثبيت
git --version

# الإعداد الأساسي (مرة واحدة)
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main

# عرض كل الإعدادات
git config --global --list

# عرض إعداد واحد فقط
git config user.name
git config user.email

# إعداد خاص بمشروع واحد فقط (بدون --global، وداخل مجلد المشروع)
git config user.email "work@example.com"
```

> ملاحظة: الإعداد الخاص بمشروع (بدون `--global`) يتغلّب على الإعداد العام داخل ذلك المشروع (Project) فقط. هذا مفيد إذا كان بريد العمل مختلفًا عن بريدك الشخصي.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| `git: command not found` أو «غير معروف» | Git غير مثبّت، أو الطرفية كانت مفتوحة قبل التثبيت. أغلق الطرفية وافتحها من جديد، فإن استمر الخطأ أعد التثبيت. |
| نسيان علامات التنصيص حول الاسم | الاسم فيه مسافة، فاكتبه بين علامتي تنصيص: `"Your Name"`، وإلا أخذ Git الكلمة الأولى فقط أو أخطأ. |
| بريد مختلف عن بريد GitHub | لن تظهر تعديلاتك مرتبطة بحسابك في GitHub. استخدم البريد نفسه المسجّل في حسابك. |
| كتابة `--global` داخل مشروع تريد إعدادًا خاصًا له | الإعداد العام يسري على كل المشاريع. للإعداد الخاص احذف `--global` ونفّذ الأمر (Command) داخل مجلد المشروع. |

## تمرين (Exercise)

1. ثبّت Git على جهازك إن لم يكن مثبّتًا.
2. نفّذ `git --version` واكتب رقم النسخة (Copy) عندك.
3. اضبط اسمك وبريدك وDefault Branch `main`.
4. نفّذ `git config --global --list` وتأكد أن القيم الثلاث صحيحة.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-config](https://git-scm.com/docs/git-config)
- [Pro Git: First-Time Git Setup](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup)

---

[⬅ السابق: فهرس مسار Git](README.md) · [الفهرس](README.md) · [التالي: إنشاء Repository ➡](02-creating-a-repository.md)
