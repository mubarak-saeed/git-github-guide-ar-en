# الدرس 8: Viewing Differences (Diff) — `git diff`

[English version](../../en/git/08-viewing-differences.md)

## ما هو؟

`git diff` يعرض **سطرًا بسطر** ما تغيّر في ملفاتك قبل أن تعمل له Commit. الأسطر المضافة تبدأ بـ `+`، والمحذوفة تبدأ بـ `-`، والأسطر المحيطة تظهر للسياق.

```mermaid
flowchart LR
    A["آخر Commit"] -->|"git diff --staged"| B["Staging Area"]
    B -->|"git diff"| C["Working Directory"]
    A -->|"git diff HEAD"| C
```

أي أن كل صيغة من الأمر (Command) تقارن بين مكانين مختلفين، واختيار الصيغة الصحيحة هو سر فهمه.

## لماذا تحتاجه؟

- لمراجعة شغلك قبل عمل Commit والتأكد أنك لم تترك كود تجارب أو أسرارًا أو تعديلات غير مقصودة.
- لكتابة Commit Message دقيقة تصف ما تغيّر فعلًا.
- لفهم ما أضفته إلى Staging Area بالضبط قبل أن يصبح جزءًا من الـ History.

## مثال عملي خطوة بخطوة (Practical Example)

1. عدّل ملفًا سبق عمل Commit له، مثلًا أضف سطرًا إلى `a.txt`.
2. اعرض الـ Diff:

```bash
git diff
```

سترى مخرجات تشبه:

```diff
diff --git a/a.txt b/a.txt
index ce01362..97531f3 100644
--- a/a.txt
+++ b/a.txt
@@ -1 +1,2 @@
 hello
+hello2
```

كيف تقرأها؟

- `--- a/a.txt` و`+++ b/a.txt`: النسخة (Copy) القديمة والجديدة من الملف (File).
- `@@ -1 +1,2 @@`: موضع التغيير: كان يبدأ عند السطر (Line) 1 وطوله سطر واحد، وأصبح طوله سطرين.
- السطر الذي يبدأ بمسافة (` hello`): سياق لم يتغيّر.
- السطر الذي يبدأ بـ `+`: سطر مضاف. ولو حذفت سطرًا لظهر بـ `-`.

3. الآن أضف الملف إلى Staging Area وجرّب الـ Diff من جديد:

```bash
git add a.txt
git diff
```

لن يظهر شيء! لأن `git diff` وحده يقارن الـ Working Directory بالـ Staging Area، وبعد الإضافة أصبحا متطابقين.

4. لعرض ما أضفته إلى Staging Area مقارنة بآخر Commit:

```bash
git diff --staged
```

(و`git diff --cached` اسم آخر لنفس الأمر.)

## أوامر جاهزة (Commands)

```bash
# تعديلات غير Staged: Working Directory مقابل Staging Area
git diff

# تعديلات Staged: Staging Area مقابل آخر Commit
git diff --staged

# كل التعديلات دفعة واحدة: Working Directory مقابل آخر Commit
git diff HEAD

# Diff لملف واحد فقط
git diff file.txt
git diff --staged file.txt

# ملخص إحصائي بدل الأسطر كاملة
git diff --stat

# أسماء الملفات المتغيرة فقط
git diff --name-only

# مقارنة Commitَين (بالـ Hash المختصر من git log --oneline)
git diff abc1234 def5678
```

## أخطاء شائعة (Common Mistakes)

- **`git diff` لا يعرض شيئًا رغم وجود تعديلات**: غالبًا لأن التعديلات (Changes) Staged أصلًا؛ استخدم `git diff --staged`. أو لأن الملف جديد Untracked؛ الملفات الجديدة لا تظهر في `git diff` حتى تضيفها إلى Staging Area أول مرة.
- **عمل Commit دون مراجعة الـ Diff**: عادة سيئة تسرّب كود التصحيح المؤقت (`console.log` مثلًا) إلى الـ History. اجعل `git diff` و`git diff --staged` خطوة ثابتة قبل كل Commit.
- **الخلط بين الاتجاهين**: `git diff` للتعديلات غير الـ Staged، و`--staged` للـ Staged، و`HEAD` للكل. إذا شككت، ابدأ بـ `git diff HEAD` لترى الصورة الكاملة.
- **قراءة كل سطر في ملفات ضخمة**: استخدم `--stat` أو `--name-only` أولًا لتحديد الملفات، ثم افحص كل ملف على حدة.

## تمرين (Exercise)

1. في Repository تجريبي فيه ملف سبق عمل Commit له، عدّل سطرًا موجودًا وأضف سطرًا جديدًا واحذف سطرًا ثالثًا.
2. نفّذ `git diff` وحدّد في المخرجات (Output): الأسطر المضافة، والمحذوفة، وسطر الموضع `@@`.
3. أضف الملف إلى Staging Area، ثم قارن بين مخرجات `git diff` و`git diff --staged` و`git diff HEAD`. اشرح لنفسك لماذا اختلفت.
4. عدّل الملف مرة أخرى دون إضافته إلى Staging Area، ونفّذ الأوامر الثلاثة مجددًا ولاحظ أين يظهر التعديل الجديد في كل منها.
5. اعمل Commit لكل شيء، ثم نفّذ `git diff --stat HEAD~1 HEAD` لترى ملخص آخر Commit.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-diff](https://git-scm.com/docs/git-diff)

---

[السابق: Commit Messages وConventional Commits](07-commit-messages.md) · [الفهرس](README.md) · [التالي: عرض History](09-viewing-history.md)
