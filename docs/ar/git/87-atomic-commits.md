# الدرس 87: Atomic commits

[English version](../../en/git/87-atomic-commits.md)

## ما هو؟

**Atomic Commit** يحتوي بالضبط تغييرًا منطقيًا واحدًا، كاملًا بذاته: المشروع ما يزال يُبنى واختباراته ما تزال تنجح بعد ذلك الـCommit، ورسالة الـCommit تستطيع وصفه في جملة واضحة واحدة.

Atomic لا يعني ضئيلًا لذاته. يعني **غرضًا واحدًا لكل Commit**:

- Refactor يحضّر لميزة هو Commit واحد؛ والميزة نفسها آخر.
- إصلاح خطأ منفصل عن تنظيف التنسيق الذي لاحظته قريبًا.
- توثيق تغيير يستطيع السفر معه، أو الوقوف وحده — لكن لا الاختباء داخل تغيير غير مرتبط.

```mermaid
flowchart LR
    W[Working directory:<br/>refactor + feature + docs mixed] --> S1[Stage refactor only]
    S1 --> C1["commit: refactor"]
    C1 --> S2[Stage feature only]
    S2 --> C2["commit: feat"]
    C2 --> S3[Stage docs only]
    S3 --> C3["commit: docs"]
```

## لماذا تحتاجه؟

- **المراجعة:** يستطيع مراجع فهم فكرة واحدة واعتمادها في كل مرة.
- **العكس (Revert):** التراجع عن تغيير واحد بـ`git revert` لا يجرّ تغييرات غير مرتبطة معه.
- **Bisect:** يستطيع `git bisect` تحديد الـCommit بالضبط الذي أدخل خطأ فقط إن كان كل Commit تغييرًا واحدًا وترك المشروع يعمل.
- **History كتوثيق:** يقرأ `git log --oneline` كسجل تغييرات (Changelog) لقرارات، لا كومة «تحديثات».

## مثال عملي خطوة خطوة (Practical Example)

افترض أن Working Directory لديك يحتوي ثلاثة تغييرات غير مرتبطة. اعمل لها Commit منفصلة بعمل Stage انتقائيًا.

### الخطوة 1: عمل Commit لـRefactor وحده

```bash
printf 'rename helper\n' > helper.txt
git add helper.txt
git commit -m "refactor: extract greeting helper"
```

### الخطوة 2: عمل Commit للميزة وحدها

```bash
printf 'greeting feature\n' > greeting.txt
git add greeting.txt
git commit -m "feat: add greeting"
```

### الخطوة 3: عمل Commit للتوثيق وحده

```bash
printf 'docs line\n' >> README.md
git commit -am "docs: document greeting"
```

### الخطوة 4: التحقق أن كل Commit فكرة واحدة

```bash
git log --oneline -3
git show --stat --oneline HEAD
```

يُظهر السجل ثلاثة Commits بثلاثة أغراض، و`git show --stat` يؤكد أن الأخير لمس `README.md` فقط.

حين يحتوي ملف واحد تغييرين منطقيين، اعمل Stage لجزء منه فقط بـ`git add -p`، الذي يمشي بك عبر كل Hunk ويسأل إن كان يعمل له Stage. ثم اعمل Commit، وكرر للباقي.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git status` | رؤية كل ما تغيّر قبل تقرير كيفية تقسيمه |
| `git add path` | عمل Stage لتغيير منطقي واحد حسب الملف |
| `git add -p` | عمل Stage لـHunks مختارة داخل ملف، تفاعليًا |
| `git diff` | مراجعة ما ليس معمولًا له Stage بعد |
| `git diff --staged` | مراجعة بالضبط ما سيحتويه الـCommit التالي |
| `git commit -m "type: one clear purpose"` | عمل Commit لذلك التغيير الواحد |
| `git show --stat HEAD` | التحقق أن آخر Commit لمس فقط ما يجب |
| `git log --oneline -5` | قراءة History كقائمة تغييرات أحادية الغرض |

## أخطاء شائعة (Common Mistakes)

- **Commit «كل شيء»:** ميزة وإصلاح وتنسيق وملفات معاد تسميتها في Commit واحد. لا يمكن مراجعته أو عكسه أو عمل Bisect له بنظافة.
- **عمل Commit لحالات وسيطة مكسورة:** Commit لا يُبنى يسمّم `git bisect` ويعيق الزملاء. كل Commit يجب أن يترك المشروع يعمل.
- **تقسيم تغيير واحد عبر Commits لا تعمل وحدها:** الخطأ المعاكس — نصف ميزة في Commit والنصف الآخر في التالي، ولا واحد كامل.
- **خلط التنسيق بالمنطق:** إعادة تنسيق ملف كامل داخل Commit إصلاح خطأ تخفي التغيير الحقيقي. نسّق في Commit خاص به.
- **استخدام `git add .` بعمى:** يعمل Stage لكل شيء، بما فيه ملفات لم تقصد عمل Commit لها أبدًا. اعمل Stage بتعمد، ثم افحص `git diff --staged`.
- **الانتظار حتى نهاية اليوم:** كلما طال عملك بلا Commit، تراكمت أغراض أكثر. اعمل Commit لكل خطوة منطقية منتهية.

## تمرين (Exercise)

1. في Repository تجريبي، اعمل ثلاثة تغييرات غير مرتبطة: حرّر ملف كود، وأضف ملفًا جديدًا، وحدّث `README.md`.
2. اعمل Commit لكل واحد منفصلًا، بعمل Stage حسب المسار، برسالة تذكر غرضه الواحد.
3. حرّر ملفًا واحدًا في موضعين لسببين مختلفين، ثم استخدم `git add -p` لعمل Commit لهما كـCommitين.
4. شغّل `git log --oneline -5` وافحص أن كل سطر يصف بالضبط تغييرًا واحدًا.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Pro Git: Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)
- [Git documentation: git-add](https://git-scm.com/docs/git-add)
- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Git documentation: git-revert](https://git-scm.com/docs/git-revert)

---

[السابق: Hotfix branches](86-hotfix-branches.md) · [فهرس مسار Git](README.md) · [التالي: Conventional Commits](88-conventional-commits.md)
