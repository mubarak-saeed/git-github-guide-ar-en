# الدرس 79: Archiving a Project Snapshot — `git archive`

[English version](../../en/git/79-archiving-a-project-snapshot.md)

## ما هو؟

يُصدّر `git archive` ملفات Commit أو Tag أو Tree واحد كملف `.zip` أو `.tar` — لقطة نظيفة للمشروع عند تلك النقطة، **دون** مجلد `.git` ودون أي تاريخ.

```mermaid
flowchart LR
    A["Tag v1.0.0"] -->|"git archive<br/>--format=zip"| B["myapp-v1.0.0.zip<br/>(ملفات فقط،<br/>لا .git، لا تاريخ)"]
```

هذا بالضبط ما يقدمه GitHub كتنزيل «Source code (zip)» في صفحة إصدار (Release).

## لماذا تحتاجه؟

- نشر لقطة إصدار لمستخدمين لا يستخدمون Git.
- إرسال ملفات المشروع عند إصدار محدد إلى عميل أو مراجع.
- تغذية شجرة مصدر نظيفة في عملية بناء (Build) أو نشر (Deployment).

لنقل *التاريخ*، استخدم `git bundle` (الدرس السابق) بدلًا من ذلك.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: أرشفة Tag كـZip، بمجلد علوي بالداخل

```bash
git archive --format=zip --prefix=myapp-v1.0.0/ -o myapp-v1.0.0.zip v1.0.0
```

يضع `--prefix` كل ملف تحت `myapp-v1.0.0/` داخل الأرشيف، حتى لا ينثر فك الضغط ملفات في المجلد الحالي. لاحظ الشرطة المائلة الختامية.

### الخطوة 2: أو إنشاء Tarball مضغوط لطرف الـBranch الحالي

```bash
git archive --format=tar.gz --prefix=myapp/ -o myapp.tar.gz HEAD
```

دون `-o`، يُكتب الأرشيف إلى الإخراج القياسي (Standard Output)، لتستطيع تمريره عبر Pipe: ‏`git archive HEAD | tar -t` يسرد محتوياته.

### الخطوة 3: أرشفة جزء فقط من الـTree بتسمية مسارات

```bash
git archive -o docs.zip HEAD docs/
```

### التحكم فيما يدخل: `.gitattributes`

تؤثر سمتان (Attributes) (الدرس 55) على الأرشيفات:

- `export-ignore` — إبقاء ملف متتبَّع خارج الأرشيفات، مثلًا تجهيزات اختبار (Test Fixtures) أو إعدادات CI:

  ```text
  tests/ export-ignore
  .github/ export-ignore
  ```

- `export-subst` — توسيع عناصر نائبة (Placeholders) مثل `$Format:%H$` في ملف بمعلومات Commit عند الأرشفة، مفيد لملف `version.txt` يسجّل بالضبط من أي Commit جاءت لقطة:

  ```text
  version.txt export-subst
  ```

تنطبق كلتاهما فقط على `git archive` (وتنزيلات مصدر GitHub)؛ Clones وCommits عادية لا تتأثر.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git archive --format=zip -o out.zip v1.0.0` | لقطة Zip لـTag |
| `git archive --format=tar.gz -o out.tar.gz HEAD` | Tarball مضغوط بـGzip للطرف الحالي |
| `git archive --prefix=myapp/ HEAD` | وضع الملفات تحت مجلد علوي |
| `git archive -o docs.zip HEAD docs/` | أرشفة مجلد فرعي فقط |
| `git archive HEAD \| tar -t` | سرد محتويات أرشيف دون استخراج |

## أخطاء شائعة (Common Mistakes)

- **توقّع تاريخ أو `.git` بالداخل:** الأرشيف ملفات فقط. لا يستطيع المستقبِل عمل Commit عودة أو رؤية إصدارات سابقة — تلك مهمة Bundle.
- **أرشفة تغييرات غير معمول لها Commit:** يستخدم `git archive HEAD` الـCommit، لا مجلد عملك. التعديلات غير المعمول لها Commit والملفات غير المتتبعة لا تُشمل؛ اعمل Commit أولًا إذا انتمت إلى اللقطة.
- **نسيان `--prefix`:** دونه، يُسقط فك الضغط ملفات سائبة في أي مجلد يوجد فيه المستخدم.
- **افتراض أن `.gitignore` يتحكم بالأرشيفات:** ملفات متجاهَلة لكن متتبَّعة ما زالت تظهر. استخدم `export-ignore` في `.gitattributes` لاستبعاد ملفات متتبَّعة.
- **أرشفة اسم Branch يتحرك:** لإصدار، أرشف الـTag، حتى تطابق اللقطة دائمًا الإصدار المنشور.

## تمرين (Exercise)

1. في Repository تجريبي، ضع Tag ‏`v1.0.0` على Commit وأنشئ أرشيف Zip له بـ`--prefix`.
2. فك ضغطه في مكان آخر وتأكد أنه لا مجلد `.git`.
3. أضف مجلد `tests/`، وعلّمه `export-ignore` في `.gitattributes`، واعمل Commit، وأرشف مجددًا. تأكد أن `tests/` غائب من الأرشيف لكن حاضر في الـRepository.
4. عدّل ملفًا دون عمل Commit، وأرشف `HEAD`، وتحقق أن تعديلك ليس في اللقطة.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-archive](https://git-scm.com/docs/git-archive)
- [Git documentation: gitattributes](https://git-scm.com/docs/gitattributes)

---

[السابق: Bundling and Transferring a Repository — `git bundle`](78-bundling-and-transferring-a-repository.md) · [فهرس مسار Git](README.md) · [التالي: Repository Maintenance — `git gc` and `git prune`](80-repository-maintenance.md)
