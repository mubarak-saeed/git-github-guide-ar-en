# الدرس 4: Checking File Status — `git status`

[English version](../../en/git/04-checking-file-status.md)

## ما هو؟

أمر `git status` يعرض حالة الـRepository الآن: على أي Branch أنت؟ وما الملف (File)ات بحالة Untracked أو Modified، وما الموجود منها في Staging Area؟
هو أول أمر تنفّذه عند بدء العمل، وآخر أمر قبل إنشاء أي Commit.

## لماذا تحتاجه؟

- يعرفك بما تغيّر منذ آخر Commit، فلا تنسى ملفًا ولا تُدخل ملفًا بالخطأ في Commit.
- يخبرك بBranch الحالي، فلا تعدّل على Branch خطأ.
- رسائله تقترح عليك الأمر (Command) التالي المناسب لكل حالة.

```mermaid
flowchart LR
    A[Untracked<br/>ملف جديد] -->|git add| B[Staging Area<br/>Staged]
    C[Modified<br/>ملف معدّل] -->|git add| B
    B -->|git commit| D[Committed<br/>داخل History]
```

> إضافة الملفات إلى Staging Area (`git add`) ثم إنشاء Commit (`git commit`) هما الدرسان التاليان؛ هنا يكفي أن تميّز حالات الملفات.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: ادخل Repository واعرض Status

استخدم Repository باسم `my-project` من درس إنشاء Repository، أو أي Repository عندك:

```bash
cd my-project
git status
```

إذا أنشأت `README.md` ولم تُدخله في أي Commit بعد، سترى شيئًا مثل:

```text
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md

nothing added to commit but untracked files present (use "git add" to track)
```

اقرأها سطرًا سطرًا:

- `On branch main`: أنت على Branch اسمه `main`.
- `No commits yet`: لا توجد أي Commits بعد، لأن الـRepository جديد.
- `Untracked files`: ملفات Untracked لا يتتبّعها Git بعد، ومنها `README.md`.
- السطر (Line) الأخير ملخّص: لا شيء في Staging Area، لكن توجد ملفات Untracked.

### الخطوة 2: جرّب Short Status

```bash
git status --short
```

أو بصورتها الأقصر:

```bash
git status -s
```

النتيجة سطر واحد لكل ملف:

```text
?? README.md
```

علامتا `??` تعنيان: ملف Untracked، أي جديد ولا يتتبّعه Git بعد.

### الخطوة 3: اعرض Branch مع Short Status

```bash
git status -sb
```

```text
## No commits yet on main
?? README.md
```

السطر الذي يبدأ بـ `##` يعرض Branch الحالي.

### ماذا تعني Short Status Symbols؟

| الرمز | المعنى |
|---|---|
| `??` | Untracked: ملف جديد لا يتتبّعه Git بعد |
| ` M` | Modified في Working Directory، ولم يدخل Staging Area بعد |
| `M ` | Modified وموجود في Staging Area (Staged) |
| `A ` | ملف جديد أُضيف إلى Staging Area أول مرة (Added) |
| ` D` | ملف Deleted من Working Directory، ولم يدخل حذفُه Staging Area بعد |

> الحرف في العمود الأول لحالة Staging Area، والحرف في العمود الثاني لحالة Working Directory. لذلك ترى أحيانًا حرفين معًا مثل `MM`: نسخة في Staging Area، ثم تعديل أحدث فوقها في Working Directory.

### عندما يكون كل شيء نظيفًا

إذا لم يتغيّر شيء منذ آخر Commit، يقول Git:

```text
On branch main
nothing to commit, working tree clean
```

عبارة `working tree clean` تعني أن Working Directory نظيف: لا توجد تعديلات بانتظار Commit.

## أوامر جاهزة (Commands)

```bash
# الحالة الكاملة مع شرح واقتراحات
git status

# الحالة المختصرة: سطر لكل ملف
git status --short
git status -s

# المختصرة مع اسم Branch
git status -sb
```

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| `fatal: not a git repository` | أنت خارج أي Repository. ادخل مجلد المشروع (Project) بـ `cd`، أو أنشئ Repository بـ `git init` كما في الدرس 2. |
| اعتبار `Untracked` خطأً | ليست خطأ؛ تعني فقط أن الملف جديد ولم تضفه إلى Staging Area بعد، وهو موضوع الدرس التالي. |
| تجاهل سطر Branch `On branch ...` | قد تعدّل وتعمل Commit على Branch غير مقصود. اجعل قراءة اسم Branch عادة قبل بدء العمل. |
| الخلط بين ` M` و`M ` | المسافة مهمة: الحرف يسارًا يعني أن التعديل في Staging Area، ويمينًا يعني أنه في Working Directory فقط. عند الشك نفّذ `git status` الكاملة. |
| تنفيذ الأمر مرة واحدة ثم نسيانه | الحالة (Status) تتغيّر مع كل تعديل. نفّذه قبل Commit وبعده لتتأكد أن ما دخل فيه هو ما قصدته. |

## تمرين (Exercise)

1. ادخل Repository باسم `practice-repo` من تمرين الدرس 2.
2. نفّذ `git status` وحدّد: ما Branch الحالي؟ وما الملفات بحالة Untracked؟
3. أنشئ ملفًا جديدًا اسمه `notes.txt`، ثم نفّذ `git status -s` ولاحظ ظهوره بـ `??`.
4. نفّذ `git status -sb` وحدّد سطر Branch.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-status](https://git-scm.com/docs/git-status)
- [Pro Git: Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

---

[⬅ السابق: عمل Clone لـRepository](03-cloning-a-repository.md) · [الفهرس](README.md) · [التالي: إضافة الملفات إلى Staging Area ➡](05-staging-files.md)
