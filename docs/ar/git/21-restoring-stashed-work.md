# الدرس 21: Restoring Stashed Work — `git stash pop/apply`

[English version](../../en/git/21-restoring-stashed-work.md)

## ما هو؟

الاستعادة تعيد تغييرات الـStash إلى مجلد عملك. وهناك طريقتان:

- `git stash pop` يستعيد أحدث Stash **ويزيله** من قائمة الـStash.
- `git stash apply` يستعيد Stash لكن **يبقيه** في القائمة، لتطبّقه مجددًا في مكان آخر.

كلاهما يعمل كدمج صغير: يجمع Git تغييرات الـStash مع مجلدك الحالي، وإن تغيّرت الأسطر نفسها في المكانين، تحلّ تعارضًا كما في الدمج.

```mermaid
flowchart LR
    S["stash@{0}"] --> P["git stash pop<br/>استعادة + إزالة المدخل"]
    S --> A["git stash apply<br/>استعادة + إبقاء المدخل"]
    P --> W["التغييرات عادت<br/>إلى مجلدك"]
    A --> W
```

## لماذا تحتاجه؟

- لاستئناف العمل الذي حفظته من أجل مهمة عاجلة.
- لنقل التغييرات إلى الـBranch الصحيح: احفظ على الـBranch الخطأ، وانتقل، ثم استعد بـPop.
- لتجربة التغييرات نفسها على أكثر من Branch بـ`apply`.

## مثال عملي خطوة خطوة (Practical Example)

1. تحقق مما هو محفوظ، ثم استعد أحدث مدخل وأزله من القائمة:

   ```bash
   git stash list
   git stash pop
   ```

   ```text
   On branch main
   Changes not staged for commit:
           modified:   app.txt

   Dropped refs/stash@{0} (51f3ca511229f02f5f61b1f9b34ecd713e150481)
   ```

   يؤكد سطر `Dropped` أن المدخل أُزيل بعد استعادة ناجحة. عادت تغييراتك كتعديلات غير محفوظة في Commit، جاهزة للمتابعة أو الـCommit.

2. للاستعادة دون إزالة المدخل — مثلًا لتطبيق التغييرات نفسها على Branch آخر أيضًا — استخدم `apply`:

   ```bash
   git stash apply
   ```

3. لاستعادة مدخل أقدم محدد بدل الأحدث، سمِّه (مقتبسًا، حتى لا توسّع Shells مثل zsh الأقواس):

   ```bash
   git stash apply 'stash@{1}'
   git stash pop 'stash@{1}'
   ```

4. افتراضيًا، تعود التغييرات التي كانت في Staging Area عند الحفظ **خارج Staging Area**. ولاستعادة تقسيم Staged/Unstaged كما كان بالضبط، أضف `--index`:

   ```bash
   git stash pop --index
   ```

5. إن تعارضت الاستعادة مع ملفاتك الحالية، يبلّغ Git عن تعارض و — وهو مهم — **يبقي مدخل الـStash**:

   ```text
   CONFLICT (content): Merge conflict in app.txt
   The stash entry is kept in case you need it again.
   ```

   حلّ الملف كما في درس تعارضات الدمج (تسمّي العلامات الجانبين `Updated upstream` و`Stashed changes`)، وضعه في Staging Area، واعمل Commit أو تابع العمل. وبمجرد رضاك، أزل المدخل المُبقى بنفسك:

   ```bash
   git stash drop
   ```

6. لتجاهل Stash دون استعادته، أو مسح القائمة كلها:

   ```bash
   git stash drop 'stash@{1}'
   git stash clear
   ```

   يزيل `clear` كل مدخل دفعة واحدة ولا يمكن التراجع عنه عبر قائمة الـStash، فتحقق من `git stash list` أولًا.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git stash pop` | استعادة أحدث Stash وإزالة مدخله |
| `git stash apply` | استعادة أحدث Stash وإبقاء مدخله |
| `git stash pop 'stash@{1}'` | استعادة مدخل محدد وإزالته |
| `git stash apply 'stash@{1}'` | استعادة مدخل محدد وإبقاؤه |
| `git stash pop --index` | الاستعادة مع الحفاظ على ما كان في Staging Area |
| `git stash list` | عرض المدخلات، الأحدث أولًا |
| `git stash show -p 'stash@{1}'` | فحص Diff مدخل قبل الاستعادة |
| `git stash drop 'stash@{1}'` | حذف مدخل واحد دون استعادته |
| `git stash clear` | حذف كل المدخلات |
| `git stash branch fix-branch 'stash@{0}'` | الاستعادة على Branch جديد منشأ من Commit أساس الـStash |

## أخطاء شائعة (Common Mistakes)

- **الاستعادة على الـBranch الخطأ:** يمكن تطبيق Stash على أي Branch. تحقق بـ`git branch --show-current` قبل Pop، خصوصًا عندما حُفظ الـStash في مكان آخر.
- **Pop مع مجلد غير نظيف:** إن مسّت تغييراتك الحالية غير المحفوظة في Commit الأسطر نفسها كالـStash، تحصل على تعارض. اعمل Commit أو Stash لعملك الحالي أولًا، أو استعد على مجلد نظيف.
- **فقدان تقسيم Staged/Unstaged:** دون `--index`، يعود كل شيء خارج Staging Area. إن كان التقسيم مهمًا، عليك إعادة الوضع في Staging Area انتقائيًا — أو Pop بـ`--index` في المرة التالية.
- **افتراض أن Pop المتعارض أزال المدخل:** لم يزله؛ يبقيه Git ويقول ذلك. بعد الحل، أسقطه يدويًا، وإلا قد تطبّق العمل نفسه مرتين لاحقًا.
- **تطبيق الـStash نفسه مرتين بالخطأ:** لأن `apply` يبقي المدخل، من السهل استعادته مجددًا وتكرار التغييرات. فضّل `pop` ما لم تحتج عمدًا إبقاء المدخل.
- **مسح القائمة «للترتيب»:** يحذف `git stash clear` كل مدخل، بما فيها ما قصدت إبقاءه. أسقط المدخلات واحدًا تلو الآخر بعد التحقق من `git stash list`.
- **«No stash entries found.»:** الـPop مع قائمة فارغة غير ضار؛ يعني ببساطة أنه لا شيء لاستعادته.

## تمرين (Exercise)

1. في مشروع تجريبي، احفظ تغييرًا برسالة، ثم استعده بـ`git stash pop` وتأكد أن قائمة الـStash فارغة.
2. احفظ مجددًا، واستعد بـ`git stash apply`، وتأكد أن المدخل يبقى. أسقطه بـ`git stash drop`.
3. ضع تغييرًا في Staging Area، واحفظه، واستعده مرة دون `--index` ومرة مع `--index`، وقارن `git status` في كل مرة.
4. أنشئ تعارضًا عمدًا: احفظ تغييرًا لسطر، واعمل Commit لتغيير مختلف للسطر نفسه، ثم Pop. حلّ التعارض وأسقط المدخل المُبقى.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-stash](https://git-scm.com/docs/git-stash)
- [Pro Git: Stashing and Cleaning](https://git-scm.com/book/en/v2/Git-Tools-Stashing-and-Cleaning)

---

[السابق: حفظ العمل مؤقتًا — `git stash`](20-stashing-work-in-progress.md) · [فهرس مسار Git](README.md) · [التالي في الخطة: فهرس مسار Git — الدرس 22 قادم](README.md)
