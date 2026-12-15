# الدرس 81: Git Flow

[English version](../../en/git/81-git-flow.md)

## ما هو؟

**Git Flow** نموذج تفرّع (Branching Model) اقترحه Vincent Driessen، يمنح كل نوع من العمل نوعه الخاص من Branches:

- **`main`** (المسمى `master` في المقال الأصلي) يعكس دائمًا كودًا جاهزًا للإنتاج (Production). كل Commit عليه إصدار، موسوم عادةً بـVersion Tag.
- **`develop`** هو Branch التكامل (Integration Branch): الميزات المنتهية تصل إليه أولًا، ومنه يُجمَّع الإصدار التالي.
- Branches **`feature/*`** تبدأ من `develop` وتندمج Merge عودةً إلى `develop`.
- Branches **`release/*`** تبدأ من `develop`، وتثبّت إصدارًا، ثم تندمج في كلٍّ من `main` و`develop`.
- Branches **`hotfix/*`** تبدأ من `main`، وتصلح الإنتاج على عجل، ثم تندمج في كلٍّ من `main` و`develop`.

Git Flow اتفاق (Convention)، لا ميزة في Git: أوامر `git switch` و`git merge` و`git tag` العادية تنفّذه. وأدوات مثل `git flow` تؤتمت تلك الخطوات فقط.

```mermaid
flowchart LR
    F["feature/login"] -->|merge| D[develop]
    D --> R["release/1.0"]
    R -->|merge + tag v1.0.0| M[main]
    R -->|merge back| D
    M --> H["hotfix/1.0.1"]
    H -->|merge + tag| M
    H -->|merge back| D
```

## لماذا تحتاجه؟

- يناسب البرمجيات ذات **الإصدارات المجدولة المرقّمة بالإصدارات** — مثلًا تطبيق سطح مكتب أو مكتبة — حيث قد تحتاج عدة إصدارات دعمًا في وقت واحد.
- يبقى `main` نظيفًا وقابلًا للإصدار، بينما يتراكم العمل غير المنتهي بأمان على `develop`.
- يعرف الجميع أين ينتمي كل تغيير: للميزة أو إصلاح الإصدار أو Hotfix الطارئ مسار محدد لكلٍّ منها.
- **ليس** الخيار الصحيح لكل فريق: لتطبيقات الويب المنشورة باستمرار يضيف إجراءات زائدة، وGitHub Flow (الدرس التالي) أو Trunk-Based Development (الدرس 83) يناسب عادةً أكثر. حتى المؤلف الأصلي أضاف لاحقًا ملاحظة تقول ذلك بالضبط.

## مثال عملي خطوة خطوة (Practical Example)

ابدأ من Repository فيه Branch `main` يحمل Commit أوليًا أصلًا.

### الخطوة 1: إنشاء `develop` وFeature Branch

```bash
git switch -c develop
git switch -c feature/login develop
```

اعمل واعمل Commit للعمل على Feature Branch:

```bash
printf 'login form\n' > login.txt
git add login.txt
git commit -m "feat: add login form"
```

### الخطوة 2: Merge الميزة في `develop`

```bash
git switch develop
git merge --no-ff feature/login
git branch -d feature/login
```

`--no-ff` يبقي Merge Commit، فيُظهر History أن هذه الـCommits وصلت معًا كميزة واحدة.

### الخطوة 3: قطع Release Branch وتثبيته

```bash
git switch -c release/1.0 develop
printf 'version = "1.0.0"\n' > app.txt
git commit -am "chore(release): bump version to 1.0.0"
```

إصلاحات الأخطاء وتحضير الإصدار فقط على هذا الـBranch — لا ميزات جديدة.

### الخطوة 4: Merge الإصدار في `main` ووسمه وMerge عودةً

```bash
git switch main
git merge --no-ff release/1.0
git tag -a v1.0.0 -m "Release 1.0.0"

git switch develop
git merge --no-ff release/1.0
git branch -d release/1.0
```

الـMerge عودةً إلى `develop` ضروري: بدونه ستغيب زيادة رقم الإصدار وأي إصلاحات إصدار عن الإصدار التالي.

### الخطوة 5: فحص النتيجة

```bash
git log --oneline --graph --decorate --all
```

سترى `main` يحمل Tag `v1.0.0`، و`develop` يحتوي الميزة والإصدار المدموج عودةً، والـBranches قصيرة العمر محذوفة أصلًا.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git switch -c develop` | إنشاء Branch التكامل (مرة واحدة) |
| `git switch -c feature/name develop` | بدء ميزة من `develop` |
| `git merge --no-ff feature/name` | Merge ميزة منتهية في `develop` مع إبقاء Merge Commit |
| `git switch -c release/1.0 develop` | بدء تثبيت الإصدار 1.0 |
| `git switch -c hotfix/1.0.1 main` | بدء إصلاح إنتاج عاجل من `main` |
| `git tag -a v1.0.0 -m "Release 1.0.0"` | وسم Commit الإصدار على `main` |
| `git branch -d feature/name` | حذف Branch قصير العمر مدموج |
| `git log --oneline --graph --decorate --all` | عرض بنية التفرّع كاملة |

## أخطاء شائعة (Common Mistakes)

- **عمل Commit مباشرةً على `main` أو `develop`:** في Git Flow كلاهما نقطتا تكامل، لا مكانا عمل. كل العمل يحدث على Branches `feature/*` أو `release/*` أو `hotfix/*`.
- **تفريع ميزة من `main`:** الميزات تبدأ من `develop`؛ والتفريع من `main` يفوّت كل ما دُمج أصلًا للإصدار التالي.
- **نسيان Merge `release/*` أو `hotfix/*` عودةً إلى `develop`:** عندها يوجد الإصلاح في الإنتاج لا في الإصدار التالي، فيعود الخطأ.
- **إضافة ميزات إلى Release Branch:** Release Branch يثبّت فقط. الميزات الجديدة تنتظر على `develop` للإصدار التالي.
- **اعتماد Git Flow لموقع منشور باستمرار:** Branch `develop` الإضافي طويل العمر يبطئ التسليم. فضّل GitHub Flow أو Trunk-Based Development هناك.
- **عدم حذف Branches المنتهية أبدًا:** يجب حذف Branches `feature/*` و`release/*` و`hotfix/*` المدموجة؛ فـMerge Commit وTag يحفظان History.

## تمرين (Exercise)

1. في Repository تجريبي، أنشئ `develop`، ثم Branch `feature/profile` منه، واعمل Commit لتغيير صغير.
2. ادمجه Merge في `develop` بـ`--no-ff` واحذف Feature Branch.
3. أنشئ `release/1.0` من `develop`، وزد رقم إصدار في ملف، واعمل Commit.
4. ادمج الإصدار Merge في `main`، ووسمه `v1.0.0`، وادمجه عودةً إلى `develop`، واحذف Release Branch.
5. شغّل `git log --oneline --graph --decorate --all` وتتبّع من أي Branch جاء كل Commit.

## المصادر الرسمية (Official References)

يتبع هذا الدرس المصادر الرسمية التالية:

- [A successful Git branching model (nvie.com)](https://nvie.com/posts/a-successful-git-branching-model/)
- [Pro Git: Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)

---

[السابق: Repository Maintenance — `git gc` and `git prune`](80-repository-maintenance.md) · [فهرس مسار Git](README.md) · [التالي: GitHub Flow](82-github-flow.md)
