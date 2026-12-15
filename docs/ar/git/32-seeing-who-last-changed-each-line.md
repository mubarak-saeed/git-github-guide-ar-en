# الدرس 32: Seeing Who Last Changed Each Line — `git blame`

[English version](../../en/git/32-seeing-who-last-changed-each-line.md)

## ما هو؟

أمر `git blame <file>` يعلّم كل سطر في ملف بـ**الـCommit الذي غيّره أخيرًا**: Hash الـCommit ومؤلفه وتاريخه. رغم الاسم، الهدف ليس اللوم — بل السياق: فهم *لماذا* يوجد سطر و*متى* وصل.

```mermaid
flowchart LR
    A["git blame app.txt"] --> B["كل سطر:<br/>hash + author + date"]
    B --> C["git show <hash><br/>الـCommit والرسالة كاملان"]
    C --> D["فهم لماذا يوجد السطر"]
```

## لماذا تحتاجه؟

- وجدت سطرًا مربكًا وتريد رسالة الـCommit التي تشرح لماذا كُتب بهذه الطريقة.
- خطأ يشير إلى سطر محدد، وتحتاج معرفة أي Commit أدخله (وماذا غيّر ذلك الـCommit أيضًا).
- تريد معرفة من يعرف هذا الجزء من الكود أفضل، لتسأل الشخص الصحيح.

## مثال عملي خطوة خطوة (Practical Example)

1. علّم ملفًا:

   ```bash
   git blame app.txt
   ```

   ```text
   ^<hash> (Author Name 2026-12-15 17:17:51 +0000 1) line1
   <hash>  (Author Name 2026-12-15 17:17:51 +0000 2) v2
   ```

   يُظهر كل سطر: Hash الـCommit الذي مسّه أخيرًا، والمؤلف، والتاريخ، ورقم السطر، والسطر نفسه. تعني `^` قبل الـHash أن السطر يأتي من أول Commit (حدّي) للـRepository لذلك الملف.

2. ركّز على أسطر قليلة بدل الملف كله:

   ```bash
   git blame -L 1,2 app.txt
   ```

   يُظهر `-L 1,2` الأسطر من 1 إلى 2. هذا هو الشكل الذي ستستخدمه أكثر: علّم بالضبط الأسطر التي تحقق فيها.

3. اقرأ القصة الكاملة خلف سطر بعرض الـCommit الخاص به:

   ```bash
   git show <hash>
   ```

   تشرح رسالة الـCommit وبقية التغيير عادة هدف السطر.

4. صيغ مفيدة:

   ```bash
   git blame --date=short app.txt
   git blame -e app.txt
   git blame -w app.txt
   ```

   يُظهر `--date=short` التاريخ فقط، ويُظهر `-e` بريد المؤلف بدل الاسم، ويتجاهل `-w` تغييرات المسافات البيضاء فقط، فلا تخفي إعادة التنسيق الـCommit الذي كتب السطر حقًا.

5. إن **نُقلت** الأسطر من ملف آخر، يطلب `-C` من Git اكتشاف النقل ونسبته إلى الـCommit الأصلي:

   ```bash
   git blame -C app.txt
   ```

> **ملاحظة:** يُظهر Blame *آخر* Commit مسّ كل سطر، وقد يكون مرور تنسيق بدل الـCommit الذي أدخل المنطق. عندما يحدث ذلك، استخدم `-w`، أو علّم الملف كما كان قبل ذلك الـCommit: `git blame <commit>^ -- app.txt`.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git blame file.txt` | تعليم كل سطر بالـCommit الذي غيّره أخيرًا |
| `git blame -L 10,20 file.txt` | تعليم الأسطر من 10 إلى 20 فقط |
| `git blame --date=short file.txt` | عرض تواريخ قصيرة |
| `git blame -e file.txt` | عرض بريد المؤلفين بدل الأسماء |
| `git blame -w file.txt` | تجاهل تغييرات المسافات البيضاء فقط |
| `git blame -C file.txt` | اكتشاف الأسطر المنقولة أو المنسوخة من ملفات أخرى |
| `git blame <commit>^ -- file.txt` | تعليم الملف كما كان قبل Commit |
| `git show <commit-hash>` | قراءة الـCommit الكامل خلف سطر |

## أخطاء شائعة (Common Mistakes)

- **استخدام Blame لإسناد الخطأ:** مؤلف سطر هو الشخص الذي يستطيع شرحه، لا بالضرورة الشخص الذي سبّب خطأ. استخدم Blame للسياق والأسئلة، لا الاتهامات.
- **الوثوق بآخر مسّة عميانيًا:** قد يدّعي Commit إعادة تنسيق أو إعادة تسمية كل سطر. اجمع Blame مع `-w` و`git show` للعثور على التغيير ذي المعنى.
- **تعليم الملف الكبير كله:** تصبح المخرجات غير قابلة للقراءة. ضيّقها بـ`-L` إلى الأسطر التي تهمك فعليًا.
- **نسيان الأسطر غير المحفوظة في Commit:** الأسطر التي عدّلتها ولم تعمل لها Commit تظهر `Not Committed Yet`. اعمل Commit أولًا إن أردتها منسوبة.

## تمرين (Exercise)

1. في مشروع تجريبي، أنشئ ملفًا بأسطر قليلة واعمل له Commit. ثم عدّل سطرًا واحدًا وأضف آخر، واعمل Commit مجددًا.
2. شغّل `git blame <file>` وحدّد أي Commit يملك كل سطر.
3. استخدم `git blame -L` لعرض أسطر الـCommit الثاني فقط.
4. خذ Hash واحدًا من المخرجات وشغّل `git show <hash>`. هل تشرح رسالة الـCommit السطر؟
5. أعد تنسيق مسافات الملف البيضاء فقط، واعمل Commit، وقارن `git blame` مع `git blame -w`. ما الفرق الذي يحدثه `-w`؟

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-blame](https://git-scm.com/docs/git-blame)
- [Pro Git: Debugging with Git](https://git-scm.com/book/en/v2/Git-Tools-Debugging-with-Git)

---

[السابق: العثور على الـCommit الذي أدخل خطأ — `git bisect`](31-finding-the-commit-that-introduced-a-bug.md) · [فهرس مسار Git](README.md) · [التالي في الخطة: فهرس مسار Git — الدرس 33 قادم](README.md)
