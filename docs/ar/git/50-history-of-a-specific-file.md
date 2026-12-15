# الدرس 50: History of a Specific File

[English version](../../en/git/50-history-of-a-specific-file.md)

## ما هو؟

إضافة مسار ملف (File Path) بعد `--` إلى `git log` تحدّ History بـCommits التي لمست ذلك الملف. ومع `--follow`، يتابع Git أيضًا عبر إعادة التسمية، فترى History الملف بأسمائه القديمة أيضًا.

```mermaid
flowchart LR
    A["docs/guide.md<br/>أُضيف"] --> B["أُعيدت تسميته إلى<br/>docs/manual.md"]
    B --> C["git log -- docs/manual.md<br/>يرى Commit إعادة التسمية فقط"]
    B --> D["git log --follow -- docs/manual.md<br/>يرى إعادة التسمية والإضافة"]
```

## لماذا تحتاجه؟

- لترى من غيّر ملفًا، ومتى، ولماذا، قبل تعديله.
- لإيجاد Commit الذي أنشأ ملفًا.
- لتتبّع ملف أُعيدت تسميته أو نُقل، بدل الظن أنه جديد.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن `src/app.txt` أُضيف، ثم تغيّر مرتين، وأن `docs/guide.md` أُعيدت تسميته لاحقًا إلى `docs/manual.md` بـ`git mv`.

1. اعرض History ملف واحد:

   ```bash
   git log --oneline -- src/app.txt
   ```

   ```text
   3a63a77 docs: clarify TODO wording
   f718860 refactor: rename login to signin
   1aa91f9 feat: add app and guide
   ```

   تظهر فقط Commits التي لمست `src/app.txt`؛ Commits التي غيّرت ملفات أخرى تُتخطى. و`--` يفصل Options عن المسار.

2. اعرض History الملف المعاد تسميته، دون `--follow`:

   ```bash
   git log --oneline -- docs/manual.md
   ```

   ```text
   9a3b8c7 docs: rename guide to manual
   ```

   يبدو History بادئًا عند إعادة التسمية، لأن الملف قبل ذلك كان باسم مختلف.

3. أضف `--follow` للمتابعة عبر إعادة التسمية:

   ```bash
   git log --oneline --follow -- docs/manual.md
   ```

   ```text
   9a3b8c7 docs: rename guide to manual
   1aa91f9 feat: add app and guide
   ```

4. أضف `--name-status` لرؤية إعادة التسمية نفسها، مع درجة التشابه:

   ```bash
   git log --follow --name-status --oneline -- docs/manual.md
   ```

   ```text
   9a3b8c7 docs: rename guide to manual
   R086	docs/guide.md	docs/manual.md
   1aa91f9 feat: add app and guide
   A	docs/guide.md
   ```

   ‏`R086` تعني أن Git اكتشف إعادة تسمية بتشابه محتوى 86%؛ و`A` تعني أن الملف أُضيف.

5. جد فقط Commit الذي أنشأ ملفًا بـ`--diff-filter=A`:

   ```bash
   git log --oneline --diff-filter=A -- src/app.txt
   ```

   ```text
   1aa91f9 feat: add app and guide
   ```

6. اعرض Diffs لتغييرات الملف بـ`-p`:

   ```bash
   git log -p --oneline -n 1 -- src/app.txt
   ```

   ```text
   3a63a77 docs: clarify TODO wording
   diff --git a/src/app.txt b/src/app.txt
   index 5d9477b..a23f6fc 100644
   --- a/src/app.txt
   +++ b/src/app.txt
   @@ -1,4 +1,4 @@
    hello world
    signin feature
   -TODO: add tests
   +TODO: add unit tests
    TODO: add docs
   ```

7. لترى من غيّر كل سطر في الملف أخيرًا، استخدم `git blame` (مشروح في قسم التراجع والإصلاح):

   ```bash
   git blame src/app.txt
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git log --oneline -- src/app.txt` | Commits التي لمست الملف |
| `git log --oneline --follow -- docs/manual.md` | نفس الشيء، مع المتابعة عبر إعادة التسمية |
| `git log --follow --name-status --oneline -- file` | إظهار إعادة التسمية (`R`) والإضافات (`A`) |
| `git log -p -- src/app.txt` | History الملف مع Diffs |
| `git log --stat -- src/app.txt` | History الملف مع ملخصات تغييرات |
| `git log --oneline --diff-filter=A -- src/app.txt` | فقط Commit الذي أضاف الملف |
| `git log --oneline --all -- src/app.txt` | History الملف عبر كل Branches |
| `git blame src/app.txt` | من غيّر كل سطر أخيرًا |

## أخطاء شائعة (Common Mistakes)

- **نسيان `--follow` بعد إعادة تسمية:** دونه، يتوقف History عند إعادة التسمية ويبدو الملف جديدًا تمامًا.
- **توقّع أن يعمل `--follow` لعدة ملفات:** يعمل لمسار ملف واحد فقط.
- **حذف `--` قبل المسار:** إذا بدا اسم ملف كـBranch أو Option، قد يشتكي Git أو يقرأه خطأ. ‏`git log -- file` دائمًا لا لبس فيه.
- **الظن أن Commit مفقودًا يعني لا تغيير:** تبسيط History (History Simplification) قد يخفي Commits أُلغي تغييرها للملف لاحقًا بـMerge. أضف `--full-history` عندما يبدو Commit مفقودًا.
- **الخلط بين History الملف وHistory السطر:** ‏`git log -- file` يعرض Commits؛ و`git blame` يعرض أي Commit لمس كل سطر أخيرًا.

## تمرين (Exercise)

1. اختر ملفًا في مشروعك واعرض History الخاص به بـ`git log --oneline -- <file>`.
2. أعد تسمية ملف بـ`git mv`، واعمل Commit، وقارن History مع `--follow` ودونه.
3. استخدم `--name-status` لرؤية درجة إعادة التسمية، ثم `--diff-filter=A` لإيجاد أول Commit للملف.
4. اعرض أحدث تغيير للملف بـ`git log -p -n 1 -- <file>`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Git documentation: git-blame](https://git-scm.com/docs/git-blame)
- [Pro Git: Viewing the Commit History](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)

---

[السابق: البحث في History — `git log -S` و`git log -G`](49-searching-history.md) · [فهرس مسار Git](README.md) · [التالي: مقارنة Branches أو Commits](51-comparing-branches-or-commits.md)
