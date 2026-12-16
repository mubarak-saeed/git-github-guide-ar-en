# الدرس 81: SSO / SAML / OIDC

[English version](../../en/github/81-sso-saml-and-oidc.md)

## ما هو؟

تسجيل الدخول الأحادي (Single Sign-On — SSO) يتيح للناس المصادقة إلى GitHub عبر مزوّد الهوية (Identity Provider — IdP) لديك، مثل Microsoft Entra ID أو Okta أو Google Workspace. تستطيع المنظمات طلب **SAML** SSO؛ وتستطيع المؤسسات (Enterprises) استخدام SAML أو **OIDC**. ما زال لدى الأعضاء حسابات GitHub، لكن الوصول إلى المنظمة أو المؤسسة يتطلب جلسة IdP نشطة، لذا تعطيل شخص في IdP يقطع وصوله. تجهيز الحسابات والفرق (Provisioning) مهمة منفصلة، يتولاها SCIM حيث يتوفر.

## لماذا تحتاجه؟

- تسجيل دخول واحد ومكان واحد لتعطيل الوصول عند رحيل شخص.
- فرض سياسات MFA والوصول المشروط (Conditional Access) لشركتك.
- تلبية متطلبات أمان المؤسسات والامتثال.

## مثال عملي خطوة خطوة (Practical Example)

1. اختر IdP وأنشئ تطبيق GitHub فيه، مع تبادل البيانات الوصفية (Metadata) أو نقاط النهاية التي يطلبها GitHub.
2. في إعدادات أمان المنظمة أو المؤسسة، عدّ SAML (أو OIDC للمؤسسة) واختبر بحسابك أولًا.
3. حمّل رموز الاسترداد (Recovery Codes) وخزّنها في مكان آمن — هي طريق عودتك إذا تعطل IdP.
4. اطلب فرض SSO فقط بعد نجاح المالكين في تسجيل الدخول عبر IdP.
5. ذكّر الأعضاء بتفويض Personal Access Tokens ومفاتيح SSH لـSSO، وإلا سيفشل وصول API وGit.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Organization → Settings → Authentication security → SAML single sign-on` (المؤسسة: `Enterprise → Settings → Authentication security`). مصطلحات أساسية:

```text
IdP        your identity provider (Entra ID, Okta, ...)
SAML/OIDC  the protocol GitHub and the IdP use to exchange sign-in
SCIM       separate protocol that provisions users and teams
Enforce    members must have an IdP session to reach the organization
```

## جرّبه على GitHub (Try it on GitHub)

لمنظمتك، استبدل `OWNER` في `https://github.com/organizations/OWNER/settings/security`. التوفر يعتمد على الخطة: SAML للمنظمات وSAML/OIDC للمؤسسات ميزتا خطط مدفوعة — تأكد من الصفحات الرسمية أدناه.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| فرض SSO قبل الاختبار | IdP معدّ خطأ قد يقفل كل مالك خارجًا. اختبر أولًا، واحتفظ برموز الاسترداد، ثم افرض. |
| نسيان تفويض Tokens والمفاتيح | تسجيل دخول الويب يعمل بينما تفشل استدعاءات API حتى يُفوّض كل Token أو مفتاح لـSSO. |
| الخلط بين SSO والتجهيز (Provisioning) | SSO يصادق؛ لا ينشئ حسابات أو فرقًا. ذلك دور SCIM. |

## تمرين (Exercise)

اكتب قائمة إطلاق لتمكين SAML SSO على منظمة من 20 شخصًا، تشمل الاختبار ورموز الاسترداد وتوقيت الفرض وما يجب على الأعضاء فعله بـTokens.

## المصادر الرسمية (Official References)

- [GitHub Docs: About SAML single sign-on for organizations](https://docs.github.com/en/organizations/managing-saml-single-sign-on-for-your-organization/about-saml-single-sign-on-for-organizations)
- [GitHub Docs: About SAML for enterprise IAM](https://docs.github.com/en/enterprise-cloud@latest/admin/identity-and-access-management/using-saml-for-enterprise-iam/about-saml-for-enterprise-iam)
- [GitHub Docs: About OIDC for enterprise IAM](https://docs.github.com/en/enterprise-cloud@latest/admin/identity-and-access-management/using-oidc-for-enterprise-iam/about-oidc-for-enterprise-iam)

---

[⬅ السابق: Audit Log](80-audit-log.md) · [الفهرس](README.md) · [التالي: IP Allow List ➡](82-ip-allow-list.md)
