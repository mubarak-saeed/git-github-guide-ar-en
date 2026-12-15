# الدرس 84: Feature branches

[English version](../../en/git/84-feature-branches.md)

## ما هو؟

**Feature Branch** هو Branch قصير العمر يُنشأ لقطعة عمل واحدة — ميزة أو إصلاح أو Refactor — ليبقى `main` (أو `develop`، في Git Flow) مستقرًا بينما العمل جارٍ. حين ينتهي العمل ويُراجَع، يندمج الـBranch عودةً ويُحذف.

Feature Branches الجيدة:

- **مركّزة:** Branch واحد، غرض واحد. الإصلاحات غير المرتبطة تذهب على Branch خاص بها.
- **قصيرة العمر:** أيام لا أسابيع، فلا تبتعد كثيرًا عن الـBranch الذي جاءت منه.
- **مسماة بوضوح:** `feature/search` و`fix/login-crash` و`docs/readme` — البادئة تقول نوع العمل، والباقي يقول ما هو.

```mermaid
flowchart LR
    M[main] --> B["feature/search"]
    B --> C1[Commit: search box]
    C1 --> C2[Commit: search results]
    M --> U[main moves on]
    U -.->|merge main in, resolve early| C2
    C2 -->|review + merge| M2[main with search]
    M2 --> D[Delete branch]
```

## لماذا تحتاجه؟

- يستطيع عدة أشخاص العمل بالتوازي دون الدوس على كود بعضهم غير المنتهي.
- يبقى `main` قابلًا للنشر دائمًا؛ والعمل نصف المنتهي يعيش على Branchه فقط.
- تحدث المراجعة على الميزة كاملة دفعة واحدة، عبر Pull Request، قبل أن تصل.
- إن تُركت ميزة، حذف Branchها يزيلها بنظافة — لم يُدمج أي شيء قط.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: إنشاء الـBranch من `main` محدّث

```bash
git switch main
git pull
git switch -c feature/search
```

### الخطوة 2: عمل Commit للعمل بخطوات صغيرة

```bash
printf 'search box\n' > search.txt
git add search.txt
git commit -m "feat: add search box"
```

### الخطوة 3: إبقاء الـBranch محدّثًا بينما `main` يتحرك

افترض أن زميلًا دمج تغيير توثيق في `main` في الأثناء. اجلبه إلى Branchك مبكرًا، بينما التعارضات ما تزال صغيرة:

```bash
git switch main
printf 'main moved\n' >> README.md
git commit -am "docs: update readme"

git switch feature/search
git merge main
```

بديلًا، `git rebase main` يعيد تشغيل Commitsك فوق أحدث `main` لـHistory خطي — لكن اعمل Rebase فقط لـBranch لا يستخدمه أحد آخر، ولا تعمل Rebase أبدًا لـCommits مشتركة أصلًا بطريقة يحظرها فريقك.

### الخطوة 4: Merge عودةً وحذف الـBranch

بعد المراجعة (عادةً عبر Pull Request على GitHub):

```bash
git switch main
git merge --no-ff feature/search
git branch -d feature/search
git log --oneline --graph -6
```

يُظهر الرسم Commits الميزة، ونقطة دمج `main` داخلًا، والـMerge النهائي في `main`.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git switch -c feature/name` | إنشاء Feature Branch والتبديل إليه |
| `git push -u origin feature/name` | نشره لـPull Request ونسخة احتياطية |
| `git merge main` | جلب أحدث `main` إلى Branchك |
| `git rebase main` | إعادة تشغيل Commitsك فوق أحدث `main` |
| `git merge --no-ff feature/name` | Merge الميزة المنتهية مع إبقاء Merge Commit |
| `git branch -d feature/name` | حذف الـBranch المدموج محليًا |
| `git push origin --delete feature/name` | حذف الـBranch المدموج على الـRemote |
| `git branch` | عرض Branches المحلية؛ المدموجة يجب ألا تبقى |

## أخطاء شائعة (Common Mistakes)

- **Branch عملاق واحد لميزات كثيرة:** تصبح المراجعة مستحيلة والـMerge محفوفًا بالمخاطر. قسّم العمل إلى Branches منفصلة.
- **ترك الـBranch يتقادم:** كلما طال عمره، تغيّر `main` تحته أكثر. ادمج `main` داخلًا بانتظام، أو أنهِ وادمج أبكر.
- **التفريع من Feature Branch آخر غير منتهٍ:** ترث Commitsه غير المُراجَعة. تفرّع من `main` (أو `develop` في Git Flow) إلا إن اعتمدت حقًا على ذلك العمل.
- **أسماء غامضة** مثل `test` أو `new` أو `fix2`: لا أحد يستطيع معرفة ما يحتويه الـBranch. استخدم `feature/` أو `fix/` أو `docs/` زائد وصف قصير.
- **عمل Rebase لـBranch مشترك:** إعادة كتابة Commits سحبها الزملاء أصلًا تجبرهم على استرداد مؤلم. ادمج Merge بدلًا من ذلك.
- **نسيان حذف Branches المدموجة:** Branches القديمة تزحم الـRepository وتربك الجميع بشأن ما يزال نشطًا.

## تمرين (Exercise)

1. أنشئ `feature/notes` من `main` واعمل Commit لملف جديد عليه.
2. بدّل إلى `main`، واعمل Commit صغيرًا غير مرتبط، ثم عد وادمج `main` Merge في Feature Branch الخاص بك.
3. أضف Commit آخر على Feature Branch.
4. ادمج الميزة Merge في `main` بـ`--no-ff`، واحذف الـBranch، وافحص النتيجة بـ`git log --oneline --graph -6`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git وGitHub الرسمي:

- [Pro Git: Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)
- [GitHub Docs: GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [Git documentation: git-branch](https://git-scm.com/docs/git-branch)
- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)

---

[السابق: Trunk-based development](83-trunk-based-development.md) · [فهرس مسار Git](README.md) · [التالي: Release branches](85-release-branches.md)
