# الدرس 16: Rebasing History — `git rebase`

[English version](../../en/git/16-rebasing-history.md)

## ما هو؟

أمر `git rebase` ينقل Commits الـBranch الخاص بك لتبدأ من نقطة أحدث. إن تقدّم `main` بينما كنت تعمل على `feature`، فإن Rebase يعيد تشغيل Commits الميزة واحدًا تلو الآخر فوق أحدث `main`، كما لو كنت بدأت الـBranch من هناك اليوم.

ولأن الـCommits تُعاد فوق أب (Parent) مختلف، تصبح Commits جديدة بـHashes جديدة، رغم بقاء تغييراتها ورسائلها كما هي. والنتيجة History مستقيم خطي (Linear) دون Merge Commit.

```mermaid
flowchart LR
    A["base"] --> B["main work"]
    A --> C["feature work<br/>(old hash)"]
    B --> D["feature work replayed<br/>(new hash)"]
```

## لماذا تحتاجه؟

- لتحديث Branch ميزة بأحدث `main` قبل الدمج، مع بقاء الـHistory خطيًا وسهل القراءة.
- لاختبار عملك على أحدث كود مبكرًا، بدل اكتشاف مشكلات الدمج (Integration) وقت الدمج.
- لإعداد Branch نظيف للمراجعة: يرى المراجعون Commits الخاصة بك فقط، بالترتيب، فوق `main` الحالي.

## مثال عملي خطوة خطوة (Practical Example)

1. افترض أن على `main` و`feature` Commits جديدة:

   ```bash
   git log --oneline --graph --all
   ```

   ```text
   * da4db59 feat: feature work
   | * 22da248 feat: main work
   |/
   * 22186d9 feat: base
   ```

2. انتقل إلى الـBranch الذي تريد نقله، واعمل له Rebase فوق `main`:

   ```bash
   git switch feature
   git rebase main
   ```

   ```text
   Successfully rebased and updated refs/heads/feature.
   ```

3. أصبح الـHistory الآن خطيًا، ولـCommit الميزة Hash جديد:

   ```text
   * 953e870 feat: feature work
   * 22da248 feat: main work
   * 22186d9 feat: base
   ```

4. الدمج في `main` الآن Fast-forward بسيط:

   ```bash
   git switch main
   git merge feature
   ```

5. إن تعارض Commit مُعاد تشغيله مع الأساس الجديد، يتوقف الـRebase بعلامات التعارض نفسها التي تعلمتها في الدرس السابق. حلّ الملف، وضعه في Staging Area، وتابع:

   ```bash
   git add app.txt
   git rebase --continue
   ```

   أو تخلَّ عنه وارجع إلى حالة ما قبل الـRebase:

   ```bash
   git rebase --abort
   ```

   تحذير واحد عن الاتجاه: أثناء تعارض Rebase، يكون `HEAD` (جانب «ours» فوق سطر `=======`) هو الـBranch الذي تعمل Rebase *فوقه* (`main`)، والجانب القادم هو الـCommit الخاص بك الذي يُعاد تشغيله. يبدو هذا معكوسًا مقارنة بالدمج، فاقرأ التسميات بعناية.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git rebase main` | إعادة تشغيل Commits الـBranch الحالي فوق `main` |
| `git rebase --continue` | المتابعة بعد حل تعارض |
| `git rebase --skip` | تخطي الـCommit المتعارض حاليًا |
| `git rebase --abort` | إلغاء الـRebase واستعادة الـBranch كما كان |
| `git rebase --onto newbase oldbase` | إعادة تشغيل الـCommits بعد `oldbase` فقط فوق `newbase` |
| `git log --oneline --graph --all` | فحص الـHistory قبل الـRebase وبعده |

## أخطاء شائعة (Common Mistakes)

- **عمل Rebase لـCommits لدى الآخرين أصلًا:** هذه هي القاعدة الذهبية للـRebase — لا تعمل Rebase لـCommits موجودة خارج الـRepository الخاص بك وقد يكون آخرون بنوا عملًا عليها. لأن الـHashes تتغير، ينتهي بزملائك نسخ مكررة ومتباعدة من التغييرات نفسها. اعمل Rebase لعملك غير المنشور بحرية؛ وادمج العمل المشترك بدلًا من ذلك.
- **عمل Rebase في الاتجاه الخطأ:** أمر `git rebase main` وأنت على `feature` ينقل `feature`. وتشغيله وأنت على `main` سيعيد كتابة `main` بدلًا من ذلك. تحقق بـ`git branch --show-current` أولًا.
- **المفاجأة بتغير الـHashes:** هذا بالضبط ما يفعله Rebase. إن كنت دفعت الـBranch أصلًا، فدفع النسخة بعد Rebase يتطلب Force Push (يُغطى في درس لاحق عن Safe Force Push)، وهو سبب آخر لعمل Rebase لـBranches الخاصة بك فقط.
- **عمل Commit أثناء التعارض بدل المتابعة:** بعد الحل ووضع الملف في Staging Area، شغّل `git rebase --continue`، لا `git commit`. يذكّرك Git بهذا في `git status`.
- **استخدام `--skip` دون فهمه:** التخطي يُسقط تغييرات ذلك الـCommit من الـBranch. استخدمه فقط عندما يكون التغيير موجودًا أصلًا في الأساس الجديد.
- **عمل Rebase مع تغييرات غير محفوظة في Commit:** يرفض Git حتى تعمل لها Commit أو Stash، حمايةً لعملك.

## تمرين (Exercise)

1. في مشروع تجريبي، اعمل Commit على `main`، وأنشئ Branch باسم `feature`، واعمل Commit لملف جديد هناك.
2. ارجع إلى `main`، واعمل Commit لملف مختلف، ثم انتقل إلى `feature` وشغّل `git rebase main`.
3. قارن `git log --oneline --graph --all` قبل وبعد، ولاحظ تغيّر Hash الـCommit الخاص بالميزة.
4. ادمج `feature` في `main` وتأكد أنه Fast-forward.
5. كرّر مع تعديل الـBranchَين للسطر نفسه، وحلّ تعارض الـRebase، وأنهِ بـ`git rebase --continue`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)
- [Pro Git: Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)

---

[السابق: حل تعارضات الدمج (Merge Conflicts)](15-resolving-merge-conflicts.md) · [فهرس مسار Git](README.md) · [التالي: Interactive Rebase](17-interactive-rebase.md)
