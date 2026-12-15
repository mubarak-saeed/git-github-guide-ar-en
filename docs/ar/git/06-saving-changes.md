# الدرس 6: Creating a Commit — `git commit`

[English version](../../en/git/06-saving-changes.md)

## ما هو؟

`git commit` يأخذ كل ما أضفته إلى Staging Area ويحفظه كـ**لقطة دائمة** (Commit) في تاريخ المشروع (Project)، مع Commit Message تصف التغيير. كل Commit له Hash فريد مثل `a7189ed`، ويمكنك الرجوع إليه في أي وقت.

```mermaid
flowchart LR
    A["Working Directory"] -->|"git add"| B["Staging Area"]
    B -->|"git commit"| C["Commit 1"]
    C --> D["Commit 2"]
    D --> E["Commit 3"]
```

كل Commit يشير إلى الذي قبله، فتتكوّن سلسلة History كاملة لمشروعك.

## لماذا تحتاجه؟

- لحفظ شغلك في نقاط رجوع آمنة: إذا خرب شيء لاحقًا، ترجع لأي Commit سابق.
- لتوثيق تطور المشروع: ماذا تغيّر؟ ومتى؟ ولماذا؟ (عبر الـ Commit Message).
- الـ Commit هو وحدة المشاركة مع الفريق: ما ترفعه إلى GitHub لاحقًا هو الـ Commits.

## مثال عملي خطوة بخطوة (Practical Example)

1. عدّل ملفًا أو أنشئ ملفًا جديدًا، مثلًا `index.html`.
2. أضفه إلى Staging Area:

```bash
git add index.html
```

3. أنشئ Commit مع رسالة واضحة:

```bash
git commit -m "feat: add home page"
```

4. ستظهر نتيجة تشبه:

```text
[main fde2ec8] feat: add home page
 1 file changed, 10 insertions(+)
 create mode 100644 index.html
```

- `main`: اسم الـ Branch الحالي.
- `fde2ec8`: بداية الـ Hash الخاص بالـ Commit.
- السطر (Line) الثاني: ملخص ما تغيّر.

5. تأكد أن الـ Working Directory نظيف:

```bash
git status
```

سترى: `nothing to commit, working tree clean`.

## أوامر جاهزة (Commands)

```bash
# عمل Commit لما هو Staged مع رسالة
git commit -m "وصف التغيير"

# إضافة كل الملفات Tracked المعدّلة إلى Staging Area وعمل Commit بخطوة واحدة
# تنبيه: لا يشمل الملفات الجديدة Untracked
git commit -am "وصف التغيير"

# فتح محرر النصوص لكتابة Commit Message أطول (عنوان + شرح)
git commit

# عرض آخر الـ Commits باختصار للتأكد
git log --oneline
```

## أخطاء شائعة (Common Mistakes)

- **عمل Commit دون إضافة شيء إلى Staging Area**: إذا نسيت `git add` ستظهر رسالة `no changes added to commit`. أضف التعديلات (Changes) إلى Staging Area أولًا ثم اعمل Commit.
- **الاعتقاد أن `git commit -am` يشمل كل شيء**: الخيار (Option) `-a` يضيف الملف (File)ات **Tracked أصلًا** فقط إلى Staging Area. الملف الجديد Untracked يحتاج `git add` صراحة أول مرة.
- **Commits ضخمة تخلط كل شيء**: إصلاح خطأ + ميزة جديدة + تنسيق في Commit واحد يجعل الرجوع والمراجعة صعبين. اجعل كل Commit لغرض واحد (Atomic Commit).
- **Commit Message غامضة** مثل `update` أو `fix`: بعد شهر لن تعرف ماذا حدث. كتابة الرسائل الجيدة موضوع الدرس التالي.
- **الاعتقاد أن الـ Commit يرفع الشغل إلى GitHub**: الـ Commit محلي على جهازك فقط. الرفع يتم بـ `git push` (درس لاحق).

## تمرين (Exercise)

1. في Repository تجريبي، أنشئ ملف `notes.txt` واكتب فيه سطرًا.
2. أضفه إلى Staging Area واعمل له Commit برسالة واضحة.
3. أضف سطرًا ثانيًا، واعمل Commit بـ `git commit -am` مع رسالة مناسبة.
4. أنشئ ملفًا جديدًا `todo.txt` وحاول عمل Commit له بـ `git commit -am` مباشرة. ماذا حدث؟ ولماذا؟
5. أضف `todo.txt` إلى Staging Area ثم اعمل له Commit، وبعدها نفّذ `git log --oneline` ولاحظ سلسلة الـ Commits الثلاثة.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Pro Git: Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

---

[السابق: إضافة الملفات إلى Staging Area](05-staging-files.md) · [الفهرس](README.md) · [التالي: Commit Messages وConventional Commits](07-commit-messages.md)
