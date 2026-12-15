# الدرس 82: GitHub Flow

[English version](../../en/git/82-github-flow.md)

## ما هو؟

**GitHub Flow** سير عمل خفيف مبني حول Branch واحد طويل العمر، `main`، وBranches قصيرة العمر لكل شيء آخر:

1. أنشئ Branch من `main` باسم وصفي.
2. اعمل Commits على ذلك الـBranch.
3. افتح **Pull Request** ليستطيع الفريق مراجعة التغيير ومناقشته.
4. عالج تعليقات المراجعة بـCommits إضافية على الـBranch نفسه.
5. ادمج Merge الـPull Request في `main` متى اعتُمد ونجحت الفحوصات (Checks).
6. احذف الـBranch، وانشر `main` (Deploy).

لا Branch `develop` ولا Release Branch: `main` قابل للنشر دائمًا، والـMerge هو ما يجعل التغيير جاهزًا للإطلاق.

```mermaid
flowchart LR
    M[main] --> B["feature/profile-page"]
    B --> C[Commits]
    C --> PR[Pull request + review]
    PR -->|approved, checks pass| M2["Merge into main"]
    M2 --> DEP[Deploy main]
    M2 --> DEL[Delete branch]
```

## لماذا تحتاجه؟

- يناسب **النشر المستمر (Continuous Deployment)**: تطبيقات ويب وخدمات تُطلق مرات عديدة في اليوم.
- Branch تكامل واحد يعني Branches طويلة العمر أقل تتباعد عن بعضها وMerges مؤلمة أقل.
- الـPull Request هو بوابة الجودة: المراجعة والنقاش والفحوصات الآلية تحدث قبل أن يصل أي شيء إلى `main`.
- أبسط في التعليم والاتباع من Git Flow، مع إبقاء `main` محميًا وقابلًا للإصدار.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: التفريع من `main` محدّث

```bash
git switch main
git pull
git switch -c feature/profile-page
```

### الخطوة 2: عمل Commit للعمل بخطوات صغيرة

```bash
printf 'profile page\n' > profile.txt
git add profile.txt
git commit -m "feat: add profile page"
```

### الخطوة 3: دفع الـBranch Push وفتح Pull Request

```bash
git push -u origin feature/profile-page
```

ثم افتح Pull Request على GitHub من `feature/profile-page` إلى `main`، وصِف ما تغيّر وكيف تختبره، واطلب مراجعة. ادفع Commits إضافية Push إلى الـBranch نفسه للرد على التعليقات — يتحدّث الـPull Request تلقائيًا.

### الخطوة 4: Merge والتنظيف

بعد الاعتماد وفحوصات خضراء، ادمج الـPull Request على GitHub. محليًا، زامِن واحذف نسختك من الـBranch:

```bash
git switch main
git pull
git branch -d feature/profile-page
```

إن دمجت محليًا بدلًا من ذلك (مثلًا في Repository تجريبي بلا Remote)، فالمكافئ هو:

```bash
git switch main
git merge --no-ff feature/profile-page -m "Merge pull request #12 from feature/profile-page"
git branch -d feature/profile-page
git log --oneline -3
```

يسجّل Merge Commit أن الميزة وصلت عبر Pull Request مُراجَع، و`main` يحتوي الآن صفحة الملف الشخصي، جاهزًا للنشر.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git switch main && git pull` | البدء من أحدث `main` |
| `git switch -c feature/name` | إنشاء Branch قصير العمر |
| `git push -u origin feature/name` | نشر الـBranch ليُفتح Pull Request |
| `git push` | دفع إصلاحات المراجعة Push إلى الـPull Request نفسه |
| `git switch main && git pull` | مزامنة `main` بعد الـMerge |
| `git branch -d feature/name` | حذف الـBranch المدموج محليًا |
| `git log --oneline -3` | تأكيد وصول الـMerge إلى `main` |

## أخطاء شائعة (Common Mistakes)

- **عمل Commit مباشرةً على `main`:** كل تغيير، مهما صغُر، يمر عبر Branch وPull Request، فيُراجَع ويُفحص.
- **Branches طويلة العمر:** Branch يعيش أسابيع يتباعد عن `main` ويندمج بألم. أبقِ Branches صغيرة وادمج خلال أيام.
- **التفريع من `main` قديم:** اسحب Pull أولًا؛ البدء من كود قديم يخلق تعارضات يمكن تجنبها.
- **Merge مع فحوصات فاشلة أو تعليقات غير محسومة:** بوابة الـPull Request تعمل فقط إن منعت الفحوصات الحمراء الـMerge فعلًا. قواعد حماية Branch على GitHub تستطيع فرض هذا.
- **إبقاء Branches مدموجة:** احذفها على GitHub ومحليًا؛ فالـPull Request وMerge Commit يحفظان السجل.
- **استخدام GitHub Flow حين يجب دعم عدة إصدارات مُطلقة:** إن احتاجت إصدارات قديمة Branches صيانة، يناسب Git Flow أو Release Branches الصريحة أكثر.

## تمرين (Exercise)

1. في Repository تجريبي، أنشئ `feature/about-page` من `main` واعمل Commit لتغيير صغير.
2. ادفعه Push إن كان لديك Remote، وافتح Pull Request، واكتب وصفًا بخطوات اختبار. بلا Remote، حاكِ الـMerge محليًا بـ`--no-ff` كما في الأعلى.
3. أضف Commit ثانيًا يرد على تعليق مراجعة متخيَّل قبل الـMerge.
4. ادمج Merge في `main`، واحذف الـBranch، وأكّد بـ`git log --oneline -3` أن `main` يحتوي الـCommitين.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git وGitHub الرسمي:

- [GitHub Docs: GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [GitHub Docs: About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
- [Pro Git: Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
- [Git documentation: git-push](https://git-scm.com/docs/git-push)

---

[السابق: Git Flow](81-git-flow.md) · [فهرس مسار Git](README.md) · [التالي: Trunk-based development](83-trunk-based-development.md)
