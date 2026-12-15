# الدرس 10: Viewing a Commit or File — `git show`

[English version](../../en/git/10-viewing-a-commit-or-file.md)

## ما هو؟

`git show` يعرض تفاصيل Commit واحد: رسالته والـAuthor وتاريخه وDiff الذي أحدثه. ويستطيع أيضًا عرض محتوى ملف كما كان في Commit قديم، دون أن تغيّر ملفاتك الحالية.

الفرق ببساطة:

- `git log` = قائمة History كلها.
- `git show` = فتح عنصر واحد من القائمة وقراءة تفاصيله.

```mermaid
flowchart LR
    A["git log --oneline<br/>ابحث عن رقم Commit"] --> B["git show 26f4339<br/>اعرض تفاصيله"]
    B --> C["git show 26f4339:app.txt<br/>اعرض ملفًا كما كان وقتها"]
```

## لماذا تحتاجه؟

- لتراجع بالضبط ماذا غيّر Commit معيّن قبل أن تبني عليه أو تتراجع عنه.
- لتقرأ نسخة قديمة من ملف دون الرجوع بالمشروع (Project) كله إلى الوراء.
- لتفهم عمل زميلك: ماذا أضاف وماذا حذف في آخر Commit.

## مثال عملي خطوة خطوة (Practical Example)

1. اعرض تفاصيل آخر Commit:

   ```bash
   git show
   ```

   بدون أي رقم، يعرض `git show` Commit الحالي (`HEAD`) مع Diff الخاص به كاملًا.

2. اعرض Commit محددًا بالـHash القصير من الدرس السابق:

   ```bash
   git log --oneline
   git show 26f4339
   ```

3. اعرض ملخص الملف (File)ات فقط، دون Diff:

   ```bash
   git show --stat HEAD
   ```

   و`HEAD~1` يعني Commit الذي قبل الأخير:

   ```bash
   git show --stat HEAD~1
   ```

4. اعرض أسماء الملفات التي غيّرها Commit فقط:

   ```bash
   git show --name-only --format= HEAD
   ```

5. اعرض محتوى ملف كما كان في Commit قديم:

   ```bash
   git show HEAD~1:app.txt
   ```

   الصيغة هي `Hash Commit` ثم `:` ثم `مسار الملف`. الناتج يُطبع على الشاشة فقط، وملفك الحالي لا يتغير.

6. إذا أردت حفظ النسخة (Copy) القديمة في ملف جديد للمقارنة:

   ```bash
   git show HEAD~1:app.txt > app-old.txt
   ```

   انتبه: علامة `>` تكتب فوق الملف الهدف إن كان موجودًا، فاختر اسمًا جديدًا.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git show` | تفاصيل وDiff آخر Commit |
| `git show <hash>` | تفاصيل Commit محدد بالـHash |
| `git show --stat HEAD` | ملخص ملفات آخر Commit |
| `git show HEAD~1` | Commit قبل الأخير |
| `git show --name-only --format= HEAD` | أسماء الملفات المتغيرة فقط |
| `git show HEAD:app.txt` | محتوى `app.txt` في آخر Commit |
| `git show <hash>:docs/guide.md` | محتوى ملف في Commit قديم |
| `git show <hash>:app.txt > app-old.txt` | حفظ النسخة القديمة في ملف جديد |

## أخطاء شائعة (Common Mistakes)

- **مسار الملف يُكتب من جذر الـRepository:** في `git show HEAD:docs/guide.md` المسار (Path) محسوب من الـRoot الخاص بالـRepository، لا من مجلدك الحالي.
- **الملف لم يكن موجودًا في ذلك Commit:** ستحصل على خطأ مثل `path 'app.txt' does not exist in 'HEAD~1'`، ومعناه أن الملف أُنشئ أو أُعيدت تسميته بعد ذلك Commit.
- **نسيان النقطتين `:`:** الأمر `git show HEAD app.txt` يعرض Diff الخاص بCommit في هذا الملف، بينما `git show HEAD:app.txt` يعرض محتوى الملف نفسه. الفرق صغير لكن النتيجة مختلفة.
- **الظن أن العرض يسترجع الملف:** `git show` للقراءة فقط. استرجاع نسخة قديمة فوق ملفك الحالي موضوع درس Restore لاحقًا (`git restore`).
- **استخدام Hash خاطئ أو ناقص جدًا:** انسخ الـHash القصير من `git log --oneline` كما هو.

## تمرين (Exercise)

1. اعرض آخر Commit بـ`git show` واقرأ Diff: ما الذي أُضيف وما الذي حُذف؟
2. اعرض ملخصه فقط بـ`git show --stat HEAD` وقارن النتيجتين.
3. اختر ملفًا تغيّر مؤخرًا، واعرض نسخته قبل آخر تعديل بـ`git show HEAD~1:<path>`.
4. احفظ النسخة القديمة في ملف جديد باسم مختلف، وقارنها بالنسخة الحالية.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-show](https://git-scm.com/docs/git-show)

---

[السابق: عرض History — `git log`](09-viewing-history.md) · [فهرس مسار Git](README.md) · [التالي: تجاهل الملفات — `.gitignore`](11-ignoring-files.md)
