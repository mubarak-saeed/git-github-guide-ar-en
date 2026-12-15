# الدرس 20: Stashing Work in Progress — `git stash`

[English version](../../en/git/20-stashing-work-in-progress.md)

## ما هو؟

أمر `git stash` يحفظ تغييراتك غير المحفوظة في Commit مؤقتًا ويعيد مجلد عملك إلى آخر Commit. تُخزّن التغييرات بأمان داخل الـRepository، ويمكنك إعادتها لاحقًا — على الـBranch نفسه أو على Branch مختلف. استعادتها موضوع الدرس التالي.

افتراضيًا، يشمل الـStash تغييرات الملفات الـTracked، سواء في Staging Area أم لا. أما الملفات الـUntracked (الجديدة) ف**لا** تُشمل إلا إذا طلبت بـ`-u`.

```mermaid
flowchart LR
    A["تغييرات غير محفوظة في Commit"] --> B["git stash push"]
    B --> C["مجلد عمل نظيف<br/>(يطابق آخر Commit)"]
    B --> D["Stash entry<br/>stash@{0}"]
    D --> E["الاستعادة لاحقًا<br/>(الدرس التالي)"]
```

## لماذا تحتاجه؟

- خطأ عاجل يحتاج إصلاحًا على Branch آخر، لكن عملك الحالي غير جاهز للـCommit.
- بدأت التعديل على الـBranch الخطأ وتريد نقل التغييرات إلى الصحيح.
- تريد مجلدًا نظيفًا لاختبار سلوك آخر Commit دون تعديلاتك.

## مثال عملي خطوة خطوة (Practical Example)

1. أنت في منتصف تعديل `app.txt`، وحدث أمر عاجل. احفظ العمل برسالة وصفية:

   ```bash
   git stash push -m "wip: app redesign"
   ```

   ```text
   Saved working directory and index state On main: wip: app redesign
   ```

   يطابق مجلدك الآن آخر Commit؛ و`git status` نظيف (عدا أي ملفات Untracked، التي تبقى).

2. تنقّل بين الـBranches، واعمل العمل العاجل، وارجع عندما تكون جاهزًا. ينتظر الـStash داخل الـRepository.

3. انظر ما حفظته:

   ```bash
   git stash list
   ```

   ```text
   stash@{0}: On main: wip: app redesign
   ```

   أحدث Stash هو دائمًا `stash@{0}`؛ والأقدم تنتقل إلى أرقام أعلى.

4. افحص Stash قبل استعادته — ملخص أولًا، ثم الـDiff الكامل:

   ```bash
   git stash show
   git stash show -p
   ```

5. اشمل الملفات الـUntracked أيضًا، مثل الملفات الجديدة التي أنشأتها:

   ```bash
   git stash push -u -m "wip: new notes"
   ```

6. احفظ بعض الملفات فقط، تاركًا بقية تغييراتك في مكانها:

   ```bash
   git stash push -m "wip: only a" -- a.txt
   ```

7. أبقِ تغييراتك في Staging Area في المجلد واحفظ البقية فقط — وهو مفيد لاختبار ما أنت على وشك عمل Commit له بالضبط:

   ```bash
   git stash push --keep-index -m "wip: unstaged part"
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git stash push -m "wip: message"` | حفظ تغييرات Tracked مع وصف |
| `git stash push -u -m "wip: message"` | شمول الملفات الـUntracked أيضًا |
| `git stash push -a -m "wip: message"` | شمول الملفات الـIgnored أيضًا |
| `git stash push --keep-index -m "wip: message"` | الحفظ، مع إبقاء تغييرات Staging Area في المجلد |
| `git stash push -m "wip: message" -- file.txt` | حفظ الملفات المسماة فقط |
| `git stash list` | عرض مدخلات الـStash، الأحدث أولًا |
| `git stash show` | ملخص أحدث Stash |
| `git stash show -p 'stash@{1}'` | الـDiff الكامل لـStash محدد |
| `git stash branch fix-branch 'stash@{0}'` | إنشاء Branch من Commit أساس الـStash واستعادته هناك |

لاحظ علامات الاقتباس حول `'stash@{1}'`: بعض الـShells (مثل zsh) تعامل `{...}` بشكل خاص، والاقتباس يتجنب المفاجآت.

## أخطاء شائعة (Common Mistakes)

- **نسيان أن الملفات الـUntracked تبقى:** أمر `git stash push` العادي يترك الملفات الجديدة في مجلدك. إن كانت تنتمي إلى العمل المحفوظ، استخدم `-u`. والملفات الـIgnored (مثل `.env`) تحتاج `-a`، وهو نادرًا ما تريده.
- **الحفظ دون رسالة:** بعد مدخلات عدة، لا يخبرك `stash@{2}: WIP on main: 6456ace feat: base` بشيء. استخدم دائمًا `-m` مع وصف واضح.
- **معاملة الـStash كتخزين طويل الأمد:** الـStashes سهلة النسيان ولا تُدفع إلى أي Remote. للعمل الذي ستحتفظ به، اعمل له Commit على Branch بدلًا من ذلك — حتى Commit من نوع `wip:` تنظّفه لاحقًا بـInteractive Rebase.
- **«No local changes to save»:** تعني هذه الرسالة أنه لم يكن هناك شيء لحفظه. ليست خطأ؛ كان مجلدك نظيفًا أصلًا.
- **افتراض أن الـStash مرتبط بالـBranch الخاص به:** يمكن استعادة Stash على أي Branch. هذه ميزة — هكذا تنقل العمل إلى الـBranch الصحيح — لكنها تعني أيضًا أن عليك التحقق على أي Branch أنت قبل الاستعادة.
- **حفظ ملفات مولّدة أو سرية بـ`-a`:** شمول الملفات الـIgnored قد يجرف مخرجات بناء أو بيانات اعتماد. فضّل تسمية ما تحتاجه بالضبط.

## تمرين (Exercise)

1. في مشروع تجريبي، عدّل ملفًا Tracked وأنشئ ملفًا Untracked جديدًا.
2. شغّل `git stash push -m "wip: practice"` وتحقق من `git status`: لاحظ أي ملف بقي.
3. احفظ الملف الـUntracked أيضًا بـ`git stash push -u -m "wip: notes"`، ثم افحص المدخلين بـ`git stash list` و`git stash show -p`.
4. انتقل إلى Branch آخر وارجع، وتأكد أن قائمة الـStash لم تتغير.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-stash](https://git-scm.com/docs/git-stash)
- [Pro Git: Stashing and Cleaning](https://git-scm.com/book/en/v2/Git-Tools-Stashing-and-Cleaning)

---

[السابق: العمل على Worktrees متعددة — `git worktree`](19-working-with-multiple-worktrees.md) · [فهرس مسار Git](README.md) · [التالي: استعادة عمل الـStash — `git stash pop/apply`](21-restoring-stashed-work.md)
