# الدرس 14: Merging Branches — `git merge`

[English version](../../en/git/14-merging-branches.md)

## ما هو؟

أمر `git merge` يدمج عمل Branch آخر في الـBranch الذي أنت عليه حاليًا. أنت دائمًا تدمج *داخل* الـBranch الحالي، فانتقل أولًا إلى الـBranch الذي يجب أن يستقبل العمل، ثم اذكر اسم الـBranch الذي تريد جلب عمله.

وهناك شكلان شائعان:

- **Fast-forward:** إن لم يتحرك الـBranch الحالي منذ تفرّع الـBranch الآخر، يحرّك Git مؤشر الـBranch الحالي إلى الأمام ببساطة. ولا يُنشأ Commit جديد.
- **Merge Commit:** إن كان للـBranchَين Commits جديدة، ينشئ Git Commit خاصًا له أبوان (Parents) يصل الـHistoryَين.

```mermaid
flowchart LR
    A["main: base"] --> B["main: main work"]
    A --> C["feature: feature work"]
    B --> D["Merge commit<br/>على main"]
    C --> D
```

## لماذا تحتاجه؟

- لإعادة Branch ميزة (Feature) منتهٍ إلى `main`.
- لتحديث Branch الميزة الخاص بك بأحدث عمل من `main`.
- لدمج عمل متوازٍ من أشخاص عدة في History واحد.

## مثال عملي خطوة خطوة (Practical Example)

1. أنهِ العمل على Branch الميزة واعمل له Commit:

   ```bash
   git switch -c feature/login
   echo "login page" > login.txt
   git add login.txt
   git commit -m "feat: add login page"
   ```

2. انتقل إلى الـBranch الذي يستقبل العمل، ثم ادمج:

   ```bash
   git switch main
   git merge feature/login
   ```

   إن لم يكن على `main` Commits جديدة منذ إنشاء الـBranch، سترى Fast-forward:

   ```text
   Updating 7e21567..0ce8b6f
   Fast-forward
    login.txt | 1 +
    1 file changed, 1 insertion(+)
   ```

3. إن تقدّم الـBranchان معًا، ينشئ Git Merge Commit ويفتح محرّرك برسالة جاهزة مثل `Merge branch 'feature/login'`. احفظ وأغلق المحرّر لقبولها. وتبدو النتيجة هكذا:

   ```text
   Merge made by the 'ort' strategy.
    login.txt | 1 +
    1 file changed, 1 insertion(+)
   ```

4. اعرض الـHistory المتصل في مخطط (Graph):

   ```bash
   git log --oneline --graph --all --decorate
   ```

5. بعد نجاح الدمج، لم يعد Branch الميزة لازمًا ويمكن حذفه بأمان:

   ```bash
   git branch -d feature/login
   ```

6. لفرض Merge Commit حتى عندما يكون Fast-forward ممكنًا — وهو مفيد عندما تريد أن يُظهر الـHistory أن الميزة دُمجت كوحدة واحدة — استخدم:

   ```bash
   git merge --no-ff feature/login
   ```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git merge feature/login` | دمج `feature/login` في الـBranch الحالي |
| `git merge --no-ff feature/login` | إنشاء Merge Commit دائمًا، حتى لو كان Fast-forward ممكنًا |
| `git merge --squash feature/login` | وضع تغييرات الـBranch مجمّعة في Staging Area دون Commit؛ وتعمل أنت لها Commit واحدًا |
| `git merge --abort` | إلغاء Merge توقف بسبب تعارضات (Conflicts) واستعادة حالة ما قبل الدمج |
| `git log --oneline --graph --all` | رسم History الـBranches والدمج |
| `git branch --merged` | عرض الـBranches المدمجة أصلًا في الحالي |
| `git branch -d feature/login` | حذف الـBranch بعد دمجه |

## أخطاء شائعة (Common Mistakes)

- **الدمج في الاتجاه الخطأ:** أمر `git merge feature/login` يجلب `feature/login` إلى الـBranch الذي أنت عليه؛ ولا يرسل عملك إلى `feature/login`. تحقق دائمًا بـ`git branch --show-current` أولًا.
- **الدمج مع تغييرات غير محفوظة في Commit:** اعمل Commit أو Stash لعملك أولًا. فقد يرفض Git الدمج إن كان سيستبدل تغييراتك المحلية.
- **توقّع Merge Commit في كل مرة:** الـFast-forward لا ينشئ Merge Commit، وهذا طبيعي. استخدم `--no-ff` فقط إن كان فريقك يريد Merge Commits لتمييز كل ميزة.
- **«Already up to date.»:** تعني هذه الرسالة أن الـBranch الآخر ليس فيه شيء لا يحتويه Branch الخاص بك أصلًا. لم يحدث خطأ.
- **دمج Branch غير موجود:** ستحصل على `merge: nope - not something we can merge`. تحقق من الاسم بـ`git branch`.
- **الذعر عند حدوث تعارض (Conflict):** إن غيّر الـBranchان الأسطر نفسها، يتوقف الدمج ويطلب منك حل التعارض. هذا موضوع الدرس التالي؛ لا شيء يضيع، وأمر `git merge --abort` يعيدك إلى حالة ما قبل الدمج.
- **حذف الـBranch قبل الدمج:** بعد الحذف يصعب العثور على العمل. ادمج أولًا، ثم احذف بالخيار الآمن `git branch -d`.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ Branch باسم `feature/about`، وأضف ملفًا، واعمل Commit.
2. انتقل إلى `main` وادمج الـBranch. لاحظ إن كان Fast-forward.
3. كرّر، لكن هذه المرة اعمل Commit لشيء على `main` قبل الدمج، ولاحظ الـMerge Commit في `git log --oneline --graph --all`.
4. احذف Branchَي الميزة بـ`git branch -d` وتأكد بـ`git branch`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)
- [Pro Git: Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)

---

[السابق: إنشاء الـBranches والتنقل بينها — `git branch` و`git switch`](13-creating-and-switching-branches.md) · [فهرس مسار Git](README.md) · [التالي: حل تعارضات الدمج (Merge Conflicts)](15-resolving-merge-conflicts.md)
