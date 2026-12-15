# الدرس 74: Splitting a Large Commit

[English version](../../en/git/74-splitting-a-large-commit.md)

## ما هو؟

التقسيم (Splitting) هو عكس الدمج Squashing (الدرس 73): Commit واحد يخلط عدة تغييرات غير مترابطة يُفكك ويُعاد عمل Commit له كسلسلة من Commits أصغر وذرية (Atomic) — واحد لكل تغيير منطقي.

```mermaid
flowchart LR
    A["Commit كبير واحد<br/>feature + refactor + fix"] -->|"reset، ثم Stage<br/>على أجزاء"| B["feat: ..."]
    B --> C["refactor: ..."]
    C --> D["fix: ..."]
```

يبقى المحتوى الإجمالي نفسه؛ يتغير فقط كيف يُجمّع في Commits. وككل إعادة كتابة، تحصل الـCommits الجديدة على Hashes جديدة.

## لماذا تحتاجه؟

- يستطيع المراجعون فهم كل موضوع أو الموافقة عليه أو طلب تغييرات فيه بدل مواجهة Diff ضخم واحد.
- إصلاح Bug مدفون داخل Feature Commit يمكن عمل Cherry-pick أو Revert له وحده.
- يصبح `git bisect` (الدرس 31) و`git blame` (الدرس 32) أدق بكثير.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: تقسيم آخر Commit

لنفترض أن آخر Commit لمس `x.txt` (Feature) و`y.txt` (إصلاح غير مترابط):

```bash
git reset HEAD~1
git status
```

Reset عادي (Mixed) يلغي الـCommit لكنه يحتفظ بكل التغييرات في مجلد عملك، دون Stage. الآن اعمل Commit لها على أجزاء:

```bash
git add x.txt
git commit -m "feat: add x"
git add y.txt
git commit -m "fix: correct y"
```

### الخطوة 2: تقسيم تغييرات داخل ملف واحد

عندما يحتوي ملف واحد تغييرين غير مترابطين، اعمل Stage لهما جزءًا جزءًا (Hunk) بـ`git add -p` (Patch Mode):

```bash
git add -p app.txt
```

يعرض Git كل Hunk ويسأل `Stage this hunk [y,n,q,a,d,s,e,?]?`:

- `y` — عمل Stage لهذا الـHunk
- `n` — تركه لـCommit لاحق
- `s` — تقسيم الـHunk إلى أجزاء أصغر (عندما تكون التغييرات متقاربة)
- `e` — تحرير الـHunk يدويًا لتحكم كامل

اعمل Stage للموضوع الأول، واعمل Commit له، ثم اعمل Stage للباقي:

```bash
git add -p app.txt      # answer y only for the feature hunks
git diff --cached       # verify exactly what is staged
git commit -m "feat: ..."
git add app.txt
git commit -m "refactor: ..."
```

تحقق دائمًا من `git diff --cached` قبل عمل Commit لـStage جزئي — يعرض بدقة ما سيدخل الـCommit.

### الخطوة 3: تقسيم Commit أقدم

استخدم Interactive Rebase وتوقف عند الـCommit بـ`edit`:

```bash
git rebase -i HEAD~3
# change "pick" to "edit" on the large commit
git reset HEAD^          # uncommit it, keeping its changes
git add <first part>
git commit -m "feat: first part"
git add <second part>
git commit -m "fix: second part"
git rebase --continue
```

يعيد Git بعدها تشغيل الـCommits التالية فوق أجزائك المقسّمة. إذا لمس Commit لاحق الأسطر نفسها، فقد تحتاج إلى حل تعارض (Conflict).

### الخطوة 4: التحقق أن شيئًا لم يُفقد

يجب أن يطابق الـTree النهائي الأصلي. قارن مع Backup Branch (الدرس 71) أو الـHash الأصلي من الـReflog:

```bash
git diff <original-hash> HEAD
```

Diff فارغ يعني أن التقسيم غيّر التجميع فقط، لا المحتوى.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git reset HEAD~1` | إلغاء آخر Commit، والاحتفاظ بالتغييرات دون Stage |
| `git add -p file.txt` | عمل Stage لـHunks مختارة من ملف |
| `git diff --cached` | التحقق مما هو معمول له Stage قبل الـCommit |
| `git rebase -i HEAD~3` + `edit` | التوقف عند Commit أقدم لتقسيمه |
| `git reset HEAD^` (أثناء Rebase) | إلغاء Commit الـCommit المتوقف عنده |
| `git diff <original> HEAD` | تأكيد أن التقسيم حافظ على المحتوى |

## أخطاء شائعة (Common Mistakes)

- **تقسيم Commits منشورة:** تنطبق القاعدة الذهبية نفسها — قسّم فقط تاريخًا لم يبنِ آخرون عملهم عليه، أو نسّق دفعًا قسريًا Force Push بـ`--force-with-lease`.
- **عمل Commit دون التحقق من الـDiff المعمول له Stage:** مع `git add -p` من السهل عمل Stage لـHunk واحد زائد. `git diff --cached` هو فحص الأمان الخاص بك.
- **ترك Working Tree متسخًا في منتصف التقسيم:** نسيان Hunk متبقٍ يعني أن المحتوى النهائي يختلف عن الأصلي. اختم بـ`git status` نظيف وفحص الـDiff الفارغ أعلاه.
- **التقسيم إلى أجزاء لا تقف وحدها:** مثاليًا كل Commit ناتج ما زال يُبنى (Build) ويجتاز الاختبارات، حتى يبقى Bisect مفيدًا. رتّب الأجزاء بحيث تأتي التبعيات (Dependencies) أولًا.
- **استخدام `git reset --hard` بالخطأ:** ذلك يتجاهل التغييرات بدل إلغاء Stage لها. للتقسيم تريد Mixed Reset الافتراضي.

## تمرين (Exercise)

1. في Repository تجريبي، أنشئ Commit واحدًا يضيف ملفين غير مترابطين.
2. قسّمه إلى Commitين باستخدام `git reset HEAD~1` و`git add` انتقائي.
3. حرّر ملفًا واحدًا في موضعين متباعدين، واعمل Commit للتغييرين معًا، ثم قسّمهما بـ`git add -p`.
4. تحقق بـ`git diff <original-hash> HEAD` أن شيئًا لم يتغير إجمالًا.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-add](https://git-scm.com/docs/git-add)
- [Git documentation: git-reset](https://git-scm.com/docs/git-reset)
- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)

---

[السابق: Squashing Commits](73-squashing-commits.md) · [فهرس مسار Git](README.md) · [التالي: Removing a Sensitive File from All History — `git filter-repo`](75-removing-a-sensitive-file-from-all-history.md)
