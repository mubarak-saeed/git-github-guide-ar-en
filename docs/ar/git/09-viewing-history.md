# الدرس 9: Viewing History — `git log`

[English version](../../en/git/09-viewing-history.md)

## ما هو؟

`git log` يعرض History المشروع (Project): قائمة Commits السابقة مرتبة من الأحدث إلى الأقدم، مع الـHash الخاص بكل Commit واسم الـAuthor وتاريخه ورسالته.

تخيّل History سلسلة من Commits، و`git log` يقرأ هذه السلسلة من أحدث Commit رجوعًا إلى البداية:

```mermaid
flowchart LR
    C1["Commit 1<br/>feat: add app"] --> C2["Commit 2<br/>docs: add guide"] --> C3["Commit 3<br/>fix: typo<br/>(HEAD)"]
```

`HEAD` يشير إلى Commit الذي تقف عليه الآن، وهو أول ما يظهر في الـLog عادة.

## لماذا تحتاجه؟

- لتعرف ماذا تغيّر في المشروع ومتى ومن غيّره.
- لتجد رقم Commit معيّن حتى تعرض تفاصيله في الدرس التالي بـ`git show`.
- لتبحث في History عن تعديل أو كلمة أو ملف محدد.
- لتراجع عملك قبل عمل Push للتعديلات أو مشاركتها مع الفريق.

## مثال عملي خطوة خطوة (Practical Example)

نفترض أن عندك Repository فيه أكثر من Commit.

1. اعرض الـLog كاملًا:

   ```bash
   git log
   ```

   ستظهر لكل Commit معلومات مثل:

   ```text
   commit 26f4339d25527d96b2f150e0a9d89c78298bd17f
   Author: Mubarak <you@example.com>
   Date:   Tue Dec 15 18:00:00 2026 +0300

       docs: add guide
   ```

   إذا طال الـLog، يفتح Git الـPager للتنقل بالأسهم. اضغط `q` للخروج منه.

2. اعرض الـLog مختصرًا، سطرًا واحدًا لكل Commit:

   ```bash
   git log --oneline
   ```

   ```text
   26f4339 docs: add guide
   4ccde23 feat: add app
   ```

   الجزء القصير في البداية هو بداية الـHash، ويكفي عادة لتمييز Commit.

3. اعرض آخر 5 Commits فقط:

   ```bash
   git log --oneline -n 5
   ```

4. اعرض رسمًا للـBranches مع الـLog:

   ```bash
   git log --graph --oneline --all --decorate
   ```

   `--all` يعرض كل Branches، و`--decorate` يُظهر أسماء Branches بجانب Commits مثل `(HEAD -> main)`.

5. اعرض ملخص الملف (File)ات المتغيرة في كل Commit:

   ```bash
   git log --stat
   ```

6. اعرض History ملف واحد فقط:

   ```bash
   git log --oneline -- app.txt
   ```

   علامة `--` تفصل بين خيارات الأمر (Command) واسم الملف، حتى لا يخلط Git بينهما.

## أوامر جاهزة (Commands)

| الأمر | ماذا يفعل؟ |
|---|---|
| `git log` | عرض الـLog كاملًا |
| `git log --oneline` | سطر واحد لكل Commit |
| `git log -n 5` | آخر 5 Commits فقط |
| `git log --graph --oneline --all --decorate` | رسم Branches مع أسمائها |
| `git log --stat` | ملخص الملفات المتغيرة وعدد الأسطر |
| `git log -p` | عرض Diff الخاص بكل Commit كاملًا |
| `git log --name-status` | أسماء الملفات المتغيرة وحالتها (A/M/D) |
| `git log --author="Mubarak"` | Commits خاصة بـAuthor محدد |
| `git log --grep="fix"` | البحث في رسائل Commits |
| `git log --since="1 week ago"` | Commits آخر أسبوع |
| `git log --oneline -- app.txt` | History ملف محدد |

## أخطاء شائعة (Common Mistakes)

- **الـLog لا يُظهر تعديلاتك الحالية:** `git log` يعرض Commits فقط. التعديلات (Changes) التي لم تدخل في Commit بعد تراها بـ`git status` و`git diff`.
- **الـPager لا يخرج:** إذا بقيت الشاشة عالقة داخل الـLog الطويل، اضغط `q`.
- **تشغيل الأمر خارج Repository:** ستحصل على خطأ `not a git repository`. ادخل مجلد المشروع أولًا بـ`cd`.
- **نسخ الـHash كاملًا دائمًا:** الجزء القصير من `--oneline` يكفي في أغلب الأوامر ما دام غير مكرر.
- **الظن أن `git log` يعدّل شيئًا:** هو أمر عرض فقط، لا يغيّر المشروع ولا History.

## تمرين (Exercise)

1. ادخل أي Repository عندك فيه 3 Commits على الأقل.
2. اعرض الـLog بـ`git log --oneline` وحدّد أحدث Commit.
3. اعرض آخر Commitين مع ملخص الملفات: `git log -n 2 --stat`.
4. ابحث في الرسائل عن كلمة من اختيارك بـ`git log --grep="..." --oneline`.
5. اعرض History ملف واحد من المشروع، ولاحظ الفرق عن الـLog الكامل.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Pro Git: Viewing the Commit History](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)

---

[السابق: عرض Diff — `git diff`](08-viewing-differences.md) · [فهرس مسار Git](README.md) · [التالي: عرض Commit أو ملف — `git show`](10-viewing-a-commit-or-file.md)
