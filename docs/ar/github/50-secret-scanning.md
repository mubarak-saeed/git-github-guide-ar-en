# الدرس 50: Secret Scanning

[English version](../../en/github/50-secret-scanning.md)

## ما هو؟

فحص الأسرار (Secret scanning) يبحث في الـRepository عندك — بما فيه تاريخه — عن أنماط معروفة لبيانات اعتماد (Credentials) مسرّبة مثل مفاتيح API وTokens، ويرفع تنبيهًا عندما يعثر على واحد.

## لماذا تحتاجه؟

- السر المسرّب في Repository عام يمكن العثور عليه واستغلاله خلال دقائق.
- تخبرك التنبيهات بالضبط أي سر، وفي أي ملف وCommit، حتى تتصرف بسرعة.
- وهو يكمّل حماية الدفع (Push protection) (الدرس التالي)، التي تحاول إيقاف الأسرار قبل وصولها.

## مثال عملي خطوة خطوة (Practical Example)

1. في الـRepository عندك، اذهب إلى **Settings → Code security** وفعّل **Secret scanning** (التوفر يعتمد على الظهور والخطة؛ وهو مجاني للـRepositories العامة).
2. عندما يظهر تنبيه تحت **Security → Secret scanning**، عامل السر على أنه مخترق: **ألغِه أو بدّله أولًا** لدى المزوّد.
3. ثم أزله من الكود، وإن لزم من التاريخ؛ وانقل البديل إلى متغيرات بيئة (Environment variables) أو مدير أسرار (Secrets manager).
4. أغلق التنبيه بسبب دقيق: أُلغي، أو إيجابي كاذب (False positive)، أو مستخدم في الاختبارات، أو لن يُصلح.

## أوامر / خطوات الواجهة (Commands / UI Steps)

1. إعدادات الـRepository **Settings → Code security** ← فعّل **Secret scanning**.
2. **Security → Secret scanning** ← افتح تنبيهًا لترى نوع السر وموقعه.
3. ألغِ بيانات الاعتماد أو بدّلها، ونظّف الكود، ثم أغلق التنبيه مع ذكر السبب.

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح تبويب Security في Repository هذا الدليل للعثور على فحص الأسرار](https://github.com/mubarak-saeed/git-github-guide-ar-en/security)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| حذف السطر والظن أنك آمن | يبقى السر في التاريخ وقد يكون نُسخ أصلًا. ألغِه أو بدّله أولًا. |
| إغلاق التنبيهات كإيجابيات كاذبة لتصفية القائمة | أغلق فقط بسبب صادق؛ فالسر الحقيقي المغلق خطأً يبقى قابلًا للاستغلال. |
| عمل Commit للسر الجديد في ملف إعدادات | استخدم متغيرات البيئة أو أسرار GitHub Actions، وأبقِ القيم الحقيقية خارج الـRepository. |

## تمرين (Exercise)

1. تحقق إن كان فحص الأسرار مفعّلًا في Repository تملكه.
2. اقرأ تنبيهًا واحدًا (أو الحالة الفارغة) ولاحظ أسباب الإغلاق.
3. دقّق مشروعك بحثًا عن بيانات اعتماد مكتوبة مباشرة في الكود (Hard-coded).

## المصادر الرسمية (Official References)

- [About secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning)
- [Enabling secret scanning for your repository](https://docs.github.com/en/code-security/secret-scanning/enabling-secret-scanning-features/enabling-secret-scanning-for-your-repository)
- [Managing alerts from secret scanning](https://docs.github.com/en/code-security/secret-scanning/managing-alerts-from-secret-scanning/managing-alerts-from-secret-scanning)

---

[⬅ السابق: Security Tab](49-security-tab.md) · [الفهرس](README.md) · [التالي: Push Protection ➡](51-push-protection.md)
