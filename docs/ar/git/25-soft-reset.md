# الدرس 25: Soft Reset — `git reset --soft`

[English version](../../en/git/25-soft-reset.md)

## ما هو؟

أمر `git reset --soft HEAD~1` ينقل الـBranch الخاص بك **Commit واحدًا إلى الخلف**، لكنه يبقي كل تغييرات ذلك الـCommit في **Staging Area**، جاهزة لعمل Commit لها مجددًا.

لا يتغير شيء في ملفاتك، ولا يخرج شيء من Staging Area. يتحرك مؤشر الـBranch فقط. إنه ألطف أشكال `git reset`، وأكثر الطرق أمانًا لـ«إلغاء Commit».

```mermaid
flowchart LR
    A["... → C1 → C2<br/>(HEAD)"] -->|"git reset --soft HEAD~1"| B["... → C1<br/>(HEAD)"]
    B --> C["تغييرات C2:<br/>في Staging Area، جاهزة لـCommit مجددًا"]
```

تعني `HEAD~1` «Commit واحدًا قبل الحالي». و`HEAD~2` ترجع Commitَين، وهكذا.

## لماذا تحتاجه؟

- عملت Commit مبكرًا جدًا وتريد إضافة عمل أكثر إلى الـCommit نفسه.
- تريد إعادة عمل آخر Commit برسالة أفضل أو مجموعة ملفات مختلفة، دون فقدان شيء.
- عملت Commits صغيرة عدة من نوع «work in progress» وتريد دمجها في Commit واحد نظيف قبل المشاركة.

## مثال عملي خطوة خطوة (Practical Example)

1. عملت Commit لملف جديد، ثم قررت أن الـCommit يحتاج عملًا أكثر:

   ```bash
   git add a.txt
   git commit -m "feat: add a"
   git log --oneline
   ```

2. ألغِ الـCommit، مع إبقاء كل شيء في Staging Area:

   ```bash
   git reset --soft HEAD~1
   git status -s
   ```

   ```text
   A  a.txt
   ```

   اختفى الـCommit من `git log`، لكن `a.txt` ما زال في Staging Area (`A ` في العمود الأول) ومحتواه لم يُمسّ.

3. اعمل تغييراتك الإضافية، وضعها في Staging Area، واعمل Commit مجددًا كـCommit واحد:

   ```bash
   git add .
   git commit -m "feat: add a with documentation"
   ```

4. لدمج آخر ثلاثة Commits في واحد، اعمل Soft Reset متجاوزًا الثلاثة، ثم Commit مرة واحدة:

   ```bash
   git reset --soft HEAD~3
   git commit -m "feat: complete feature"
   ```

   تصل تغييرات الـCommits الثلاثة إلى Staging Area معًا.

> **ملاحظة:** الـSoft Reset يعيد كتابة الـHistory — تختفي الـCommits الملغاة من الـBranch. هذا جيد للـCommits المحلية غير المدفوعة. لا تعمل Reset لـCommits دفعتها أصلًا وقد يكون آخرون سحبوها؛ استخدم `git revert` لتلك (الدرس 28). وإن عملت Reset بالخطأ، يمكن لـ`git reflog` إعادة الـCommits (الدرس 29).

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git reset --soft HEAD~1` | إلغاء آخر Commit، مع إبقاء تغييراته في Staging Area |
| `git reset --soft HEAD~3` | إلغاء آخر ثلاثة Commits، مع إبقاء كل التغييرات في Staging Area |
| `git status -s` | التحقق أن التغييرات في Staging Area (`A ` / `M ` في العمود الأول) |
| `git log --oneline` | التحقق أن الـBranch رجع إلى الخلف |
| `git reflog` | العثور على الـCommit الملغى إن عملت Reset بالخطأ |

## أخطاء شائعة (Common Mistakes)

- **عمل Reset لـCommits مدفوعة:** الـSoft Reset يعيد كتابة الـHistory. إن كانت الـCommits مشتركة أصلًا، سيُرفض دفعك التالي أو يحتاج Force، وستتباعد Branches زملائك. اعمل Reset للعمل المحلي فقط.
- **توقّع تغيّر الملفات:** مع `--soft`، لا تُمسّ Working Directory وStaging Area — يتحرك مؤشر الـBranch فقط. إن أردت التغييرات خارج Staging Area، فذلك `--mixed` (الدرس التالي)؛ وإن أردتها محذوفة، فذلك `--hard` (الدرس 27).
- **الرجوع بعيدًا جدًا:** تلغي `HEAD~1` Commit واحدًا. عُدّ بعناية بـ`git log --oneline` قبل عمل Reset لعدة.
- **الذعر بعد Reset خاطئ:** الـCommits الملغاة ما زالت موجودة ومدرجة في `git reflog`؛ يوضح الدرس 29 كيفية استردادها.

## تمرين (Exercise)

1. في مشروع تجريبي، اعمل Commitَين صغيرين، ملفًا لكل منهما.
2. شغّل `git reset --soft HEAD~1` وافحص `git log --oneline` و`git status -s`. أين ذهبت تغييرات الـCommit الثاني؟
3. اعمل Commit مجددًا برسالة أفضل.
4. اعمل ثلاثة Commits صغيرة، وادمجها في واحد بـ`git reset --soft HEAD~3` يليه Commit واحد، وتأكد بـ`git log --oneline`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-reset](https://git-scm.com/docs/git-reset)
- [Pro Git: Reset Demystified](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified)

---

[السابق: تعديل آخر Commit — `git commit --amend`](24-amending-the-last-commit.md) · [فهرس مسار Git](README.md) · [التالي: Mixed Reset — `git reset --mixed`](26-mixed-reset.md)
