# الدرس 72: Changing a Commit Author or Date

[English version](../../en/git/72-changing-a-commit-author-or-date.md)

## ما هو؟

يخزّن كل Commit هويتين وتاريخين:

- **Author** — من كتب التغيير أصلًا، ومتى (**Author Date**).
- **Committer** — من أنشأ كائن الـCommit هذا، ومتى (**Committer Date**). يختلفان مثلًا بعد Rebase أو عند تطبيق Patch لشخص آخر.

تغيير أي منها يُعيد كتابة الـCommit (الدرس 71): يتغير الـHash، وكذلك Hashes كل الـCommits التالية. الأسباب المعتادة هي إصلاح اسم أو بريد إلكتروني خاطئ (حتى ينسب GitHub الـCommit إليك)، أو تصحيح تاريخ.

```mermaid
flowchart LR
    A["Commit<br/>author: Old Name<br/>date: today"] -->|"git commit --amend<br/>--author / --date"| B["Commit جديد<br/>author: Correct Name<br/>date: corrected<br/>(Hash جديد)"]
```

## لماذا تحتاجه؟

- عملت Commit ببريدك الشخصي بدل بريد العمل، أو باسم مكتوب خطأ، ولا تظهر الـCommits على ملفك في GitHub.
- استوردت تاريخًا من مكان آخر وتحتاج إلى إصلاح الهويات.
- تاريخ Commit خاطئ (مثلًا، كانت ساعة نظامك غير مضبوطة).

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: تغيير آخر Commit

عيّن الـAuthor وAuthor Date بـ`--amend`:

```bash
git commit --amend --no-edit \
  --author="Mubarak Saeed <you@example.com>" \
  --date="2024-01-15T10:00:00+03:00"
```

يُعيّن `--date` **Author Date** فقط. ولتعيين Committer Date أيضًا، مرّره كمتغير بيئة (Environment Variable):

```bash
GIT_COMMITTER_DATE="2024-01-15T10:00:00+03:00" \
git commit --amend --no-edit \
  --author="Mubarak Saeed <you@example.com>" \
  --date="2024-01-15T10:00:00+03:00"
```

تحقق من النتيجة:

```bash
git log -1 --format='author: %an <%ae> %ad | committer: %cn <%ce> %cd' --date=iso
```

### الخطوة 2: إعادة ضبط الـAuthor إلى هويتك المهيأة

إذا أصلحت إعداداتك أولًا (الدرس 1)، ينسخها `--reset-author` إلى الـCommit ويُحدّث Author Date:

```bash
git config user.name "Mubarak Saeed"
git config user.email "you@example.com"
git commit --amend --no-edit --reset-author
```

### الخطوة 3: تغيير Commit أقدم

استخدم Interactive Rebase وتوقف عند الـCommit بـ`edit`:

```bash
git rebase -i HEAD~3
# change "pick" to "edit" on the target commit, save and close
git commit --amend --no-edit --author="Mubarak Saeed <you@example.com>"
git rebase --continue
```

لأول Commit على الإطلاق، ابدأ الـRebase من الجذر (Root):

```bash
git rebase -i --root
```

يُعاد إنشاء كل Commit بعد المعدّل بـHash جديد، وتصبح Committer Dates الخاصة بها «الآن» (وتُحفظ Author Dates الخاصة بها).

### الخطوة 4: تغيير Commits كثيرة دفعة واحدة

عندما يكون لنطاق كامل الهوية الخاطئة، فالتوقف عند كل Commit تلقائيًا ممل. نمط شائع هو عمل Amend أثناء الـRebase فقط عندما يطابق البريد القديم، باستخدام متغيري البيئة `GIT_AUTHOR_NAME` و`GIT_AUTHOR_EMAIL` مع `--reset-author`. ولإعادة كتابة الهوية عبر Repository بأكمله، لدى `git filter-repo` (الدرس 75) خيارا `--name-callback` و`--email-callback` المصممان لهذا.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git commit --amend --author="Name <email>"` | تغيير Author آخر Commit |
| `git commit --amend --date="2024-01-15T10:00:00+03:00"` | تغيير Author Date |
| `GIT_COMMITTER_DATE="..." git commit --amend` | تغيير Committer Date أيضًا |
| `git commit --amend --reset-author` | الـAuthor = هويتك المهيأة، والتاريخ = الآن |
| `git rebase -i HEAD~3` ثم `edit` | التوقف عند Commit أقدم لعمل Amend له |
| `git rebase -i --root` | تضمين أول Commit في الـRebase |
| `git log --format='%an <%ae> %ad' --date=iso` | فحص الـAuthor والتاريخ |

## أخطاء شائعة (Common Mistakes)

- **توقّع أن يغيّر `--date` التاريخين:** يغيّر Author Date فقط. يعرض GitHub Author Date، لكن ترتيب `git log` وبعض الأدوات تستخدم Committer Date.
- **نسيان المنطقة الزمنية (Timezone):** اكتب التواريخ بإزاحة (Offset) مثل `+03:00`؛ وإلا افترض Git منطقتك الزمنية المحلية، وقد لا تكون ما قصدته.
- **إعادة كتابة Commits مدفوعة Push باستخفاف:** إصلاح بريدك على Branch مشترك يُجبر الجميع على إعادة المزامنة. فضّل إصلاح إعداداتك للـCommits القادمة، وأعد كتابة تاريخك غير المشترك فقط — أو نسّق مع الفريق واستخدم `--force-with-lease`.
- **تغيير تأليف شخص آخر:** تصحيح هويتك أنت مقبول؛ وضع اسمك على عمل شخص آخر ليس كذلك.
- **افتراض أن GitHub سيعيد نسبة الـCommits القديمة تلقائيًا:** تتبع النسبةُ البريدَ في الـCommit. بعد إعادة كتابة ودفع قسري Force Push، تُنسب الـCommits الجديدة؛ وتختفي القديمة من الـBranch.

## تمرين (Exercise)

1. في Repository تجريبي، اعمل Commit بـAuthor خاطئ عمدًا باستخدام `--author` وقت الـCommit، ثم أصلحه بـ`--amend --author`.
2. غيّر Author Date إلى الأسبوع الماضي وتحقق بـ`git log --format='%an %ad %cd' --date=iso`. أي تاريخ تحرك؟
3. كرر مع `GIT_COMMITTER_DATE` حتى يتطابق التاريخان.
4. أنشئ ثلاثة Commits، ثم أصلح Author أولها باستخدام `git rebase -i --root` و`edit`. تحقق أي Hashes تغيرت.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)
- [Pro Git: Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History)

---

[السابق: Rewriting History](71-rewriting-history.md) · [فهرس مسار Git](README.md) · [التالي: Squashing Commits](73-squashing-commits.md)
