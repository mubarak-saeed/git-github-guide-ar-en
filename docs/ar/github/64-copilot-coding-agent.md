# الدرس 64: Copilot Coding Agent

[English version](../../en/github/64-copilot-coding-agent.md)

## ما هو؟

وكيل Copilot البرمجي (Copilot coding agent) (Copilot في السحابة) يعمل على المهام باستقلالية: أسند إليه Issue أو صِف عملًا في مطالبة (Prompt)، فينشئ Branch، ويكتب كودًا في بيئة سحابية، ويشغّل الفحوصات، ويفتح Pull Request لمراجعتك.

## لماذا تحتاجه؟

- يتولى مهام محددة النطاق جيدًا — إصلاح أخطاء، اختبارات، ميزات صغيرة — بينما تعمل أنت على شيء آخر.
- يصل العمل كـPull Request عادي، فتسري بوابات المراجعة وCI الموجودة عندك.
- تستطيع التكرار بالتعليق بـ`@copilot` على الـPull Request.

## مثال عملي خطوة خطوة (Practical Example)

1. اكتب Issue واضحًا: الهدف، ومعايير القبول (Acceptance criteria)، وإشارات إلى الملفات ذات الصلة. الـIssues الغامضة تنتج Pull Requests غامضة.
2. في **Assignees** في الـIssue، اختر **Copilot**، وأضف تعليمات اختيارية، وأسنده. أو ابدأ من مطالبة في github.com/copilot واختر الـRepository.
3. تابع سجل الجلسة أثناء عمله؛ وعندما ينتهي، يفتح Pull Request ويطلب مراجعتك.
4. راجع الفرق ونتائج CI كما تراجع عمل أي مساهم. اطلب تغييرات بتعليق `@copilot`، أو ادفع إصلاحاتك بنفسك، ثم وافق وادمج عندما ترضى.

## أوامر / خطوات الواجهة (Commands / UI Steps)

1. الـIssue ← **Assignees** ← **Copilot** ← مطالبة اختيارية ← **Assign**.
2. راقب الجلسة من الـIssue أو الـPull Request؛ ووجّه بتعليقات متابعة على الـPull Request.
3. راجع الـPull Request الناتج، واطلب تغييرات عبر `@copilot`، ولا تدمج إلا بعد مراجعة بشرية.

ملاحظة: يقرأ Copilot الـIssue كما كان وقت الإسناد، فضع معلومات المتابعة على الـPull Request، لا في تعليقات Issue لاحقة. التوفر يعتمد على خطة Copilot عندك وإعدادات المنظمة.

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح Issues في Repository هذا الدليل لترى أين سيُسند Copilot](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| إسناد مهمة ضخمة غامضة | قسّم العمل إلى Issues صغيرة بمعايير قبول؛ الوكيل يعمل أفضل بنطاق محدود. |
| دمج الـPull Request الخاص به دون مراجعة | عامله كمساهم خارجي: اقرأ الفرق، وتحقق من CI، واختبر. |
| إضافة متطلبات في تعليقات Issue بعد الإسناد | قد لا يراها. علّق على الـPull Request بدلًا من ذلك. |
| منحه أسرارًا لا يحتاجها | يجب أن تملك بيئة الوكيل فقط الوصول الذي تتطلبه المهمة. |

## تمرين (Exercise)

1. اكتب Issue صغيرًا محدد النطاق جيدًا بمعايير قبول في Repository اختباري.
2. أسنده إلى Copilot إن سمحت خطتك، أو حاكِ سير العمل بقراءة جلسة مثال عام.
3. راجع الـPull Request الناتج واترك طلب تغيير واحدًا محددًا.

## المصادر الرسمية (Official References)

- [Kick off a task with Copilot agents on GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/kick-off-a-task)
- [Get started with Copilot agents on GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/overview)
- [Using Copilot in the cloud on GitHub](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github)

---

[⬅ السابق: Copilot Code Review](63-copilot-code-review.md) · [الفهرس](README.md) · [التالي: Insights ➡](65-insights.md)
