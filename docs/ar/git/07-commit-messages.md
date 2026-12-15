# الدرس 7: Commit Messages and Conventional Commits

[English version](../../en/git/07-commit-messages.md)

## ما هو؟

الـ Commit Message هي الوصف الذي تكتبه مع كل Commit ليشرح **ماذا تغيّر ولماذا**. و**Conventional Commits** هي اتفاقية موحّدة لصياغة هذه الرسائل، تجعل الـ History واضحًا وقابلًا للقراءة الآلية (لتوليد Changelog مثلًا).

الصيغة الأساسية:

```text
<type>: <description>

[body اختياري: شرح أوفى]

[footer اختياري: مثل ربط برقم Issue]
```

مثال كامل:

```text
feat: add password reset by email

Users can now request a reset link from the login page.
The link expires after 30 minutes.

Closes #42
```

## لماذا تحتاجه؟

- بعد أشهر، الرسالة الجيدة تخبرك **لماذا** حدث التغيير، لا ماذا فقط (الكود (Code) نفسه يخبرك بماذا).
- تسهّل مراجعة الشغل على الفريق، وتتبّع سبب أي خطأ لاحقًا.
- الصيغة الموحدة تتيح للأدوات توليد Changelog وإصدارات تلقائيًا.

## الأنواع الشائعة (Types)

| النوع | متى تستخدمه |
|---|---|
| `feat` | ميزة جديدة |
| `fix` | إصلاح خطأ |
| `docs` | تعديل التوثيق فقط |
| `style` | تنسيق لا يغيّر السلوك (مسافات، فواصل) |
| `refactor` | إعادة هيكلة دون تغيير السلوك |
| `perf` | تحسين أداء |
| `test` | إضافة أو تعديل اختبارات |
| `build` | نظام البناء أو الحزم |
| `ci` | إعدادات التكامل المستمر |
| `chore` | مهام صيانة لا تمس الكود الإنتاجي |

ويمكن إضافة **Scope** بين قوسين لتحديد الجزء المتأثر:

```text
fix(auth): reject expired tokens
feat(cart): add discount code field
```

وإذا كان التغيير **كاسرًا للتوافق** (Breaking Change) أضف علامة `!` قبل النقطتين، واشرحه في الـ Footer:

```text
feat(api)!: rename user endpoint

BREAKING CHANGE: /api/users is now /api/members
```

## مثال عملي خطوة بخطوة (Practical Example)

لنفترض أنك أصلحت خطأ: زر الدخول لا يعمل عند إدخال بريد بصيغة خاطئة.

1. رسالة ضعيفة:

```text
fix bug
```

لا تخبر أحدًا أي خطأ ولا أين.

2. Commit Message جيدة بنفس الصيغة الموحدة:

```bash
git commit -m "fix(auth): show error when email format is invalid"
```

3. وإذا احتاج التغيير شرحًا، افتح المحرر بكتابة `git commit` دون `-m`، واكتب عنوانًا قصيرًا، ثم سطرًا فارغًا، ثم الشرح:

```text
fix(auth): show error when email format is invalid

The login form silently failed on invalid emails.
Now it highlights the field and shows a clear message.
```

## أوامر جاهزة (Commands)

```bash
# Commit Message من سطر واحد
git commit -m "feat: add search to products page"

# Commit Message بعنوان وBody من سطر الأوامر مباشرة
git commit -m "fix: prevent duplicate orders" -m "The submit button is now disabled after the first click."

# فتح المحرر لكتابة Commit Message كاملة
git commit

# عرض آخر الـ Commit Messages للمراجعة
git log --oneline
```

## Practical Rules for a Good Commit Message

- العنوان (Title) قصير (يفضل ألا يتجاوز 50 حرفًا تقريبًا) وبلغة واحدة متفق عليها في المشروع (Project).
- اكتب بصيغة الأمر (Command): `add` لا `added` ولا `adds` — كأنك تكمل جملة: «هذا الـ Commit سوف...».
- لا تنهِ العنوان بنقطة.
- اشرح **السبب** في الـ Body، لا تعيد وصف الكود.
- Commit Message واحدة لغرض واحد: إذا احتجت كلمة «و» كثيرًا، فربما الـ Commit يحتاج تقسيمًا.

## أخطاء شائعة (Common Mistakes)

- رسائل مثل `update` أو `changes` أو `final` لا تعني شيئًا بعد أسبوع.
- خلط لغتين أو صيغتين في نفس المشروع دون اتفاق.
- عنوان طويل جدًا يشرح كل التفاصيل بدل وضعها في الـ Body.
- نسيان السطر (Line) الفارغ بين العنوان والـ Body، فتظهر الرسالة كلها كعنوان واحد مشوّش في الأدوات.
- كتابة الرسالة على عجل قبل عمل الـ Commit: راجع ما أضفته إلى Staging Area أولًا (`git diff --staged` — الدرس التالي) ثم اكتب رسالة تصفه بدقة.

## تمرين (Exercise)

أعد صياغة الرسائل الضعيفة التالية بصيغة Conventional Commits، واختر النوع المناسب لكل منها:

1. `تعديلات`
2. `صلحت المشكلة`
3. `added new page and fixed css and updated readme`

ثم في Repository تجريبي: أنشئ ملفًا واعمل له Commit برسالة كاملة (عنوان + Body) باستخدام `git commit` دون `-m`، واعرضها بـ `git log` للتأكد من شكلها.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Pro Git: Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project)

---

[السابق: إنشاء Commit](06-saving-changes.md) · [الفهرس](README.md) · [التالي: عرض Diff](08-viewing-differences.md)
