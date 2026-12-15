# الدرس 71: Rewriting History

[English version](../../en/git/71-rewriting-history.md)

## ما هو؟

إعادة كتابة التاريخ (Rewriting History) تعني استبدال Commits موجودة بنسخ جديدة مصحّحة: إصلاح رسالة، أو تغيير Author، أو دمج عدة Commits في واحد (Squash)، أو إزالة ملف من كل Commit.

الحقيقة الأساسية التي يجب فهمها: **يُحسب Hash الخاص بالـCommit من محتواه** — الـTree والرسالة والـAuthor والتواريخ والـParent. غيّر أيًا منها وستحصل على Commit *مختلف* بـHash *مختلف*. ولأن كل Commit يشير إلى الـParent الخاص به، فإن إعادة كتابة Commit واحد تُجبر Git على إعادة إنشاء **كل Commit بعده** أيضًا، حتى لو لم يتغير محتواها.

```mermaid
flowchart LR
    A["A"] --> B["B (خطأ إملائي في الرسالة)"] --> C["C"]
    A --> B2["B' (رسالة مصحّحة)"] --> C2["C' (المحتوى نفسه،<br/>Hash جديد)"]
```

لا تُحذف الـCommits القديمة فورًا؛ تصبح غير قابلة للوصول (Unreachable) وتبقى قابلة للاسترداد عبر الـReflog لفترة. لكن الـBranch الخاص بك يشير الآن إلى السلسلة الجديدة.

## لماذا تحتاجه؟

- لتنظيف عملك قبل مشاركته: إصلاح أخطاء الرسائل الإملائية، ودمج Commits «wip» (Squash)، وتقسيم Commit فوضوي.
- لتصحيح البيانات الوصفية (Metadata)، مثل اسم Author أو بريد إلكتروني خاطئ.
- في حالة طارئة، لإزالة ملف حساس من كل التاريخ (الدرس 75).

## القاعدة الذهبية (The Golden Rule)

> **لا تُعد كتابة Commits بنى آخرون عملهم عليها أصلًا أبدًا.**

بمجرد أن تدفع Commits Push ويسحبها زملاؤك Pull، تُنشئ إعادة الكتابة تاريخًا موازيًا. وسيُنتج سحبهم التالي عمليات Merge مربكة، أو Commits مكررة، أو تعارضات (Conflicts). إعادة الكتابة آمنة أساسًا في حالتين:

- Commits موجودة على جهازك فقط (لم تُدفع Push بعد).
- Feature Branch خاص بك لا يستخدمه أحد غيرك — وحتى عندها، أخبر فريقك قبل الدفع القسري (Force Push).

إذا كان Commit منشور خاطئًا، ففضّل `git revert` (الدرس 28)، الذي يضيف Commit جديدًا بدل تغيير التاريخ.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: إنشاء نسخة احتياطية أولًا

قبل أي إعادة كتابة، وجّه Branch إلى الحالة الحالية حتى تستطيع العودة:

```bash
git branch backup-before-rewrite
```

### الخطوة 2: إعادة كتابة آخر Commit

```bash
git commit --amend -m "feat: add login form"
```

يستبدل `--amend` آخر Commit بآخر جديد (الدرس 24). ويتغير الـHash الخاص به.

### الخطوة 3: إعادة كتابة Commits أقدم بـInteractive Rebase

لإصلاح رسالة الـCommit قبل الأخير:

```bash
git rebase -i HEAD~3
```

في المحرر، غيّر `pick` إلى `reword` في سطر ذلك الـCommit، واحفظ، وسيعيد Git فتح المحرر لتُصلح الرسالة. Interactive Rebase (الدرس 17) هو أداة إعادة الكتابة الرئيسية: `reword` و`edit` و`squash` و`fixup` و`drop` كلها تُعيد كتابة التاريخ.

بعدها، قارن الـHashes:

```bash
git log --oneline
```

سترى أن الـCommit المعدّل **وكل Commit بعده** لها Hashes جديدة، بينما تحتفظ الـCommits الأسبق بـHashes الخاصة بها.

### الخطوة 4: إذا كنت قد دفعت Push أصلًا

يتطلب تحديث الـRemote الآن دفعًا قسريًا (Force Push)، لأن التاريخين تباعدا:

```bash
git push --force-with-lease
```

يرفض `--force-with-lease` (الدرس 41) الكتابة فوق الـRemote إذا دفع شخص آخر Push في هذه الأثناء. لا تفعل هذا إلا على Branches تخصك وحدك، وحذّر أي شخص ربما سحبها Pull — سيحتاج إلى إعادة ضبط نسخته المحلية على التاريخ الجديد.

### الخطوة 5: التراجع عن إعادة كتابة

إذا سارت إعادة الكتابة بشكل خاطئ، يتذكر الـReflog أين كان الـBranch الخاص بك:

```bash
git reflog
git reset --hard HEAD@{1}   # أو الإدخال الذي قبل الـRebase
```

أو ببساطة أعد الضبط Reset إلى Backup Branch من الخطوة 1.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git branch backup-before-rewrite` | مؤشر أمان قبل إعادة الكتابة |
| `git commit --amend` | استبدال آخر Commit |
| `git rebase -i HEAD~3` | إعادة كتابة آخر 3 Commits تفاعليًا |
| `git push --force-with-lease` | نشر التاريخ المُعاد كتابته بأمان |
| `git reflog` | العثور على أين كان الـBranch يشير قبل إعادة الكتابة |
| `git reset --hard <old-hash>` | التخلي عن إعادة الكتابة والعودة |

## أخطاء شائعة (Common Mistakes)

- **إعادة كتابة تاريخ مشترك:** عمل Rebase أو Amend لـCommits على Branch يستخدمه فريقك، ثم الدفع القسري Force Push. هذه أسرع طريقة لكسر Clone الجميع.
- **نسيان أن الأحفاد (Descendants) يتغيرون أيضًا:** Pull Request أو Tag أو نشر (Deployment) يشير إلى Hash قديم يشير الآن إلى Commit لم يعد على الـBranch.
- **استخدام `--force` بدل `--force-with-lease`:** يستطيع `--force` وحده محو Push زميل بصمت.
- **إعادة الكتابة دون نسخة احتياطية:** الـReflog ينقذك عادة، لكن Backup Branch أبسط ويبقى مدة أطول.
- **الظن أن إعادة الكتابة تمحو البيانات فورًا:** تبقى الـCommits القديمة في الـRepository (وفي Clones أخرى) حتى جمع القمامة (Garbage Collection). للأسرار، انظر الدرس 75 — وبدّل السر (Rotate) على أي حال.

## تمرين (Exercise)

1. في Repository تجريبي، أنشئ ثلاثة Commits، الأوسط منها بخطأ إملائي في رسالته.
2. أنشئ Backup Branch، ثم أصلح الخطأ الإملائي بـ`git rebase -i HEAD~3` و`reword`.
3. شغّل `git log --oneline` ولاحظ أي Hashes تغيرت وأيها لم يتغير.
4. تراجع عن إعادة الكتابة باستخدام الـReflog، وتأكد أن الخطأ الإملائي عاد، ثم أعد الإصلاح.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)
- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Pro Git: Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History)

---

[السابق: Bare Repositories](70-bare-repositories.md) · [فهرس مسار Git](README.md) · [التالي: Changing a Commit Author or Date](72-changing-a-commit-author-or-date.md)
