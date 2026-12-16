# الدرس 49: Security Tab

[English version](../../en/github/49-security-tab.md)

## ما هو؟

تبويب الأمان (Security tab) هو موطن ميزات الأمان في الـRepository: سياسة الأمان (Security policy)، وتنبيهات Dependabot، وتنبيهات فحص الكود (Code scanning) وفحص الأسرار (Secret scanning)، وإعلانات الأمان (Security advisories)، وخيارات الإبلاغ. وما يظهر يعتمد على الـRepository والخطة.

## لماذا تحتاجه؟

- يركّز الثغرات (Vulnerabilities) والتنبيهات بدل تشتيتها عبر الإعدادات.
- يستطيع المشرفون فرز المشكلات وإصلاحها من مكان واحد.
- يستطيع الزوار معرفة كيفية الإبلاغ عن ثغرة بمسؤولية.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح Repository تشرف عليه واضغط **Security**.
2. راجع النظرة العامة: أي الميزات مفعّلة، وأي تنبيهات مفتوحة حسب الخطورة.
3. أضف سياسة `SECURITY.md` إن لم توجد، حتى يعرف المبلّغون العملية (انظر الدرس 42).
4. فعّل الميزات التي تحتاجها — مثل تنبيهات Dependabot وفحص الأسرار — من النظرة العامة أو **Settings → Code security**.

## أوامر / خطوات الواجهة (Commands / UI Steps)

1. الـRepository ← **Security** ← راجع النظرة العامة والتنبيهات المفتوحة.
2. **Security → Policy** لعرض سياسة الأمان أو إنشائها.
3. إعدادات الـRepository **Settings → Code security** لتفعيل الميزات أو تعطيلها.

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح تبويب Security في Repository هذا الدليل](https://github.com/mubarak-saeed/git-github-guide-ar-en/security)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| تجاهل التبويب حتى وقوع حادث | تحقق من التنبيهات المفتوحة بانتظام؛ إصلاحات كثيرة على بُعد تحديث Dependency واحد. |
| افتراض أن كل ميزة مفعّلة افتراضيًا | التوفر يختلف حسب الظهور والخطة. تحقق من حالة كل ميزة في النظرة العامة. |
| نشر تفاصيل ثغرة في Issue عام | استخدم الإبلاغ الخاص أو إعلانات الأمان بدلًا من ذلك (الدرسان 54–55). |

## تمرين (Exercise)

1. افتح تبويب Security في Repository تملكه.
2. اذكر أي الميزات مفعّلة وأيها غير مفعّلة.
3. فعّل ميزة واحدة مفقودة تناسب مشروعك.

## المصادر الرسمية (Official References)

- [GitHub security features](https://docs.github.com/en/code-security/getting-started/github-security-features)
- [About the security overview](https://docs.github.com/en/code-security/security-overview/about-security-overview)
- [Enabling security features](https://docs.github.com/en/code-security/getting-started/enabling-security-features)

---

[⬅ السابق: Contribution Graph](48-contribution-graph.md) · [الفهرس](README.md) · [التالي: Secret Scanning ➡](50-secret-scanning.md)
