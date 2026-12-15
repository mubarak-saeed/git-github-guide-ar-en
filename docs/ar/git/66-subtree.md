# الدرس 66: Subtree

[English version](../../en/git/66-subtree.md)

## ما هو؟

`git subtree` ينسخ محتويات Repository آخر إلى مجلد فرعي في Repository الخاص بك، كملفات عادية في History الخاص بك. وعلى عكس Submodule (الدرس السابق)، لا `.gitmodules` ولا Commit مثبّت ولا Clone منفصل: أي شخص يعمل Clone لRepository الخاص بك يحصل على كل شيء.

المقايضة: الكود المنسوخ يصبح جزءًا من History الخاص بك، فيكبر Repository، ومزامنة التحديثات عملية Merge مقصودة.

```mermaid
flowchart LR
    A["Library Repository"] -->|"git subtree add --prefix=vendor/lib"| B["Repository الخاص بك<br/>vendor/lib/ كملفات عادية"]
    B -->|"git subtree pull"| B
    B -->|"git subtree push"| A
```

## لماذا تحتاجه؟

- لتضمين اعتماد (Vendor a Dependency) بحيث لا يحتاج المساهمون أوامر إضافية — Clone عادي يعمل ببساطة.
- لتضمين كود من Repository قد لا يملك مستخدموك وصولًا إليه.
- لفصل مجلد فرعي إلى Repository خاص به لاحقًا بـ`git subtree split`.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: إضافة Subtree

Working Tree يجب أن يكون نظيفًا، ومجلد البادئة (Prefix) يجب ألا يوجد بعد:

```bash
git subtree add --prefix=vendor/lib https://github.com/example/lib.git main --squash
```

- `--prefix=vendor/lib` — أين يهبط الكود في Repository الخاص بك.
- `main` — Branch المكتبة المراد استيراده.
- `--squash` — استيراد History المكتبة كـCommit مضغوط (Squashed Commit) واحد بدل دمج History الكامل. هذا يبقي Log مقروءًا وهو الخيار الشائع.

ينشئ Git Commitين: الاستيراد المضغوط وMerge Commit يصله بـBranch الخاص بك. بعدها يحتوي `vendor/lib` ملفات المكتبة، متتبَّعة كأي ملفات أخرى.

> ملاحظة: مع مسار محلي مصدرًا، اسمح ببروتوكول `file` لذلك الأمر، كما مع Submodules: `git -c protocol.file.allow=always subtree add --prefix=vendor/lib ../lib main --squash`.

### الخطوة 2: سحب تحديثات من المكتبة

عندما تنشر المكتبة Commits جديدة:

```bash
git subtree pull --prefix=vendor/lib https://github.com/example/lib.git main --squash
```

استخدم خيار `--squash` نفسه كما عند الإضافة، فيصل كل تحديث كـCommit مضغوط واحد زائد Merge.

### الخطوة 3: دفع تغييراتك المحلية عودة (اختياري)

إذا أصلحت خللًا (Bug) داخل `vendor/lib` وتريد إرساله إلى المنبع (Upstream):

```bash
git subtree push --prefix=vendor/lib https://github.com/example/lib.git fix-branch
```

يستخرج Git الـCommits التي لمست `vendor/lib` (عبر `git subtree split`) ويدفعها كـBranch في Library Repository.

### الخطوة 4: فصل مجلد إلى Repository خاص به

لتحويل مجلد فرعي موجود إلى History مستقل:

```bash
git subtree split --prefix=vendor/lib -b lib-history
```

هذا ينشئ Branch باسم `lib-history` يحتوي فقط الـCommits التي لمست `vendor/lib`، معاد كتابتها كما لو كان ذلك المجلد الجذر دائمًا.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git subtree add --prefix=<dir> <repo> <branch> --squash` | استيراد Repository آخر إلى مجلد فرعي |
| `git subtree pull --prefix=<dir> <repo> <branch> --squash` | دمج تحديثات المنبع في المجلد الفرعي |
| `git subtree push --prefix=<dir> <repo> <branch>` | دفع تغييرات المجلد الفرعي المحلية إلى المنبع |
| `git subtree split --prefix=<dir> -b <branch>` | استخراج History مجلد فرعي إلى Branch |

> نصيحة: أضف المكتبة كـRemote مسمّى (`git remote add lib https://github.com/example/lib.git`) ثم استخدم `lib` بدل الرابط الكامل في كل أمر Subtree.

## أخطاء شائعة (Common Mistakes)

- **الإضافة إلى مجلد موجود:** `git subtree add` يشترط ألا توجد البادئة. أزل المجلد أو أعد تسميته أولًا، أو استخدم `pull` إذا كان الـSubtree موجودًا أصلًا.
- **Working Tree متّسخ:** يرفض Subtree العمل بتغييرات غير مُسلَّمة. اعمل Commit أو Stash أولًا.
- **خلط تحديثات `--squash` وغير المضغوطة:** اختر أسلوبًا واحدًا عند `add` واستمر عليه في كل `pull`، وإلا أصبح History مربكًا.
- **توقّع تحديثات تلقائية:** لا شيء يتزامن وحده. تغييرات المنبع تصل فقط عندما تشغّل `git subtree pull`.
- **اختيار Subtree عندما تحتاج إصدارًا مثبّتًا دقيقًا:** هذا ما تفعله Submodules. Subtree لـ«انسخ الكود واملكه»؛ وSubmodule لـ«أشِر إلى ذلك الـRepository عند هذا الـCommit».

## تمرين (Exercise)

1. أنشئ Library Repository تجريبيًا `lib` فيه ملف معمول له Commit، وRepository `main`.
2. في `main`، شغّل `git subtree add --prefix=vendor/lib ../lib main --squash` (بصيغة `protocol.file.allow=always`) وافحص `git log --oneline` لترى Commitي الضغط والدمج.
3. اعمل Clone ل`main` عاديًا وتأكد أن `vendor/lib` حاضر دون أوامر إضافية.
4. أضف Commit في `lib`، ثم اسحبه إلى `main` بـ`git subtree pull` وتحقق من المحتوى الجديد.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-subtree](https://git-scm.com/docs/git-subtree)

---

[السابق: Submodules](65-submodules.md) · [فهرس مسار Git](README.md) · [التالي: Sparse Checkout](67-sparse-checkout.md)
