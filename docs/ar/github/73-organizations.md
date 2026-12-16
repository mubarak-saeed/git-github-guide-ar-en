# الدرس 73: Organizations

[English version](../../en/github/73-organizations.md)

## ما هو؟

المنظمة (Organization) حساب مشترك يملك Repositories وTeams وإعدادات لمجموعة — شركة أو مدرسة أو مشروع مفتوح المصدر. بخلاف الحساب الشخصي، لها **مالكون (Owners)** يديرونها، و**أعضاء (Members)** يتعاونون، واختياريًا **مديرو فوترة (Billing Managers)**. تعود ملكية Repositories إلى المنظمة، لذا تبقى بعد رحيل الأفراد.

## لماذا تحتاجه؟

- إبقاء كود الشركة أو المجتمع تحت ملكية مشتركة قابلة للنقل.
- تطبيق مجموعة سياسات واحدة — صلاحيات أساسية وإعدادات أمان وفوترة — على Repositories كثيرة.
- استخدام Teams وAudit Logs وميزات SSO التي لا تملكها الحسابات الشخصية.

## مثال عملي خطوة خطوة (Practical Example)

1. أنشئ المنظمة واختر خطتها؛ يصبح الاسم جزءًا من رابط كل Repository، فاختره بعناية.
2. أضف مالكين اثنين على الأقل حتى لا تُقفل المنظمة على شخص واحد أبدًا.
3. عيّن **الصلاحية الأساسية (Base Permission)** للأعضاء — `Read` خيار آمن افتراضيًا — وامنح المزيد عبر Teams.
4. أنشئ Repository أو انقله إلى المنظمة.
5. راجع امتيازات الأعضاء: من يستطيع إنشاء Repositories أو عمل Fork للخاصة أو تغيير الرؤية (Visibility).

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `github.com/organizations/new` ← الاسم وبريد التواصل ← دعوة الأعضاء. بعد ذلك: `Organization → Settings → Member privileges` للصلاحيات الأساسية، و`Organization → People` لإدارة المالكين والأعضاء.

## جرّبه على GitHub (Try it on GitHub)

ابدأ من [github.com/organizations/new](https://github.com/organizations/new). لمنظمة موجودة، استبدل `OWNER` في `https://github.com/orgs/OWNER/repositories` و`https://github.com/organizations/OWNER/settings/profile`.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| إبقاء كود الشركة في حساب شخصي | عندما يرحل ذلك الشخص، تصبح الملكية والوصول موضوع تفاوض. استخدم منظمة من البداية. |
| مالك واحد فقط | إذا فُقد ذلك الحساب، فُقدت السيطرة. أبقِ مالكين اثنين على الأقل دائمًا. |
| تعيين الصلاحية الأساسية Write أو Admin | الجميع يحصل على ذلك الوصول إلى كل Repository. ابدأ بـRead وأضف Teams. |

## تمرين (Exercise)

ارسم منظمة لفريق صغير: اسرد مالكيها وصلاحيتها الأساسية وثلاثة Repositories. إن استطعت، أنشئ منظمة اختبارية مجانية وعيّن صلاحيتها الأساسية Read.

## المصادر الرسمية (Official References)

- [GitHub Docs: About organizations](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations)
- [GitHub Docs: Creating a new organization from scratch](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/creating-a-new-organization-from-scratch)
- [GitHub Docs: Setting base permissions for an organization](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/setting-base-permissions-for-an-organization)

---

[⬅ السابق: Models & MCP](72-models-and-mcp.md) · [الفهرس](README.md) · [التالي: Teams ➡](74-teams.md)
