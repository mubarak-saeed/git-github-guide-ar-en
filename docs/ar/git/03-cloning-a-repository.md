# الدرس 3: Cloning a Repository — `git clone`

[English version](../../en/git/03-cloning-a-repository.md)

## ما هو؟

Clone هو نسخ Repository موجود — غالبًا على GitHub — إلى جهازك، مع History الكامل، لا ملفاته الحالية فقط.
أمره: `git clone` متبوعًا برابط الـRepository.

الفرق عن الدرس السابق: `git init` يبدأ Repository جديدًا فارغًا، أما `git clone` فيجلب Repository موجودًا مع History الخاص به.

## لماذا تحتاجه؟

- لبدء العمل على مشروع موجود: مشروع فريقك، أو مشروع مفتوح المصدر، أو مشروعك على جهاز آخر.
- الـRepository المحلي كامل: تعمل وتتصفح History حتى دون إنترنت، ثم تزامن لاحقًا.
- يربط Git الـRepository المحلي بRemote Repository تلقائيًا باسم `origin`، فلا تحتاج إلى إعداد هذا الربط يدويًا.

```mermaid
flowchart LR
    A[Remote Repository<br/>على GitHub] -->|git clone| B[Repository محلي كامل<br/>ملفات + History]
    B -.->|مرتبطة باسم origin| A
```

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: انسخ Repository URL

في صفحة الـRepository على GitHub اضغط زر **Code** الأخضر وانسخ رابط HTTPS. شكله مثل:

```text
https://github.com/username/repository.git
```

### الخطوة 2: اعمل Clone

```bash
git clone https://github.com/username/repository.git
```

استبدل الرابط (URL) برابط الـRepository الحقيقي الذي تريده. سينشئ Git مجلدًا باسم الـRepository وينزّل كل شيء داخله.

### الخطوة 3: ادخل Folder الجديد

```bash
cd repository
```

### الخطوة 4: تحقق من الربط بRemote

```bash
git remote -v
```

سترى سطرين يشيران إلى الرابط نفسه، واحدًا للـFetch وواحدًا للـPush، وكلاهما باسم `origin`.

### Options مفيدة

عمل Clone في مجلد باسم تختاره أنت:

```bash
git clone https://github.com/username/repository.git my-folder
```

عمل Clone لـBranch محدد بدل Default Branch:

```bash
git clone -b branch-name https://github.com/username/repository.git
```

عمل Clone لـRepository من مجلد على جهازك نفسه (مفيد للتجربة):

```bash
git clone ./my-project my-project-copy
```

## أوامر جاهزة (Commands)

```bash
# Clone الأساسي
git clone https://github.com/username/repository.git

# باسم مجلد من اختيارك
git clone https://github.com/username/repository.git my-folder

# Branch محدد
git clone -b branch-name https://github.com/username/repository.git

# عرض Remote المرتبط بعد Clone
git remote -v
```

> ملاحظة: رابط HTTPS يعمل مباشرة للـRepositories العامة. أما الـRepositories الخاصة فتطلب تسجيل الدخول أو مفتاح SSH، وهو موضوع درس قادم في هذا المسار (Path).

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| `fatal: repository ... not found` | الرابط خطأ، أو الـRepository خاص وأنت غير مسجّل الدخول. انسخ الرابط من زر **Code** كما هو دون تعديل. |
| `already exists and is not an empty directory` | يوجد مجلد بالاسم نفسه وفيه ملفات. احذفه أو غيّر اسمه، أو اعمل Clone باسم مجلد آخر كما في الأعلى. |
| عمل Clone داخل Repository آخر | نفّذ الأمر (Command) من مجلد عادي (مثل مجلد مشاريعك)، لا من داخل مشروع Git قائم، حتى لا تتداخل الـRepositories. |
| نسيان الدخول إلى المجلد (Folder) الجديد | بعد Clone أنت ما زلت في مكانك. نفّذ `cd` إلى مجلد الـRepository قبل أي أمر Git آخر. |
| تنزيل ZIP بدل Clone | ملف ZIP يعطيك الملف (File)ات فقط دون History ودون ربط بRemote. للعمل الحقيقي استخدم `git clone` دائمًا. |

## تمرين (Exercise)

1. اختر أي Repository عام على GitHub وانسخ رابط HTTPS من زر **Code**.
2. اعمل Clone له على جهازك.
3. ادخل مجلده ونفّذ `git remote -v` وتأكد أن `origin` يشير إلى الرابط الصحيح.
4. جرّب عمل Clone له مرة ثانية باسم مجلد مختلف، ثم احذف النسخة (Copy) الثانية.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-clone](https://git-scm.com/docs/git-clone)
- [Pro Git: Getting a Git Repository](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository)

---

[⬅ السابق: إنشاء Repository](02-creating-a-repository.md) · [الفهرس](README.md) · [التالي: حالة الملفات ➡](04-checking-file-status.md)
