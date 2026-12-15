# الدرس 89: Reviewing changes before committing

[English version](../../en/git/89-reviewing-changes-before-committing.md)

## ما هو؟

مراجعة التغييرات قبل عمل Commit تعني قراءة Diff الخاص بك — بالضبط ما على وشك دخول History — قبل تشغيل `git commit`. ثلاثة عروض تغطيها:

- `git status` يُظهر **أي** ملفات تغيّرت وإن كان كل تغيير معمولًا له Stage.
- `git diff` يُظهر التغييرات **غير المعمول لها Stage (Unstaged)**، سطرًا بسطر.
- `git diff --staged` يُظهر التغييرات **المعمول لها Stage (Staged)**: بدقة ما سيحتويه الـCommit التالي.

أضف `git diff --check` لاصطياد أخطاء Whitespace مثل مسافات أخيرة وعلامات تعارض متبقية. هذه المراجعة الذاتية آخر لحظة رخيصة لاصطياد كود تصحيح (Debug) وتحريرات عرضية وأسرار قبل أن تصبح History دائمًا.

```mermaid
flowchart LR
    W[Working directory] --> ST["git status: which files?"]
    ST --> D1["git diff: unstaged lines"]
    D1 --> ADD[Stage deliberately]
    ADD --> D2["git diff --staged: exact commit content"]
    D2 --> CHK["git diff --staged --check"]
    CHK -->|clean| C[git commit]
    CHK -->|problem found| FIX[Fix, re-stage, review again]
    FIX --> D2
```

## لماذا تحتاجه؟

- يصطاد **الحوادث**: طبعات Debug، وكود معلّق، وإعادة تنسيق محرر، وملفات لم تقصد لمسها أبدًا.
- يفرض **Atomic Commits** (الدرس 87): إن أظهر Diff المعمول له Stage غرضين، قسّمه قبل عمل Commit.
- هو **مرشح أسرار**: مفتاح ملصق في ملف إعداد مرئي في Diff الآن، ومؤلم إزالته من History لاحقًا (الدرس التالي).
- يحصل المراجعون على Pull Request أنظف، وتجيب تعليقات «ما هذا التغيير؟» أقل.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: إنشاء تغيير معمول له Stage وآخر لا

```bash
printf 'staged change\n' > review.txt
git add review.txt
printf 'unstaged change\n' >> README.md
git status --short
```

الناتج:

```text
 M README.md
A  review.txt
```

العمود الأول حالة Stage، والثاني حالة Working Directory: `review.txt` مضاف ومعمول له Stage، و`README.md` معدّل لكن غير معمول له Stage.

### الخطوة 2: قراءة كلا Diffين

```bash
git diff
git diff --staged
```

يُظهر `git diff` سطر `unstaged change` الجديد في `README.md`؛ ويُظهر `git diff --staged` ملف `review.txt` الجديد. الجزء المعمول له Stage فقط سيُعمل له Commit — أكّد أن هذا ما تقصده.

### الخطوة 3: فحص أخطاء Whitespace

```bash
git diff --check
git diff --staged --check
```

لا ناتج يعني نظيف. إن انتهى سطر معمول له Stage بمسافات أخيرة، يبلّغ الفحص عنه ويفشل:

```text
review.txt:2: trailing whitespace.
```

أصلح السطر، وأعد عمل Stage بـ`git add review.txt`، وشغّل الفحص مجددًا.

### الخطوة 4: عمل Commit فقط بعد نجاح المراجعة

```bash
git commit -m "feat: add review notes"
git status
```

إن أظهرت المراجعة شيئًا لا ينتمي، ألغِ عمل Stage له بـ`git restore --staged <file>` أو اعمل Stage لجزء ملف فقط بـ`git add -p`، ثم راجع Diff المعمول له Stage مرة أخرى.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git status` / `git status --short` | أي ملفات تغيّرت، معمول لها Stage أم لا |
| `git diff` | تغييرات غير معمول لها Stage، سطرًا بسطر |
| `git diff --staged` | بالضبط ما سيحتويه الـCommit التالي |
| `git diff --stat` / `git diff --staged --stat` | ملخص ملفات متغيرة وأعداد أسطر |
| `git diff --check` | الإشارة إلى أخطاء Whitespace وعلامات تعارض |
| `git add -p` | عمل Stage لـHunks مختارة بعد مراجعتها |
| `git restore --staged <file>` | إلغاء عمل Stage لملف لا ينتمي إلى هذا الـCommit |
| `git show HEAD` | إعادة قراءة الـCommit الذي عملته للتو، كفحص أخير |

## أخطاء شائعة (Common Mistakes)

- **عمل Commit بـ`git add .` وبلا مراجعة:** كل شيء في المجلد يدخل، بما فيه ملفات مؤقتة وإعداد محلي وأسرار.
- **قراءة `git diff` لا `git diff --staged`:** يحتوي الـCommit النسخة المعمول لها Stage، التي قد تختلف عما قرأته للتو إن حرّرت بعد عمل Stage.
- **التحرير بعد عمل Stage ونسيان إعادة عمل Stage:** عندها يحتوي الـCommit النسخة الأقدم، ويبقى إصلاحك غير معمول له Commit.
- **تجاهل فشل `git diff --check`:** Whitespace أخير وعلامات تعارض تخلق Diffs صاخبة وملفات مكسورة للشخص التالي.
- **مراجعة أسماء ملفات فقط:** `git status` لا يستطيع إظهار API Key ملصق أو سطر Debug؛ Diff وحده يستطيع.
- **تخطي المراجعة لأنه «تغيير صغير»:** Commits صغيرة بالضبط حيث يختبئ ملف إضافي عرضي دون ملاحظة.

## تمرين (Exercise)

1. في Repository تجريبي، عدّل ملفًا متعقَّبًا واحدًا وأنشئ ملفًا جديدًا واحدًا؛ اعمل Stage للملف الجديد فقط.
2. شغّل `git status --short` واشرح كلا العمودين لكل سطر.
3. اقرأ `git diff` و`git diff --staged`، واذكر أي تغيير سيحتويه Commit الآن.
4. أضف مسافات أخيرة إلى سطر معمول له Stage، وشغّل `git diff --staged --check`، وأصلح المشكلة، وأعد عمل Stage.
5. اعمل Commit، ثم تحقق من عملك بـ`git show HEAD`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git وGitHub الرسمي:

- [Git documentation: git-diff](https://git-scm.com/docs/git-diff)
- [Git documentation: git-status](https://git-scm.com/docs/git-status)
- [Pro Git: Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)
- [GitHub Docs: Reviewing proposed changes in a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request)

---

[السابق: Conventional Commits](88-conventional-commits.md) · [فهرس مسار Git](README.md) · [التالي: Never committing secrets](90-never-committing-secrets.md)
