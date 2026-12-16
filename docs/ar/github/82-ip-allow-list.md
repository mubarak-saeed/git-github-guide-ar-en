# الدرس 82: IP Allow List

[English version](../../en/github/82-ip-allow-list.md)

## ما هو؟

قائمة عناوين IP المسموحة (IP Allow List) تقيّد الوصول إلى منظمة أو مؤسسة بعناوين IP أو نطاقات CIDR معتمدة — شبكة مكتبك أو نقاط خروج VPN. الطلبات من عناوين أخرى تُرفض لواجهة الويب وAPI وعمليات Git. هي ضابط على مستوى الشبكة يكمّل SSO وMFA؛ ولا يحل محلهما.

## لماذا تحتاجه؟

- ضمان أن كود الشركة لا يمكن الوصول إليه إلا من شبكات مدارة.
- تلبية قواعد الامتثال حول الأماكن التي يمكن الوصول إلى البيانات منها.
- تقليل قيمة كلمة مرور أو Token مسروق يُستخدم من مكان آخر.

## مثال عملي خطوة خطوة (Practical Example)

1. اجمع نطاقات IP العامة الدقيقة لمكاتبك وبوابات VPN؛ وتأكد ما إذا كانت ثابتة.
2. أضف النطاقات في إعدادات أمان المنظمة أو المؤسسة، مع وصف لكل منها.
3. اختبر من شبكة مسموحة ومن خارجها قبل الفرض.
4. قرّر كيفية معاملة GitHub-Hosted Actions Runners وGitHub Apps المثبتة، لأنها لا تأتي من شبكتك.
5. وثّق من يحدّث القائمة عند تغيّر عناوين IP المكتب، وأبقِ مالكًا قادرًا على الوصول إلى GitHub لإصلاح الأخطاء.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Organization → Settings → Authentication security → IP allow list → Add IP address`. الإدخالات تستخدم ترميز CIDR:

```text
203.0.113.10/32    a single address
198.51.100.0/24    a range of 256 addresses
```

(هذه نطاقات أمثلة للتوثيق — استبدلها بنطاقاتك الحقيقية.)

## جرّبه على GitHub (Try it on GitHub)

لمنظمتك، استبدل `OWNER` في `https://github.com/organizations/OWNER/settings/security` وابحث عن قسم IP Allow List. هذه ميزة خطة مدفوعة؛ تحقق من الصفحة الرسمية لخطتك.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| الفرض قبل إضافة عنوانك الحالي | قد تقفل نفسك خارجًا. أضف النطاقات وتحقق منها أولًا، ويفضل مع مالك ثانٍ على شبكة أخرى. |
| عناوين IP منزلية ديناميكية | العناوين السكنية تتغير. وجّه الناس عبر VPN بمخارج مستقرة بدل إدراج المنازل. |
| نسيان الأتمتة | CI Runners وWebhooks والتطبيقات تنشأ خارج نطاقاتك؛ خطط لوصولها صراحة. |

## تمرين (Exercise)

صغ قائمة سماح لشركة بمكتب واحد (`/24`) وبوابة VPN (`/32`). لاحظ ما يتعطل لمطوّر يعمل من المنزل وكيف ستعالجه.

## المصادر الرسمية (Official References)

- [GitHub Docs: Managing allowed IP addresses for your organization](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-allowed-ip-addresses-for-your-organization)
- [GitHub Docs: Managing allowed IP addresses for your enterprise](https://docs.github.com/en/enterprise-cloud@latest/admin/configuring-settings/configuring-security-settings-for-your-enterprise/managing-allowed-ip-addresses-for-your-enterprise)

---

[⬅ السابق: SSO / SAML / OIDC](81-sso-saml-and-oidc.md) · [الفهرس](README.md) · [التالي: Custom Properties ➡](83-custom-properties.md)
