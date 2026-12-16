# الدرس 55: Security Advisories

[English version](../../en/github/55-security-advisories.md)

## ما هو؟

إعلان أمان الـRepository (Repository security advisory) هو مساحة عمل خاصة يجهّز فيها المشرفون إصلاحًا وإفصاحًا عن ثغرة، ثم ينشرونه ليعرف المستخدمون أي النسخ متأثرة وأي إصدار يصلحها. والإعلانات المنشورة يمكنها الحصول على معرّف CVE وتغذية قاعدة بيانات إعلانات GitHub (GitHub Advisory Database).

## لماذا تحتاجه؟

- ينسّق الإصلاح والإصدار المصحّح والإعلان العام.
- يستخدم Dependabot بيانات الإعلانات لتنبيه المستخدمين التابعين تلقائيًا.
- الـFork الخاص المؤقت يتيح للمتعاونين تطوير الإصلاح دون كشفه.

## مثال عملي خطوة خطوة (Practical Example)

1. اذهب إلى **Security → Advisories → New draft security advisory** (أو ابدأ من بلاغ ثغرة خاص).
2. املأ الملخص والنسخ المتأثرة والنسخ المصحّحة والخطورة والوصف.
3. أنشئ اختياريًا Fork خاصًا مؤقتًا لتطوير الإصلاح واختباره مع المتعاونين.
4. انشر الإعلان مع الإصدار المصحّح، واطلب معرّف CVE إن كان مناسبًا.

## أوامر / خطوات الواجهة (Commands / UI Steps)

1. الـRepository ← **Security → Advisories** ← **New draft security advisory**.
2. صِف الأثر والنسخ المتأثرة والمصحّحة والحلول البديلة (Workarounds).
3. طوّر الإصلاح (اختياريًا في الـFork الخاص المؤقت)، وأصدره، ثم **Publish advisory**.

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح إعلانات Repository هذا الدليل](https://github.com/mubarak-saeed/git-github-guide-ar-en/security/advisories)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| نشر الإعلان قبل توفر إصلاح | يعلم المستخدمون بالعيب دون طريق ترقية. نسّق الإعلان والإصدار المصحّح. |
| نطاقات نسخ متأثرة غامضة | اذكر النسخ المتأثرة والمصحّحة بالضبط حتى يستطيع Dependabot والمستخدمون التصرف بشكل صحيح. |
| نسيان المستخدمين التابعين | الإعلان الواضح هو ما يطلق التنبيهات في المشاريع المعتمدة؛ اكتبه من أجلهم. |

## تمرين (Exercise)

1. افتح صفحة الإعلانات في Repository تملكه.
2. أنشئ مسودة إعلان لمشكلة خيالية واملأ كل حقل، ثم احذف المسودة.
3. اعثر على إعلان منشور واحد في قاعدة بيانات إعلانات GitHub ولاحظ بنيته.

## المصادر الرسمية (Official References)

- [About repository security advisories](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/about-repository-security-advisories)
- [Creating a repository security advisory](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/creating-a-repository-security-advisory)
- [About the GitHub Advisory Database](https://docs.github.com/en/code-security/security-advisories/global-security-advisory-database/about-the-github-advisory-database)

---

[⬅ السابق: Private Vulnerability Reporting](54-private-vulnerability-reporting.md) · [الفهرس](README.md) · [التالي: Fine-grained Tokens ➡](56-fine-grained-tokens.md)
