# الدرس 26: Mixed Reset — `git reset --mixed`

[English version](../../en/git/26-mixed-reset.md)

## ما هو؟

أمر `git reset --mixed HEAD~1` ينقل الـBranch الخاص بك **Commit واحدًا إلى الخلف** و**يخرج** تغييرات ذلك الـCommit من Staging Area، لكنه يبقيها في **Working Directory**. تحتفظ ملفاتك بمحتواها؛ تصبح التغييرات ببساطة تعديلات عادية خارج Staging Area مجددًا، كما لو كتبتها للتو.

و`--mixed` هو الوضع **الافتراضي** لـ`git reset`: أمرا `git reset HEAD~1` و`git reset --mixed HEAD~1` هما الأمر نفسه.

```mermaid
flowchart LR
    A["... → C1 → C2<br/>(HEAD)"] -->|"git reset --mixed HEAD~1"| B["... → C1<br/>(HEAD)"]
    B --> C["تغييرات C2:<br/>في Working Directory، خارج Staging Area"]
```

## لماذا تحتاجه؟

- عملت Commit لمزيج من تغييرات غير مرتبطة وتريد تقسيمها إلى Commits منفصلة ومنطقية.
- عملت Commit للملفات الخطأ وتريد اختيار ما يدخل في الـCommit مجددًا.
- تريد إلغاء Commit وإعادة وضع تغييراته في Staging Area انتقائيًا، ملفًا تلو ملف أو جزءًا (Hunk) تلو جزء.

## مثال عملي خطوة خطوة (Practical Example)

1. عملت Commit لملف جديد، ثم أدركت أنه يجب تقسيمه أو إعادة عمله:

   ```bash
   git add a.txt
   git commit -m "feat: add a"
   ```

2. ألغِ الـCommit، مع إبقاء التغييرات خارج Staging Area:

   ```bash
   git reset --mixed HEAD~1
   git status -s
   ```

   ```text
   ?? a.txt
   ```

   اختفى الـCommit، ولأن `a.txt` أُنشئ في ذلك الـCommit، أصبح الآن مجرد ملف Untracked مجددًا. محتواه لم يُمسّ. (لو كان الـCommit *عدّل* ملفًا موجودًا بدلًا من ذلك، لرأيت ` M` — تعديلًا خارج Staging Area.)

3. ضع في Staging Area ما ينتمي معًا فقط، واعمل Commit في أجزاء منطقية:

   ```bash
   git add a.txt
   git commit -m "feat: add a"
   ```

4. لأن `--mixed` هو الافتراضي، يفعل هذا الشكل الأقصر الشيء نفسه بالضبط:

   ```bash
   git reset HEAD~1
   ```

5. الـMixed Reset يُخرج كل شيء من Staging Area أيضًا دون نقل الـBranch، عندما توجّهه إلى الـCommit الحالي:

   ```bash
   git reset HEAD
   ```

   هذا هو المكافئ الأقدم لـ`git restore --staged .` (الدرس 22).

> **ملاحظة:** مثل الـSoft Reset، يعيد الـMixed Reset كتابة الـHistory — تغادر الـCommits الملغاة الـBranch. استخدمه على الـCommits المحلية غير المدفوعة فقط. وللـCommits المنشورة، استخدم `git revert` (الدرس 28). ويمكن استرداد Reset خاطئ بـ`git reflog` (الدرس 29).

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git reset --mixed HEAD~1` | إلغاء آخر Commit، مع إبقاء تغييراته خارج Staging Area |
| `git reset HEAD~1` | مثل ما سبق — `--mixed` هو الافتراضي |
| `git reset --mixed HEAD~3` | إلغاء آخر ثلاثة Commits، مع إبقاء كل التغييرات خارج Staging Area |
| `git reset HEAD` | إخراج كل شيء من Staging Area دون نقل الـBranch |
| `git status -s` | التحقق أن التغييرات خارج Staging Area (` M` أو `??`) |
| `git reflog` | العثور على الـCommit الملغى إن عملت Reset بالخطأ |

## أخطاء شائعة (Common Mistakes)

- **الخلط بين الـResets الثلاثة:** يبقي `--soft` التغييرات **في Staging Area**، ويبقيها `--mixed` **خارج Staging Area**، و**يحذفها** `--hard` (الدرس التالي). عندما تكتب `git reset` العادي، تحصل على `--mixed`.
- **عمل Reset لـCommits مدفوعة:** هذا يعيد كتابة الـHistory وسيتباعد عن كل من سحب أصلًا. اعمل Reset للعمل المحلي فقط؛ واعمل Revert للعمل المنشور.
- **الظن أن الـMixed Reset يحذف الملفات:** لا يمسّ محتوى الملفات أبدًا. الملف المنشأ في الـCommit الملغى يصبح Untracked (`??`)، لا محذوفًا.
- **فقدان تتبّع ما كان في الـCommit الملغى:** بعد الـReset، يُظهر `git status` و`git diff` ما عاد بالضبط. راجع قبل إعادة الـCommit.

## تمرين (Exercise)

1. في مشروع تجريبي، اعمل Commit لملفين غير مرتبطين في Commit واحد.
2. ألغِه بـ`git reset --mixed HEAD~1` وافحص `git status -s`. كيف يُعرض الملفان؟
3. ضعهما في Staging Area واعمل لهما Commit منفصلين، في Commitَين منطقيين.
4. ضع بعض التغييرات في Staging Area، ثم أخرج كل شيء بـ`git reset HEAD`. قارن مع `git restore --staged .` من الدرس 22.
5. اشرح بكلماتك: ما الفرق بين `--soft` و`--mixed`؟

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-reset](https://git-scm.com/docs/git-reset)
- [Pro Git: Reset Demystified](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified)

---

[السابق: Soft Reset — `git reset --soft`](25-soft-reset.md) · [فهرس مسار Git](README.md) · [التالي: Hard Reset — `git reset --hard`](27-hard-reset.md)
