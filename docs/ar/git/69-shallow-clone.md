# الدرس 69: Shallow Clone

[English version](../../en/git/69-shallow-clone.md)

## ما هو؟

Shallow Clone ينزّل فقط أحدث Commits في Branch بدل History الكامل. `git clone --depth 1` يجلب Commit واحدًا بالضبط: الطرف الحالي، بمحتويات ملفاته الكاملة، لكن لا شيء من أسلافه (Ancestors).

يسجل Git الحد (Boundary) في `.git/shallow`: تلك الـCommits موجودة محليًا، لكن آباءها لم يُنزَّلوا أبدًا.

```mermaid
flowchart LR
    A["History كامل<br/>C1 → C2 → C3 → C4 → C5"] --> B["--depth 1"]
    B --> C["نسخة محلية<br/>C5 فقط (حد Shallow)"]
```

## لماذا تحتاجه؟

- خطوط CI (CI Pipelines): البناء يحتاج عادة أحدث كود فقط، فـ`--depth 1` يجعل Checkouts سريعة وصغيرة.
- تجربة مشروع: تنزيل الحالة الحالية دون سنوات من History.
- أي مكان النطاق الترددي (Bandwidth) أو القرص محدود وHistory غير ذي صلة.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: Clone بعمق محدود

```bash
git clone --depth 1 https://github.com/example/project.git
cd project
git log --oneline
```

`git log` يعرض Commit واحدًا — الطرف. الملفات كاملة؛ History فقط مفقود.

لبضعة Commits أكثر، وBranch واحد فقط:

```bash
git clone --depth 10 --single-branch --branch main https://github.com/example/project.git
```

تستطيع أيضًا الحد بالتاريخ بدل العدد: `--shallow-since=2026-01-01`.

> ملاحظة: عند Clone من مسار محلي، قد يتجاهل Git `--depth` لأنه ينسخ الكائنات أو يربطها صلبًا (Hardlinks) مباشرة. استخدم رابط `file://` لفرض النقل الحقيقي: `git clone --depth 1 file:///path/to/project`.

### الخطوة 2: فحص هل Repository ضحل (Shallow)

```bash
git rev-parse --is-shallow-repository
```

```text
true
```

### الخطوة 3: تعميق History لاحقًا

اجلب Commits أكثر دون بدء من جديد:

```bash
git fetch --deepen=50
```

أو اجلب History الكامل وتوقف عن كونك Shallow:

```bash
git fetch --unshallow
git rev-parse --is-shallow-repository
```

```text
false
```

بعد `--unshallow`، يعرض `git log` History الكامل.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git clone --depth 1 <url>` | Clone لأحدث Commit فقط |
| `git clone --depth 10 --single-branch --branch main <url>` | آخر 10 Commits من Branch واحد |
| `git clone --shallow-since=<date> <url>` | History منذ تاريخ |
| `git rev-parse --is-shallow-repository` | طباعة `true` إذا كان الـClone ضحلًا |
| `git fetch --deepen=<n>` | جلب `n` Commit إضافي من History |
| `git fetch --unshallow` | جلب History الكامل |

## أخطاء شائعة (Common Mistakes)

- **توقّع `git log` / `git blame` كاملين:** History قبل حد Shallow ببساطة غير موجود. عمّق أو ألغِ الضحالة أولًا.
- **عمل Merge أو Rebase ضد History قديم:** عمليات تحتاج سلفًا مشتركًا (Common Ancestor) أقدم من الحد تفشل أو تتصرف بلا توقع حتى تجلب History أكثر.
- **Push من Shallow Clone:** يقيّد Git Pushes من Repositories ضحلة في بعض الحالات؛ ألغِ الضحالة قبل عمل جدي.
- **استخدام `--depth` بمسار محلي ورؤية History كامل:** استخدم رابط `file://` ليستخدم Git النقل بدل نسخ الكائنات.
- **اختيار Shallow عندما تحتاج History لا كل الملفات:** ذلك Partial Clone (`--filter=blob:none`، الدرس السابق)، الذي يبقي كل Commit.

## تمرين (Exercise)

1. اعمل Clone لRepository تجريبي فيه عدة Commits باستخدام `--depth 1` (عبر رابط `file://` إذا كان محليًا).
2. شغّل `git log --oneline` و`git rev-parse --is-shallow-repository` ولاحظ النتائج.
3. شغّل `git fetch --deepen=2` وتفقد `git log --oneline` مجددًا.
4. شغّل `git fetch --unshallow`، وتأكد أن History الكامل حاضر و`--is-shallow-repository` يطبع الآن `false`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-clone](https://git-scm.com/docs/git-clone)
- [Git documentation: git-fetch](https://git-scm.com/docs/git-fetch)

---

[السابق: Partial Clone](68-partial-clone.md) · [فهرس مسار Git](README.md) · [التالي: Bare Repositories](70-bare-repositories.md)
