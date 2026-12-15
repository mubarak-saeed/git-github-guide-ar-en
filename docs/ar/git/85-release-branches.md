# الدرس 85: Release branches

[English version](../../en/git/85-release-branches.md)

## ما هو؟

**Release Branch** هو Branch قصير العمر يُستخدم لتثبيت إصدار واحد قبل إطلاقه. يُنشأ حين تكتمل مجموعة ميزات الإصدار، ومن تلك اللحظة عمل الإصدار فقط يذهب عليه:

- إصلاحات أخطاء وُجدت أثناء الاختبار.
- زيادات رقم الإصدار وChangelog وملاحظات الإصدار.
- تحديثات التوثيق والبيانات الوصفية (Metadata).

الميزات الجديدة **لا** تذهب على Release Branch؛ تواصل على `develop` (Git Flow) أو `main` للإصدار التالي. حين يجهز الإصدار، يندمج Release Branch في `main`، ويُوسم بالإصدار، ويندمج عودةً إلى Branch التطوير، ويُحذف.

```mermaid
flowchart LR
    D[develop / main] --> R["release/1.1"]
    R --> F1[Bug fix only]
    F1 --> F2[Version bump + changelog]
    F2 -->|merge + tag v1.1.0| M[main]
    F2 -->|merge back| D
    D --> N[Next features continue]
```

## لماذا تحتاجه؟

- **يجمّد مجموعة الميزات:** يتحقق المختبرون بالضبط مما سيُطلق، بينما يواصل تطوير الإصدار التالي بالتوازي.
- يعطي مكانًا آمنًا لإصلاحات اللحظة الأخيرة دون سحب ميزات غير منتهية إلى الإصدار.
- الـTag على `main` يوسم بدقة الـCommit الذي أُطلق، فيستطيع أي إصدار مُطلق أن يُعمل له Checkout مجددًا لاحقًا.

## مثال عملي خطوة خطوة (Practical Example)

يتبع هذا المثال شكل Git Flow؛ في سير عمل `main` فقط، تفرّع من `main` وادمج عودةً إلى `main`.

### الخطوة 1: قطع Release Branch

```bash
git switch -c release/1.1 main
```

(في Git Flow، ستتفرع من `develop` بدلًا من ذلك: `git switch -c release/1.1 develop`.)

### الخطوة 2: زيادة الإصدار وإصلاح أخطاء الإصدار فقط

```bash
printf 'version = "1.1.0"\n' > app.txt
git commit -am "chore(release): bump version to 1.1.0"

printf 'release fix\n' >> login.txt
git commit -am "fix: polish login error message"
```

### الخطوة 3: Merge في `main` ووسم الإصدار

```bash
git switch main
git merge --no-ff release/1.1
git tag -a v1.1.0 -m "Release 1.1.0"
```

### الخطوة 4: Merge عودةً إلى Branch التطوير والحذف

```bash
git switch develop
git merge --no-ff release/1.1
git branch -d release/1.1
git tag -l
```

يعرض `git tag -l` الآن `v1.1.0` بجانب إصدارات سابقة، و`develop` يحتوي زيادة الإصدار وإصلاح الإصدار، فيبدأ الإصدار التالي من الحالة الصحيحة.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git switch -c release/1.1 develop` | قطع Release Branch (Git Flow) |
| `git switch -c release/1.1 main` | قطعه في سير عمل `main` فقط |
| `git commit -am "chore(release): bump version to 1.1.0"` | تسجيل زيادة الإصدار |
| `git switch main && git merge --no-ff release/1.1` | إيصال الإصدار إلى `main` |
| `git tag -a v1.1.0 -m "Release 1.1.0"` | وسم Commit المُطلق |
| `git switch develop && git merge --no-ff release/1.1` | إعادة إصلاحات الإصدار إلى التطوير |
| `git branch -d release/1.1` | حذف Release Branch المنتهي |
| `git push origin main develop v1.1.0` | نشر الـMerges وTag |

## أخطاء شائعة (Common Mistakes)

- **إضافة ميزات إلى Release Branch:** كل ميزة جديدة تعيد بدء التثبيت والاختبار. الميزات تنتظر الإصدار التالي.
- **نسيان الـMerge عودةً:** إصلاحات إصدار لا تعود أبدًا إلى `develop` تعود للظهور أخطاءً في الإصدار التالي.
- **نسيان Tag، أو وسم الـCommit الخاطئ:** اوسم Merge Commit على `main`، ليشير Tag بالضبط إلى ما أُطلق.
- **إبقاء Release Branch حيًا بعد الإطلاق:** متى دُمج ووُسم، احذفه. الدعم طويل الأمد لإصدار قديم قرار منفصل متعمد.
- **زيادة الإصدار على `develop` بدلًا من ذلك:** الإصدار ينتمي إلى الإطلاق؛ اضبطه على Release Branch ليحمله الـMerge إلى كل مكان.
- **قطع Release Branch مبكرًا جدًا:** إن كانت الميزات ما تزال تصل يوميًا، لا يتقارب التثبيت أبدًا. اقطعه حين تكتمل مجموعة الميزات حقًا.

## تمرين (Exercise)

1. في Repository تجريبي فيه `main` و`develop`، أنشئ `release/2.0` من `develop`.
2. زد رقم إصدار في ملف واعمل له Commit؛ ثم اعمل Commit «إصلاح خطأ» صغيرًا واحدًا.
3. ادمج الإصدار Merge في `main`، ووسمه `v2.0.0`، وادمجه عودةً إلى `develop`، واحذف الـBranch.
4. تحقق بـ`git tag -l` و`git log --oneline --graph --decorate --all` أن كلا الـBranchين يحتويان Commits الإصدار.

## المصادر الرسمية (Official References)

يتبع هذا الدرس المصادر الرسمية التالية:

- [A successful Git branching model: Release branches (nvie.com)](https://nvie.com/posts/a-successful-git-branching-model/)
- [Pro Git: Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)
- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)

---

[السابق: Feature branches](84-feature-branches.md) · [فهرس مسار Git](README.md) · [التالي: Hotfix branches](86-hotfix-branches.md)
