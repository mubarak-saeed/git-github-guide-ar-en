# الدرس 80: Audit Log

[English version](../../en/github/80-audit-log.md)

## ما هو؟

سجل التدقيق (Audit Log) يسجّل الإجراءات ذات الصلة بالأمان في منظمة أو مؤسسة (Enterprise): دعوات الأعضاء، وتغييرات الصلاحيات، وإنشاء Repository أو حذفه، وتثبيتات التطبيقات، وتغييرات الإعدادات — من فعلها ومتى ومن أين. حسابك الشخصي له **سجل أمان (Security Log)** أصغر لتسجيلات الدخول ونشاط Tokens. تستطيع المؤسسات أيضًا بث أحداث التدقيق إلى أنظمة خارجية للاحتفاظ طويل المدى والتنبيه.

## لماذا تحتاجه؟

- التحقيق في الحوادث بالحقائق بدل الذاكرة.
- إثبات من غيّر الوصول ومتى، للامتثال (Compliance).
- رصد التغييرات الخطرة، مثل مالك جديد أو قاعدة حماية معطّلة.

## مثال عملي خطوة خطوة (Practical Example)

1. بصفتك مالك منظمة، افتح **Settings → Audit log**.
2. صفِّ حسب الفاعل (Actor) أو الإجراء أو التاريخ لتضييق الأحداث.
3. افتح حدثًا لرؤية تفاصيله، بما فيها Repository أو العضو المستهدف.
4. صدّر النتائج عند حاجتك لمشاركتها أو أرشفتها؛ تحقق من نافذة الاحتفاظ في الوثائق، لأن السجل القابل للبحث محدود.
5. لمؤسسة، عدّ بث Audit Log إلى منصة التسجيل لديك حتى تعيش السجلات أطول من النافذة المدمجة.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Organization → Settings → Audit log`، مع مرشحات مثل `actor:USERNAME` أو `action:repo.destroy`. الحساب الشخصي: `Settings → Security log`.

## جرّبه على GitHub (Try it on GitHub)

سجل أمانك الخاص في [github.com/settings/security-log](https://github.com/settings/security-log). لمنظمة، استبدل `OWNER` في `https://github.com/organizations/OWNER/settings/audit-log`.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| البحث في السجل الخاطئ | أحداث Repository وAudit Log المنظمة وAudit Log المؤسسة وسجل الأمان الشخصي أماكن مختلفة. |
| افتراض احتفاظ لا نهائي | السجل القابل للبحث محدود. ابثث أو صدّر إذا احتاج الامتثال سنوات من السجلات. |
| قراءته بعد حادث فقط | راجع الإجراءات الحساسة بانتظام، أو نبّه عليها عبر البث (Streaming). |

## تمرين (Exercise)

افتح سجل أمانك الشخصي وحدّد أحدث تسجيل دخول وأي أحداث Token أو مفاتيح. ثم اسرد ثلاثة إجراءات منظمة تريد تنبيهًا لها.

## المصادر الرسمية (Official References)

- [GitHub Docs: Reviewing the audit log for your organization](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization)
- [GitHub Docs: About your security log](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/reviewing-your-security-log)

---

[⬅ السابق: Auto-merge](79-auto-merge.md) · [الفهرس](README.md) · [التالي: SSO / SAML / OIDC ➡](81-sso-saml-and-oidc.md)
