# الدرس 43: Annotated Tags

[English version](../../en/git/43-annotated-tags.md)

## ما هو؟

**Annotated Tag** كائن Git كامل قائم بذاته (Object)، لا مجرد اسم. وإضافة إلى إشارته إلى Commit، يخزّن:

- رسالة (مثلًا Release Notes)،
- اسم وبريد الشخص الذي أنشأه (Tagger)،
- تاريخ إنشائه.

تنشئه بـ`-a` (Annotated) و`-m` (Message):

```bash
git tag -a v1.0.0 -m "Release 1.0.0"
```

```mermaid
flowchart LR
    A["Lightweight Tag<br/>اسم فقط"] --> B["commit"]
    C["Annotated Tag Object<br/>رسالة + Tagger + تاريخ"] --> B
```

## لماذا تحتاجه؟

- للـReleases الحقيقية: أي شخص يستلم Tag يستطيع رؤية من أصدره، ومتى، وماذا يحتوي Release.
- الرسالة تستطيع حمل Release Notes أو ملخص تغييرات.
- Annotated Tags هي ما تتوقعه الأدوات: مثلًا `git describe` (الدرس 47) يستخدم Annotated Tags افتراضيًا ويتجاهل Lightweight Tags.
- يمكن توقيعها أيضًا لاحقًا (موضوع في قسم إعدادات المشروع)، وهو ما لا تستطيعه Lightweight Tags.

قاعدة عملية: استخدم Annotated Tags لأي شيء تنشره؛ وLightweight Tags مناسبة لعلامات مرجعية خاصة ومؤقتة.

## مثال عملي خطوة خطوة (Practical Example)

### إنشاء Annotated Tag

```bash
git tag -a v1.0.0 -m "Release 1.0.0: first stable version"
```

دون `-m`، يفتح Git المحرر عندك حتى تكتب رسالة أطول:

```bash
git tag -a v1.1.0
```

لتعليم Commit أقدم بـTag، أضف Hash الخاص به في النهاية:

```bash
git tag -a v0.9.0 HEAD~2 -m "Release 0.9.0"
```

### عرض Annotated Tag

```bash
git show v1.0.0
```

```text
tag v1.0.0
Tagger: Your Name <you@example.com>
Date:   Tue Dec 15 17:16:58 2026 +0000

Release 1.0.0: first stable version

commit 15575e4e51bb9f7355b2c1ff204d19e02e775f0b
Author: Your Name <you@example.com>
...
```

لاحظ الجزأين: أولًا Tag Object نفسه (Tagger، التاريخ، الرسالة)، ثم Commit الذي يشير إليه. أما مع Lightweight Tag، فيطبع `git show` الـCommit فقط، لأنه لا يوجد Tag Object.

### رؤية الفرق في المراجع (References)

```bash
git rev-parse v1.0.0
git rev-parse v1.0.0^{commit}
```

الأول يطبع Hash الخاص بـTag Object؛ والثاني، بـ`^{commit}`، يحلّ عبر Tag إلى Commit الذي يشير إليه. أما مع Lightweight Tag فيطبع كلاهما نفس Hash.

### عرض Tags مع رسائلها

```bash
git tag -n
```

هذا يعرض كل Tag يليه السطر الأول من رسالته (ولـLightweight Tags، رسالة Commit).

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git tag -a v1.0.0 -m "Release 1.0.0"` | إنشاء Annotated Tag مع رسالة |
| `git tag -a v1.1.0` | إنشاء Annotated Tag، وكتابة الرسالة في المحرر عندك |
| `git tag -a v0.9.0 HEAD~2 -m "..."` | تعليم Commit أقدم بـAnnotated Tag |
| `git show v1.0.0` | عرض Tag Object وCommit الذي يشير إليه |
| `git tag -n` | عرض Tags مع السطر الأول من كل رسالة |
| `git rev-parse v1.0.0^{commit}` | حلّ Tag إلى Commit Hash الخاص به |

## أخطاء شائعة (Common Mistakes)

- **نسيان `-a`:** ‏`git tag v1.0.0 -m "..."` يفشل، لأن `-m` يعمل مع `-a` فقط (أو `-s`/`-u` للتوقيع). و`git tag v1.0.0` وحده ينشئ بصمت Lightweight Tag بدلًا من ذلك.
- **إعادة استخدام اسم Tag موجود أصلًا:** يرفض Git برسالة `fatal: tag 'v1.0.0' already exists`. Tags مقصود أن تكون دائمة؛ لا تحرّك Tag منشورًا إلى Commit مختلف — أنشئ نسخة جديدة بدلًا من ذلك.
- **كتابة رسالة فارغة أو بلا معنى:** الرسالة هي سجل Release. اكتب ماذا تغيّر، لا رقم النسخة مكررًا فقط.
- **تعليم Commit خاطئ بـTag:** تحقق بـ`git log --oneline --decorate` بعد التعليم للتأكد أن Tag حيث قصدت، قبل أن تدفعه.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ Annotated Tag: ‏`git tag -a v1.0.0 -m "Release 1.0.0"`.
2. أنشئ Lightweight Tag على نفس Commit: ‏`git tag v1.0.0-light`.
3. شغّل `git show` على كليهما وقارن المخرجات.
4. شغّل `git tag -n` و`git rev-parse` على كلا Tagين (مع `^{commit}` ودونه) واشرح الفرق لنفسك.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)
- [Git documentation: Tagging basics (Pro Git)](https://git-scm.com/book/en/v2/Git-Basics-Tagging)

---

[السابق: Lightweight Tags](42-lightweight-tags.md) · [فهرس مسار Git](README.md) · [التالي: دفع Tags](44-pushing-tags.md)
