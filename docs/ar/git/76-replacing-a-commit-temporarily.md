# الدرس 76: Replacing a Commit Temporarily — `git replace`

[English version](../../en/git/76-replacing-a-commit-temporarily.md)

## ما هو؟

يقول `git replace` لـGit: «كلما نظرت إلى Commit X، تظاهر أنه Commit Y بدلًا منه». هو **لا** يُعيد كتابة التاريخ — يبقى الـCommitان كما هما تمامًا. يخزّن Git ببساطة *Replace Ref* (`refs/replace/<hash-of-X>`) ويستبدل Y بـX في أوامر مثل `git log` و`git show` و`git bisect`.

```mermaid
flowchart LR
    A["التاريخ الحقيقي:<br/>A --> B --> C"] -->|"git replace A A2"| B["ما يعرضه Git:<br/>A2 --> B --> C"]
    B -.->|"git replace -d A"| A
```

ولأن شيئًا لا يُعاد كتابته، فالاستبدال فوري وقابل للعكس ومحلي في الـClone الخاص بك ما لم تشارك Replace Refs صراحة.

## لماذا تحتاجه؟

- **تطعيم Shallow Clone على تاريخ كامل (Grafting):** ربط تاريخ مبتور بـCommits أقدم دون إعادة كتابة أي شيء.
- **إصلاح Commit قديم للأدوات المحلية:** مثلًا، ملف ثنائي (Binary) ضخم عمل Commit له قبل سنوات يجعل `git log` أو `git bisect` مؤلمًا؛ استبدل ذلك الـCommit بنسخة منظّفة محليًا بينما يبقى التاريخ الحقيقي دون مساس.
- **التجريب:** اختبار كيف سيبدو التاريخ بسلف (Ancestor) مختلف قبل الالتزام بإعادة كتابة حقيقية.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: إنشاء Commit الاستبدال

مثلًا، اعمل Branch من الـCommit الذي تريد استبداله، وأصلحه، واعمل Commit:

```bash
git switch -c replacement <old-commit>
# edit files to the corrected state
git commit -a -m "corrected version of old commit"
git switch main
```

### الخطوة 2: تسجيل الاستبدال

```bash
git replace <old-commit> <replacement-commit>
```

### الخطوة 3: ملاحظة الأثر

```bash
git log --oneline
```

يظهر الـCommit القديم الآن برسالة الاستبدال ومحتواه. يحتفظ الأحفاد (Descendants) بـHashes الأصلية — لم يُعاد كتابة شيء.

### الخطوة 4: المقارنة مع الحقيقة بـ`--no-replace-objects`

```bash
git --no-replace-objects log --oneline
```

يعرض هذا التاريخ الحقيقي، متجاهلًا كل Replace Refs. متغير البيئة `GIT_NO_REPLACE_OBJECTS=1` يفعل الشيء نفسه لجلسة كاملة.

### الخطوة 5: سرد الاستبدالات وإزالتها

```bash
git replace -l
git replace -d <old-commit>
```

بعد الحذف، يعرض Git التاريخ الأصلي مجددًا، كما كان تمامًا.

### مشاركة استبدال

لا تُدفع Replace Refs Push ولا تُجلب Fetch افتراضيًا. لمشاركة واحد عمدًا:

```bash
git push origin 'refs/replace/*'
git fetch origin 'refs/replace/*:refs/replace/*'
```

لا تفعل هذا إلا إذا فهم فريقك Replace Refs — وإلا اختلف `git log` الخاص بهم عن التاريخ الحقيقي بشكل غامض.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git replace <old> <new>` | عرض `<new>` أينما أُشير إلى `<old>` |
| `git replace -l` | سرد Replace Refs الموجودة |
| `git replace -d <old>` | حذف استبدال |
| `git --no-replace-objects log` | تجاهل الاستبدالات لأمر واحد |
| `git replace --graft <commit> <parent>...` | استبدال Commit بنسخة ذات Parents مختلفين |
| `git push origin 'refs/replace/*'` | مشاركة Replace Refs صراحة |

## أخطاء شائعة (Common Mistakes)

- **الظن أن `git replace` ينظّف التاريخ:** لا يزيل شيئًا. الـCommit الأصلي، بما فيه أي سرّ، ما زال موجودًا بالكامل وقابلًا للوصول بـ`--no-replace-objects`. للأسرار، استخدم الدرس 75 وبدّل بيانات الاعتماد Rotate.
- **توقّع أن يرى الزملاء الاستبدال:** تبقى Replace Refs في الـClone الخاص بك حتى تُدفع Push وتُجلب Fetch صراحة.
- **نسيان وجود استبدال:** بعد أشهر، يعرض `git log` Commit لا يملكه أحد غيرك. تحقق بـ`git replace -l` عندما يبدو التاريخ غريبًا.
- **الاستبدال بـCommit من نوع مختلف:** افتراضيًا يجب أن يكون الكائنان من النوع نفسه (Commit بـCommit)؛ `-f` يُجبره، وقد يُربك الأدوات.
- **الخلط بين Replace وRebase:** ينشئ Rebase Commits أحفادًا جددًا؛ يترك Replace الأحفاد دون مساس ويغيّر *عرضك* فقط.

## تمرين (Exercise)

1. في Repository تجريبي بثلاثة Commits على الأقل، لاحظ Hash أول Commit.
2. أنشئ استبدالًا له على Branch جانبي برسالة مصحّحة، ثم شغّل `git replace`.
3. قارن `git log --oneline` مع `git --no-replace-objects log --oneline`.
4. احذف الاستبدال بـ`git replace -d` وتأكد أن التاريخ الأصلي عاد.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-replace](https://git-scm.com/docs/git-replace)
- [Pro Git: Replace](https://git-scm.com/book/en/v2/Git-Tools-Replace)

---

[السابق: Removing a Sensitive File from All History — `git filter-repo`](75-removing-a-sensitive-file-from-all-history.md) · [فهرس مسار Git](README.md) · [التالي: Commit Notes — `git notes`](77-commit-notes.md)
