# الدرس 84: Enterprise Managed Users

[English version](../../en/github/84-enterprise-managed-users.md)

## ما هو؟

المستخدمون المدارة مؤسسيًا (Enterprise Managed Users — EMU) نموذج مؤسسي تجهّز فيه الشركة حسابات GitHub نفسها وتتحكم فيها عبر مزوّد الهوية (IdP)، باستخدام SCIM للتجهيز (Provisioning) وSAML أو OIDC لتسجيل الدخول. الحسابات المدارة تستطيع العمل داخل المؤسسة فقط: لا تستطيع إنشاء محتوى عام أو التعاون مع Repositories خارجية، وأسماء مستخدميها تحمل لاحقة المؤسسة. هو قرار يُتخذ عند إنشاء المؤسسة؛ نقل مؤسسة موجودة إلى EMU يعني الترحيل إلى حساب مؤسسة جديد.

## لماذا تحتاجه؟

- تحكم كامل بدورة الحياة: الحسابات تظهر وتختفي مع تغييرات IdP.
- منع التسريبات العامة العرضية من حسابات الشركة.
- قصة هوية واحدة للمدققين: حسابات الشركة، قواعد الشركة.

## مثال عملي خطوة خطوة (Practical Example)

1. قرّر مبكرًا: قارن EMU بمؤسسة تستخدم حسابات شخصية مع SSO، خاصة إذا ساهم المطورون في مفتوح المصدر.
2. اختر IdP مدعومًا وعدّ تطبيقًا واحدًا لكل من المصادقة (SAML/OIDC) والتجهيز (SCIM).
3. جهّز مجموعة تجريبية وتحقق من أسماء المستخدمين ومزامنة الفرق من مجموعات IdP والوصول إلى Repositories.
4. درّب المطورين أن الحسابات المدارة لا تستطيع عمل Fork أو المساهمة خارجيًا؛ عمل مفتوح المصدر يحتاج حسابًا شخصيًا منفصلًا.
5. انشر منظمة منظمة، مراقبًا Audit Logs لأخطاء التجهيز.

## أوامر / خطوات الواجهة (Commands / UI Steps)

لا يوجد مفتاح لكل Repository؛ يُعدّ EMU عند إنشاء المؤسسة وفي IdP:

```text
IdP (SCIM)  → creates/updates/disables managed user accounts
IdP (SAML/OIDC) → sign-in for those accounts
Managed user → private/internal enterprise repositories only
```

## جرّبه على GitHub (Try it on GitHub)

EMU ميزة مؤسسات، لذا لا شيء لفتحه في هذا Repository. قارن النماذج في الدليل الرسمي المرتبط أدناه، ولاحظ قائمة القيود قبل التوصية به.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| اختيار EMU ثم الحاجة إلى تعاون عام | الحسابات المدارة لا تستطيع المساهمة خارج المؤسسة. سيحتاج المطورون حسابات شخصية منفصلة لمفتوح المصدر. |
| افتراض إمكان تشغيله لاحقًا | اعتماد EMU لمؤسسة موجودة يتطلب الترحيل إلى حساب مؤسسة جديد. قرّر قبل البناء. |
| نظافة IdP ضعيفة | IdP يصبح مصدر الحقيقة للوصول؛ المجموعات القديمة فيه تصبح وصولًا قديمًا على GitHub. |

## تمرين (Exercise)

اكتب مقارنة قصيرة لشركة من 200 شخص: EMU مقابل حسابات شخصية مع SSO مفروض، تغطي مساهمة مفتوح المصدر وإنهاء الخدمة (Offboarding) وجهد الترحيل. اختم بتوصية.

## المصادر الرسمية (Official References)

- [GitHub Docs: About Enterprise Managed Users](https://docs.github.com/en/enterprise-cloud@latest/admin/concepts/identity-and-access-management/enterprise-managed-users)
- [GitHub Docs: Choosing an enterprise type for GitHub Enterprise Cloud](https://docs.github.com/en/enterprise-cloud@latest/admin/concepts/enterprise-fundamentals/choose-an-enterprise-type)
- [GitHub Docs: Abilities and restrictions of managed user accounts](https://docs.github.com/en/enterprise-cloud@latest/admin/managing-iam/understanding-iam-for-enterprises/abilities-and-restrictions-of-managed-user-accounts)

---

[⬅ السابق: Custom Properties](83-custom-properties.md) · [الفهرس](README.md) · [التالي: GitHub Classroom ➡](85-github-classroom.md)
