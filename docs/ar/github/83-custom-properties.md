# الدرس 83: Custom Properties

[English version](../../en/github/83-custom-properties.md)

## ما هو؟

الخصائص المخصصة (Custom Properties) حقول بيانات وصفية منظمة (Structured Metadata) تعرّفها منظمة لـRepositories — مثل `environment` (production/staging) أو `data-sensitivity` أو `team-owner`. لكل خاصية نوع (نص أو اختيار واحد Single Select أو اختيار متعدد Multi Select أو True/False)، ويمكن أن تكون مطلوبة بقيمة افتراضية، ويمكن البحث بها واستخدامها لاستهداف Rulesets، فتتبع السياسة البيانات الوصفية بدل أسماء Repositories.

## لماذا تحتاجه؟

- تصنيف مئات Repositories باتساق.
- تطبيق Rulesets على Repositories التي تحتاجها بالضبط، مثل كل الإنتاجية منها.
- البحث والتقارير بالمعنى التجاري، لا باتفاقيات التسمية.

## مثال عملي خطوة خطوة (Practical Example)

1. في إعدادات المنظمة، افتح **Custom properties** وأنشئ خاصية، مثل `environment` كاختيار واحد (Single Select) بقيمتي `production` و`staging`.
2. قرّر ما إذا كانت مطلوبة، وقيمتها الافتراضية، وما إذا كان Admins لـRepository يستطيعون تغيير القيم.
3. عيّن القيم على بضعة Repositories وتأكد أنها تظهر في إعدادات كل Repository.
4. ابحث في Repositories المنظمة باستخدام الخاصية للتحقق من التصنيف.
5. أنشئ Organization Ruleset مستهدفًا بـ`environment = production` واختبره في وضع Evaluate.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Organization → Settings → Custom properties → New property`، ثم تعيين القيم لكل Repository. صياغة البحث في قائمة Repositories:

```text
prop:environment=production
```

## جرّبه على GitHub (Try it on GitHub)

لمنظمتك، ابدأ من `https://github.com/organizations/OWNER/settings/profile` وافتح **Custom properties** في الشريط الجانبي. القيم على Repository مرئية في إعداداته، مثل [إعدادات هذا Repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings) إذا عرّف مالكه خصائص.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| خصائص نص حر لكل شيء | الأخطاء الإملائية تنشئ فئات صامتة. فضّل اختيارًا واحدًا أو متعددًا بخيارات ثابتة. |
| جعل خاصية مطلوبة دون قيمة افتراضية معقولة | Repositories الجديدة تُمنع أو تُصنّف خطأ. اختر القيم الافتراضية بوعي. |
| وضع بيانات حساسة في القيم | الرؤية تتبع Repository؛ في Repositories العامة، يستطيع أي شخص قراءة القيم. |

## تمرين (Exercise)

صمّم ثلاث خصائص مخصصة لمنظمة (الاسم والنوع والقيم المسموحة ومطلوبة أم لا) واكتب استعلام البحث الذي يعثر على Repositories الإنتاجية التي تتعامل مع بيانات حساسة.

## المصادر الرسمية (Official References)

- [GitHub Docs: Managing custom properties for repositories in your organization](https://docs.github.com/en/organizations/managing-organization-settings/managing-custom-properties-for-repositories-in-your-organization)
- [GitHub Docs: Custom properties (enterprise)](https://docs.github.com/en/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-organizations-in-your-enterprise/custom-properties)

---

[⬅ السابق: IP Allow List](82-ip-allow-list.md) · [الفهرس](README.md) · [التالي: Enterprise Managed Users ➡](84-enterprise-managed-users.md)
