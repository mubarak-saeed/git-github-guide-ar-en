# الدرس 73: Squashing Commits

[English version](../../en/git/73-squashing-commits.md)

## ما هو؟

الدمج (Squashing) يجمع عدة Commits في Commit واحد. يحوّل سلسلة عمل قيد التنفيذ فوضوية — `wip`، `fix typo`، `try again`، `finally works` — إلى Commit واحد نظيف يصف التغيير المنتهي.

```mermaid
flowchart LR
    A["wip"] --> B["fix typo"] --> C["try again"]
    D["feat: add search<br/>(Commit واحد)"]
    C -.->|"squash"| D
```

Squashing هو إعادة كتابة للتاريخ (الدرس 71): الـCommit الناتج جديد، بـHash جديد.

## لماذا تحتاجه؟

- لإبقاء تاريخ المشروع مقروءًا: Commit واحد لكل تغيير منطقي (Atomic Commits، الدرس 87).
- لتسهيل المراجعة: يرى المراجعون التغيير النهائي، لا بداياتك الخاطئة.
- لجعل التراجع (Revert) عن Feature أو عمل Cherry-pick لها عملية واحدة.

## مثال عملي خطوة خطوة (Practical Example)

### الطريقة 1: Interactive Rebase (الأكثر شيوعًا)

لنفترض أن آخر ثلاثة Commits يجب أن تصبح واحدًا:

```bash
git log --oneline
git rebase -i HEAD~3
```

يسرد المحرر الـCommits من الأقدم أولًا:

```text
pick a1b2c3d feat: add search box
pick d4e5f6a wip
pick 7890abc fix typo
```

غيّر `pick` إلى `squash` (أو `s`) في كل سطر عدا الأول:

```text
pick a1b2c3d feat: add search box
squash d4e5f6a wip
squash 7890abc fix typo
```

احفظ وأغلق. سيفتح Git المحرر مجددًا بكل الرسائل الثلاث مدمجة، لتكتب رسالة واحدة نظيفة. احذف أسطر «wip» واحتفظ بوصف سليم.

استخدم `fixup` (أو `f`) بدل `squash` عندما تريد تجاهل رسالة ذلك الـCommit تمامًا دون أن تُسأل عن التحرير.

### الطريقة 2: Soft Reset

لدمج آخر N من الـCommits في واحد (Squash)، Soft Reset أسرع:

```bash
git reset --soft HEAD~3
git commit -m "feat: add search"
```

يُرجع `--soft` (الدرس 25) الـBranch ثلاثة Commits إلى الوراء لكنه يحتفظ بكل تغييراتها معمولًا لها Stage، جاهزة لـCommit جديد واحد.

### الطريقة 3: دمج Branch كامل عند الـMerge (Squash)

عند دمج Feature Branch، تستطيع طيّ كل Commits الخاصة به في واحد على الـBranch الهدف:

```bash
git switch main
git merge --squash feature/search
git commit -m "feat: add search"
```

يعمل `git merge --squash` Stage لإجمالي تغييرات الـBranch دون إنشاء Merge Commit ودون تسجيل الـBranch كمدموج. يبقى Feature Branch موجودًا؛ احذفه بعدها إذا لم تعد تحتاجه. تستخدم فرق كثيرة هذا (أو زر «Squash and merge» في GitHub) حتى يحصل `main` على Commit واحد لكل Feature.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git rebase -i HEAD~3` | الدمج Squash بين آخر 3 Commits (`squash`/`fixup`) |
| `git reset --soft HEAD~3` + `git commit` | طيّ آخر 3 Commits في واحد |
| `git merge --squash branch` + `git commit` | طيّ Branch كامل في Commit واحد |
| `git log --oneline` | فحص السلسلة قبل وبعد |

## أخطاء شائعة (Common Mistakes)

- **دمج Commits مشتركة (Squash):** إذا سحب زملاؤك تلك الـCommits Pull أصلًا، فالدمج والدفع القسري Force Push يكسران تاريخهم. ادمج عملك غير المدفوع فقط، أو Branch الخاص بك قبل الدمج Merge.
- **دمج تغييرات غير مترابطة معًا:** Commit عملاق واحد يخلط Feature وRefactor وإصلاح Bug هو عكس الهدف. ادمج للوصول إلى Commits *ذرية (Atomic)*، لا للوصول إلى Commit *واحد*.
- **فقدان تفاصيل رسائل مفيدة:** مع `squash`، يعرض Git كل الرسائل لتدمجها بعناية. مع `fixup`، تُتجاهل الرسائل — استخدمه فقط للـCommits المؤقتة حقًا.
- **نسيان أن `merge --squash` لا يعلّم الـBranch كمدموج:** سيظل Git يعتبر الـBranch غير مدموج، فقد يرفض `git branch -d` حذفه؛ تحقق أن التغييرات وصلت، ثم استخدم `-D` إن كان مناسبًا.
- **الدمج Squash عبر Merge Commit بـRebase عادي:** يُسطّح Interactive Rebase عمليات الـMerge افتراضيًا. تجنب عمل Rebase لنطاقات تحتوي Merge Commits ما لم تفهم `--rebase-merges`.

## تمرين (Exercise)

1. في Repository تجريبي، اعمل ثلاثة Commits صغيرة برسائل `wip` و`wip 2` و`fix`.
2. ادمجها Squash في واحد بـ`git rebase -i HEAD~3`، كاتبًا رسالة نهائية نظيفة.
3. اعمل ثلاثة Commits أخرى وادمجها بطريقة Soft Reset. قارن التجربة.
4. أنشئ Feature Branch بـCommitين، ثم أنزله على `main` بـ`git merge --squash`. تحقق بـ`git log --oneline --graph --all`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)
- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)
- [Git documentation: git-reset](https://git-scm.com/docs/git-reset)

---

[السابق: Changing a Commit Author or Date](72-changing-a-commit-author-or-date.md) · [فهرس مسار Git](README.md) · [التالي: Splitting a Large Commit](74-splitting-a-large-commit.md)
