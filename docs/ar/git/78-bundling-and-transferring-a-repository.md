# الدرس 78: Bundling and Transferring a Repository — `git bundle`

[English version](../../en/git/78-bundling-and-transferring-a-repository.md)

## ما هو؟

يحزم `git bundle` ‏Repository — أو جزءًا من تاريخه — في **ملف واحد**. يعمل ذلك الملف كـRemote: تستطيع عمل Clone منه، والجلب Fetch منه، وفحصه، دون خادم ودون شبكة. أرسله بالبريد الإلكتروني أو ذاكرة USB أو أي نقل ملفات، وسيحصل المستقبِل على تاريخ Git حقيقي، لا مجرد لقطة ملفات.

```mermaid
flowchart LR
    A["Repository"] -->|"git bundle create<br/>repo.bundle --all"| B["repo.bundle<br/>(ملف واحد)"]
    B -->|"git clone repo.bundle"| C["Repository جديد<br/>بتاريخ كامل"]
```

## لماذا تحتاجه؟

- نقل Repository حيث لا وصول شبكيًا إلى خادم Git (أجهزة غير متصلة، بيئات مقيدة).
- إرسال تاريخ إلى شخص كمرفق واحد.
- أرشفة Repository أو نسخه احتياطيًا، شاملًا كل الـBranches والـTags، كملف واحد.
- تحديثات تزايدية (Incremental): حزم الـCommits الجديدة فقط منذ نقطة معروفة وتطبيقها في مكان آخر.

## مثال عملي خطوة خطوة (Practical Example)

### إنشاء Bundle كامل وعمل Clone منه

#### الخطوة 1: حزم كل الـBranches والـTags

```bash
git bundle create repo.bundle --all
```

#### الخطوة 2: فحص الـBundle والتحقق منه

```bash
git bundle list-heads repo.bundle
git bundle verify repo.bundle
```

يتحقق `verify` أن الـBundle صالح وأنك تملك أي Commits متطلبة سابقة (Prerequisites) يعتمد عليها. Bundle كامل يسجّل تاريخًا كاملًا ولا يحتاج شيئًا آخر.

#### الخطوة 3: عمل Clone منه تمامًا كرابط URL

```bash
git clone repo.bundle my-project
cd my-project
git log --oneline
```

يشير `origin` الخاص بالـClone إلى ملف الـBundle. إذا كان الـRemote الحقيقي في مكان آخر، حدّثه بـ`git remote set-url origin <url>`.

### Bundles تزايدية (Incremental)

لإرسال العمل الجديد فقط إلى شخص يملك الـRepository أصلًا حتى Commit معروف:

```bash
git bundle create update.bundle <base-commit>..main
```

يجلب المستقبِل Fetch من الـBundle كما من Remote:

```bash
git fetch update.bundle main:refs/remotes/bundle/main
git log --oneline bundle/main
```

ثم يدمج Merge أو يتقدم Fast-forward كالمعتاد. إذا لم يملك المستقبِل `<base-commit>`، يفشل `git bundle verify` ويخبره أي متطلب سابق مفقود — لا يمكن تطبيق الـBundle دونه.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git bundle create repo.bundle --all` | حزم كل الـBranches والـTags |
| `git bundle create update.bundle base..main` | حزم الـCommits الجديدة فقط منذ `base` |
| `git bundle list-heads repo.bundle` | سرد الـRefs داخل Bundle |
| `git bundle verify repo.bundle` | التحقق من الصلاحية والمتطلبات السابقة |
| `git clone repo.bundle folder` | عمل Clone من ملف Bundle |
| `git fetch repo.bundle main:refs/remotes/bundle/main` | الجلب Fetch من Bundle إلى Repository موجود |

## أخطاء شائعة (Common Mistakes)

- **حزم `HEAD` فقط بالخطأ:** `git bundle create repo.bundle HEAD` يشمل تاريخ الـCommit الحالي فقط، لا Branches أو Tags أخرى. استخدم `--all` لنقل كامل.
- **نسيان المتطلبات السابقة في Bundles تزايدية:** يجب أن يملك المستقبِل Base Commit أصلًا. اتفق على الـBase، أو أرسل Bundle كاملًا.
- **معاملة Bundle كلقطة ملفات:** بخلاف `git archive` (الدرس التالي)، يحتوي Bundle تاريخًا — شاملًا أي شيء حساس عمل Commit له يومًا. احمِ ملفات Bundle لـRepositories خاصة وفقًا لذلك؛ لا ترسل واحدًا يحتوي أسرارًا بالبريد أبدًا.
- **توقّع أن يكون Remote الـClone هو الخادم الحقيقي:** يشير `origin` إلى مسار ملف الـBundle، الذي لن يوجد لاحقًا. أعد ضبطه بـ`git remote set-url`.
- **حزم عمل غير معمول له Commit:** تحتوي Bundles Commits فقط. اعمل Commit (أو Stash وCommit على Branch) لأي شيء تريد نقله.

## تمرين (Exercise)

1. في Repository تجريبي بـBranchين وTag، أنشئ Bundle كاملًا بـ`--all`.
2. شغّل `git bundle list-heads` و`git bundle verify` عليه.
3. اعمل Clone من الـBundle إلى مجلد جديد وتأكد أن الـBranches والـTag والتاريخ وصلت.
4. عودة في الأصلي، أضف Commit وأنشئ Bundle تزايديًا من الطرف السابق. اجلبه Fetch إلى الـClone وحدّث Branch الخاص به.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-bundle](https://git-scm.com/docs/git-bundle)
- [Pro Git: Bundling](https://git-scm.com/book/en/v2/Git-Tools-Bundling)

---

[السابق: Commit Notes — `git notes`](77-commit-notes.md) · [فهرس مسار Git](README.md) · [التالي: Archiving a Project Snapshot — `git archive`](79-archiving-a-project-snapshot.md)
