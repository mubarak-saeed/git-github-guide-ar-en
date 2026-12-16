# الدرس 32: CodeQL

[English version](../../en/github/32-codeql.md)

## ما هو؟

CodeQL هو محرك فحص الكود (Code Scanning) في GitHub. يبني قاعدة بيانات من الكود ويشغّل استعلامات (Queries) تبحث عن مشاكل أمنية — مثل حقن SQL (SQL Injection) أو البرمجة عبر المواقع (Cross-site Scripting) — ويبلّغ عنها كتنبيهات (Alerts) في تبويب **Security**، مع مسار تدفق البيانات (Data-flow Path) الذي يجعل الكود عرضة للثغرة.

## لماذا تحتاجه؟

- يجد أنماط ثغرات تفوتها الاختبارات وأدوات الـLinting.
- تظهر التنبيهات على الـPull Requests، قبل أن يندمج كود ذو ثغرة.
- مجاني للـRepositories العامة.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: افتح إعداد فحص الكود

اذهب إلى **Settings → Advanced Security → Code scanning** (أو **Security → Code scanning → Set up**).

### الخطوة 2: اختر الإعداد الافتراضي (Default Setup)

للغات المدعومة، لا يحتاج الإعداد الافتراضي ملف Workflow؛ GitHub يدير التحليل.

### الخطوة 3: اقرأ التنبيهات

افتح **Security → Code scanning** وتتبّع مسار تنبيه عبر الكود قبل إصلاحه.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```text
Repository → Security → Code scanning → Set up → Default
```

في الإعداد المتقدم (Advanced Setup)، يضيف GitHub Workflow يستخدم `github/codeql-action/init` و`autobuild` و`analyze`، يعمل عند الـPush والـPull Request وبجدولة أسبوعية. فضّل الإعداد الافتراضي ما لم تحتج استعلامات مخصصة أو خطوات بناء خاصة.

## جرّبه على GitHub (Try it on GitHub)

[فحص الكود (Code Scanning) في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/security/code-scanning)

## أخطاء شائعة (Common Mistakes)

- رفض التنبيهات (Dismiss) دون قراءة مسار تدفق البيانات؛ كثير منها حقيقي.
- الفحص بجدولة فقط، فتُكتشف المشاكل بعد الدمج بدل اكتشافها على الـPull Request.
- توقّع أن يغطي CodeQL كل لغة — تحقق من قائمة اللغات المدعومة في التوثيق.

## تمرين (Exercise)

1. فعّل الإعداد الافتراضي في Repository بلغة مدعومة.
2. افتح تنبيهًا واحدًا (أو تأكد من نتيجة نظيفة) في تبويب Security.

## المصادر الرسمية (Official References)

- [About code scanning with CodeQL](https://docs.github.com/en/code-security/code-scanning/introduction-to-code-scanning/about-code-scanning-with-codeql)
- [Configuring default setup for code scanning](https://docs.github.com/en/code-security/code-scanning/enabling-code-scanning/configuring-default-setup-for-code-scanning)

---

[⬅ السابق: Dependabot](31-dependabot.md) · [الفهرس](README.md) · [التالي: GitHub Pages ➡](33-github-pages.md)
