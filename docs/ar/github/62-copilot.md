# الدرس 62: Copilot

[English version](../../en/github/62-copilot.md)

## ما هو؟

**GitHub Copilot** مساعد ذكاء اصطناعي مدمج في GitHub والمحررات الشائعة. يقترح إكمالات كود أثناء كتابتك، ويجيب عن أسئلة في المحادثة عن قاعدة كودك، و— في أوضاع الوكيل (Agent modes) — يستطيع تنفيذ مهام متعددة الخطوات (الدرسان 63–64).

## لماذا تحتاجه؟

- يسرّع الكود النمطي (Boilerplate) والاختبارات وواجهات API غير المألوفة.
- تستطيع المحادثة شرح الكود والمساعدة في تخطيط التغييرات في السياق.
- تستطيع التعليمات المخصصة تعليمه اصطلاحات مشروعك.

## مثال عملي خطوة خطوة (Practical Example)

1. تحقق من خطتك وفعّل Copilot في محررك (مثل إضافة Copilot في VS Code) أو افتح محادثة Copilot في GitHub.
2. ابدأ كتابة دالة واقبل الاقتراحات أو ارفضها أو تنقّل بينها؛ اكتب تعليقًا واضحًا أولًا لتوجيهها.
3. اسأل المحادثة سؤالًا عن الملف المفتوح، مثل كيفية معالجة دالة للأخطاء، وتحقق من الجواب مقابل الكود.
4. أضف `.github/muse-instructions.md` باصطلاحات مشروعك حتى تناسب الردود قاعدة كودك.

## أوامر / خطوات الواجهة (Commands / UI Steps)

1. المحرر: ثبّت إضافة Copilot وسجّل الدخول بحساب GitHub عندك.
2. اكتب كودًا أو تعليقًا وصفيًا؛ اضغط Tab لقبول اقتراح، وEsc لرفضه.
3. افتح محادثة Copilot واسأل عن كود محدد أو الـRepository.
4. راجع كل اقتراح قبل عمل Commit — أنت مالك الكود الذي تشحنه.

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح Copilot في GitHub](https://github.com/copilot)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| قبول الاقتراحات دون قراءتها | يستطيع Copilot أن يخطئ بثقة. راجع واختبر وافهم الكود قبل دمجه. |
| لصق أسرار أو بيانات خاصة في المحادثة | عامل المطالبات (Prompts) كبيانات تغادر جهازك؛ واتبع سياسة منظمتك. |
| توقّع معرفته اصطلاحاتك الخاصة | وفّر السياق: افتح الملفات ذات الصلة وأضف تعليمات مخصصة إلى الـRepository. |

## تمرين (Exercise)

1. فعّل Copilot في محررك أو افتحه في GitHub.
2. ولّد دالة صغيرة من تعليق، ثم اكتب اختبارًا لها بنفسك.
3. اطلب من المحادثة شرح ملف في هذا الدليل وتحقق من ادعاء واحد.

## المصادر الرسمية (Official References)

- [What is GitHub Copilot?](https://docs.github.com/en/copilot/get-started/what-is-github-copilot)
- [Copilot quickstart](https://docs.github.com/en/copilot/get-started/quickstart)
- [Copilot plans](https://docs.github.com/en/copilot/get-started/plans)

---

[⬅ السابق: Dev Containers](61-dev-containers.md) · [الفهرس](README.md) · [التالي: Copilot Code Review ➡](63-copilot-code-review.md)
