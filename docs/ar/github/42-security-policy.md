# الدرس 42: SECURITY.md

[English version](../../en/github/42-security-policy.md)

## ما هو؟

ملف `SECURITY.md` هو سياسة الأمان (Security Policy) عندك: أي النسخ تتلقى إصلاحات وكيف تُبلَّغ ثغرة (Vulnerability) بشكل خاص بدل Issue عام. يعرضه GitHub تحت تبويب **Security**، ويقترن جيدًا بالإبلاغ الخاص عن الثغرات (Private Vulnerability Reporting) عند تفعيله.

## لماذا تحتاجه؟

- يحصل الباحثون على قناة خاصة آمنة بدل الإفصاح العام.
- يستطيع المستخدمون رؤية النسخ ما تزال مدعومة.
- يُظهر أن المشروع يأخذ الأمان بجدية.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: أنشئ الملف

أضف `SECURITY.md` في الجذر (يتعرّف GitHub عليه أيضًا في `docs/` و`.github/`).

### الخطوة 2: بيّن النسخ المدعومة

جدول صغير بالنسخ وإن كانت تتلقى إصلاحات أمان.

### الخطوة 3: أعطِ مسار إبلاغ

عنوان بريد أو، أفضل، الإبلاغ الخاص عن الثغرات في GitHub إن فعّلته في الإعدادات.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```markdown
# Security Policy

## Supported versions

| Version | Supported |
| ------- | --------- |
| 2.x     | Yes       |
| 1.x     | No        |

## Reporting a vulnerability

يرجى الإبلاغ بشكل خاص عبر تبويب Security
(«Report a vulnerability») بدل فتح Issue عام.
نهدف إلى الرد خلال 72 ساعة.
```

## جرّبه على GitHub (Try it on GitHub)

[سياسة أمان هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/security/policy)

## أخطاء شائعة (Common Mistakes)

- طلب Issues عامة عن الثغرات، مما يعرّض المستخدمين قبل وجود إصلاح.
- الوعد بأوقات رد لا تستطيع الوفاء بها.
- جدول نسخ مدعومة لا يُحدَّث أبدًا بعد إصدار رئيسي.

## تمرين (Exercise)

1. اكتب `SECURITY.md` فيه النسخ المدعومة ومسار إبلاغ خاص.
2. افتح تبويب Security وتأكد أن السياسة معروضة.

## المصادر الرسمية (Official References)

- [Adding a security policy to your repository](https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository)
- [Configuring private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing/privately-reporting-a-security-vulnerability)

---

[⬅ السابق: CODE_OF_CONDUCT.md](41-code-of-conduct.md) · [الفهرس](README.md) · [التالي: FUNDING.yml ➡](43-funding-file.md)
