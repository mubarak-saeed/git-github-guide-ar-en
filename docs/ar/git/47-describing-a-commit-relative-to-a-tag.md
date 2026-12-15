# الدرس 47: Describing a Commit Relative to a Tag — `git describe`

[English version](../../en/git/47-describing-a-commit-relative-to-a-tag.md)

## ما هو؟

أمر `git describe` يجيب عن سؤال: "كم يبعد هذا Commit عن أقرب Tag خلفه؟" وينتج اسمًا مقروءًا مبنيًّا من ذلك Tag:

```bash
git describe
```

```text
v1.0.0-2-g567ae36
```

اقرأه ثلاثة أجزاء:

- `v1.0.0` — أقرب Tag يمكن الوصول إليه،
- `2` — عدد Commits منذ ذلك Tag،
- `g567ae36` — Hash المختصر لCommit الحالي (حرف `g` يعني Git).

إذا كان Commit الحالي هو المعلّم بـTag بالضبط، فالمخرجات اسم Tag فقط: `v1.0.0`.

```mermaid
flowchart LR
    A["v1.0.0<br/>(Commit معلّم بـTag)"] --> B["commit"] --> C["HEAD<br/>v1.0.0-2-g567ae36"]
```

## لماذا تحتاجه؟

- لتسمية Build بدقة: "هذا بعد v1.0.0 بـCommitين" أفيد بكثير من Hash وحده عند الإبلاغ عن خطأ.
- Build Scripts وCI Pipelines تختم عادة نسخة Build بمخرجات `git describe`.
- لمعرفة سريعًا أي Release ينتمي إليه Commit، أو أحدث Release قبله.

## مثال عملي خطوة خطوة (Practical Example)

### وصف Commit الحالي

مع Annotated Tag باسم `v1.0.0` خلف `HEAD` بـCommitين:

```bash
git describe
# v1.0.0-2-g567ae36
```

### Annotated Tags فقط، افتراضيًا

افتراضيًا، `git describe` ينظر في **Annotated** Tags فقط. فإذا كان أقرب Tag عندك Lightweight، يُتجاهل. ولشمل Lightweight Tags أيضًا:

```bash
git describe --tags
```

### أخذ اسم أقرب Tag فقط

```bash
git describe --abbrev=0 --tags
# v1.0.0
```

هذه طريقة شائعة لسؤال "ماذا كان آخر Release؟" في Scripts.

### إظهار الصيغة الكاملة دائمًا

```bash
git describe --long
# v2.0.0-0-g567ae36
```

مع `--long`، حتى Commit المعلّم بـTag بالضبط يعرض لاحقة `-0-g...`، ما يعطي Scripts صيغة متسقة.

### تعليم التغييرات غير الملتزمة

```bash
git describe --dirty
# v2.0.0-dirty
```

إذا كان عند Working Tree عندك تغييرات غير ملتزمة (Uncommitted)، يضيف `--dirty` ‏`-dirty`، محذرًا أن Build لا يطابق أي Commit بالضبط.

### وصف Commit محدد

```bash
git describe HEAD~1
git describe --tags v1.0.0^{commit}
```

تستطيع وصف أي Commit، لا `HEAD` فقط.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git describe` | وصف `HEAD` نسبة إلى أقرب Annotated Tag |
| `git describe --tags` | النظر في Lightweight Tags أيضًا |
| `git describe --abbrev=0 --tags` | طباعة اسم أقرب Tag فقط |
| `git describe --long` | استخدام صيغة `tag-N-gHASH` الكاملة دائمًا |
| `git describe --dirty` | إضافة `-dirty` إذا وجدت تغييرات غير ملتزمة |
| `git describe HEAD~1` | وصف Commit محدد |

## أخطاء شائعة (Common Mistakes)

- **"fatal: No names found, cannot describe anything":** لا يوجد Annotated Tag يمكن الوصول إليه من هذا Commit. إما أنشئ Annotated Tag، أو أضف `--tags` إذا كانت Tags عندك Lightweight.
- **توقّع أحدث Tag في Repository:** ‏`git describe` يجد أقرب Tag **في History الخاص بـCommit**، لا أحدث Tag عمومًا. Tag على Branch آخر لم يُدمج أبدًا لا يمكن الوصول إليه ويُتجاهل.
- **قراءة الرقم كنسخة:** في `v1.0.0-2-g567ae36`، ‏`2` عدّ Commits، لا جزء من النسخة. Release التالي ما زال تسميته لك (الدرس 46).
- **استخدام مخرجات Describe كاسم Tag:** هي تعرّف Build، لكنها ليست Release. علّم Releases الحقيقية بـAnnotated SemVer Tags بدلًا من ذلك.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ Annotated Tag باسم `v1.0.0`، ثم اعمل Commitين إضافيين.
2. شغّل `git describe` وحدّد أجزاء المخرجات الثلاثة.
3. أنشئ Lightweight Tag باسم `checkpoint` على `HEAD` وقارن `git describe` بـ`git describe --tags`.
4. عدّل ملفًا دون Commit وشغّل `git describe --dirty`؛ ثم تخلّص من التغيير.
5. خذ اسم آخر Release فقط بـ`git describe --abbrev=0 --tags`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-describe](https://git-scm.com/docs/git-describe)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)

---

[السابق: Semantic Versioning](46-semantic-versioning.md) · [فهرس مسار Git](README.md) · [التالي في الخطة: فهرس مسار Git — الدرس 48 قادم](README.md)
