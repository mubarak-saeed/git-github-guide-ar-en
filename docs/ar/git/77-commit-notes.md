# الدرس 77: Commit Notes — `git notes`

[English version](../../en/git/77-commit-notes.md)

## ما هو؟

يُرفق `git notes` معلومات إضافية بـCommit *بعد حدوثه*، دون تغيير الـCommit نفسه. تُخزّن الملاحظة (Note) منفصلة — افتراضيًا تحت الـRef ‏`refs/notes/commits` — ويعرضها `git log` تحت رسالة الـCommit كقسم `Notes:`.

ولأن الـCommit لا يُمسّ، لا يتغير الـHash الخاص به ولا يُعاد كتابة أي تاريخ. تستطيع إضافة الملاحظات أو تحريرها أو إزالتها في أي وقت، حتى لـCommits قديمة منشورة.

```mermaid
flowchart LR
    A["Commit a1b2c3d<br/>(دون تغيير)"] --- B["Note: 'Reviewed by Sara;<br/>fixes issue #42'"]
    B --> C["مخزّنة في<br/>refs/notes/commits"]
```

## لماذا تحتاجه؟

- لتسجيل نتائج مراجعة أو اختبار مقابل Commit بعد إنشائه.
- لربط Commit بمعلومات خارجية (تذكرة أو نشر Deployment أو نتيجة قياس أداء) اكتُشفت لاحقًا.
- تستخدم الأدوات الملاحظات لتخزين بيانات وصفية (Metadata) — مثلًا، تُرفق بعض أنظمة CI نتائج البناء (Build) بـCommits.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: إضافة ملاحظة إلى أحدث Commit

```bash
git notes add -m "Reviewed and tested locally." HEAD
```

### الخطوة 2: رؤيتها في الـLog

```bash
git log -1
```

```text
commit a1b2c3d...
Author: ...
Date:   ...

    feat: add search

Notes:
    Reviewed and tested locally.
```

### الخطوة 3: عرض الملاحظات وإلحاقها وتحريرها

```bash
git notes show HEAD
git notes append -m "Also verified on staging." HEAD
git notes edit HEAD
```

يضيف `append` فقرة جديدة؛ ويفتح `edit` محررك. لاحظ أن `git notes add` يرفض إذا وُجدت ملاحظة أصلًا — استخدم `append` أو `edit` أو `add -f` للكتابة فوقها.

### الخطوة 4: سرد كل الملاحظات

سرد كل الملاحظات (كائن الملاحظة ← الكائن المُعلّق عليه):

```bash
git notes list
```

### الخطوة 5: إزالة ملاحظة

```bash
git notes remove HEAD
```

### مشاركة الملاحظات

**لا** تُدفع الملاحظات Push ولا تُجلب Fetch افتراضيًا. شاركها صراحة:

```bash
git push origin refs/notes/commits
git fetch origin refs/notes/commits:refs/notes/commits
```

لجعل الجلب Fetch تلقائيًا، أضف Fetch Refspec مرة واحدة:

```bash
git config --add remote.origin.fetch 'refs/notes/*:refs/notes/*'
```

إذا حرّر شخصان الملاحظات مستقلًا، فقد يتباعد تاريخا ملاحظاتهما؛ يدمج `git notes merge` ‏Notes Ref في آخر.

### مساحات أسماء ملاحظات منفصلة (Namespaces)

استخدم `--ref` لإبقاء أنواع الملاحظات المختلفة منفصلة، مثلًا ملاحظات مراجعة مقابل نتائج CI:

```bash
git notes --ref=reviews add -m "Approved." HEAD
git log --show-notes=reviews -1
```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git notes add -m "text" <commit>` | إرفاق ملاحظة |
| `git notes append -m "text" <commit>` | إضافة فقرة إلى ملاحظة موجودة |
| `git notes edit <commit>` | تحرير ملاحظة في محررك |
| `git notes show <commit>` | طباعة ملاحظة Commit |
| `git notes list` | سرد كل الملاحظات |
| `git notes remove <commit>` | حذف ملاحظة |
| `git notes copy <from> <to>` | نسخ ملاحظة إلى Commit آخر |
| `git push origin refs/notes/commits` | مشاركة الملاحظات مع الـRemote |

## أخطاء شائعة (Common Mistakes)

- **توقّع أن تسافر الملاحظات مع `git push`:** لا تفعل. دون دفع `refs/notes/commits` Push، لا يراها الزملاء أبدًا — وClone جديد لا يحتوي أيًا منها.
- **استخدام الملاحظات بدل رسالة Commit جيدة:** المعلومات المعروفة وقت الـCommit تنتمي إلى الرسالة، حيث هي دائمة ومرئية دائمًا. الملاحظات للمعلومات المتعلَّمة لاحقًا.
- **افتراض أن الملاحظات تنجو من إعادة كتابة تلقائيًا:** بعد Rebase أو Amend، للـCommit Hash جديد، فتبقى ملاحظته مرفقة بالـHash القديم. ينسخ Git الملاحظات أثناء بعض العمليات إذا هُيّئ `notes.rewriteRef`، لكن لا تعتمد على ذلك دون تحقق — تحقق بعد إعادة الكتابة.
- **وضع أسرار في الملاحظات:** الملاحظات كائنات Git عادية؛ بمجرد دفعها Push، هي عامة كالـCommits.
- **الخلط بين الملاحظات وAnnotated Tags:** يسمّي Tag نقطة في التاريخ؛ تُعلّق ملاحظة على كائن دون تسميته.

## تمرين (Exercise)

1. في Repository تجريبي، أضف ملاحظة إلى Commit أقدم واعثر عليها بـ`git log`.
2. ألحق فقرة ثانية، ثم اعرض الملاحظة بـ`git notes show`.
3. أنشئ Clone ثانيًا (أو Bare Remote) وادفع الـBranch فقط Push — تأكد أن الملاحظة مفقودة هناك. ثم ادفع `refs/notes/commits` Push واجلبها Fetch في الـClone.
4. أزل الملاحظة وتأكد أن `git notes list` فارغ.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-notes](https://git-scm.com/docs/git-notes)
- [Pro Git: Notes](https://git-scm.com/book/en/v2/Git-Tools-Notes)

---

[السابق: Replacing a Commit Temporarily — `git replace`](76-replacing-a-commit-temporarily.md) · [فهرس مسار Git](README.md) · [التالي: Bundling and Transferring a Repository — `git bundle`](78-bundling-and-transferring-a-repository.md)
