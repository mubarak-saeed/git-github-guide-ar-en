# الدرس 63: Copilot Code Review

[English version](../../en/github/63-copilot-code-review.md)

## ما هو؟

مراجعة Copilot للكود (Copilot code review) تراجع Pull Request كزميل فريق: تقرأ الفرق (Diff)، وتترك تعليقات، وتقترح غالبًا تغييرات مقترحة (Suggested changes) تستطيع تطبيقها بضغطة. تطلبها بإضافة Copilot كمراجع (Reviewer).

## لماذا تحتاجه؟

- تلتقط الأخطاء الواضحة ومشكلات الأسلوب وحالات الحواف (Edge cases) المفقودة قبل أن ينظر إنسان.
- تمنح المطورين المنفردين عينين ثانيتين على كل Pull Request.
- يمكن إعداد المراجعة التلقائية لكل مستخدم أو Repository أو منظمة.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح Pull Request (أو أنشئ واحدًا من Branch صغير).
2. في قسم **Reviewers**، اطلب مراجعة من **Copilot**.
3. اقرأ تعليقاته؛ طبّق التغييرات المقترحة التي توافق عليها، وحلّ الباقي أو ردّ عليه.
4. ادفع الإصلاحات واطلب إعادة مراجعة إن لزم — افتراضيًا لا يعيد Copilot مراجعة الدفعات الجديدة إلا إن أُعدّت المراجعة التلقائية بذلك الخيار.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Request Copilot review when creating a pull request
gh pr create --reviewer @copilot

# Or add Copilot to an existing pull request
gh pr edit PR-NUMBER --add-reviewer @copilot
```

مراجعة Copilot لا توافق على الـPull Request ولا تحل محل موافقات البشر المطلوبة.

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح Pull Requests في Repository هذا الدليل لتجربة طلب Copilot كمراجع](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| معاملة مراجعة Copilot كموافقة | هو لا يوافق أبدًا؛ مراجعة البشر المطلوبة تبقى سارية. |
| تطبيق كل اقتراح على عمى | الاقتراحات قد تكون خاطئة أو ناقصة. افهم كل تغيير قبل عمل Commit له. |
| توقّع إعادة مراجعة تلقائية بعد كل دفع | اطلب إعادة مراجعة يدويًا، أو أعدّ المراجعة التلقائية لتشمل الدفعات الجديدة. |

## تمرين (Exercise)

1. افتح Pull Request صغيرًا في Repository اختباري.
2. اطلب مراجعة Copilot واقرأ كل تعليق.
3. طبّق اقتراحًا واحدًا، وادفع، واطلب إعادة مراجعة.

## المصادر الرسمية (Official References)

- [Using GitHub Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review?tool=webui)
- [Configuring code review by GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/configure-code-review)
- [Getting feedback on your code from GitHub Copilot](https://docs.github.com/en/get-started/learning-to-code/getting-feedback-on-your-code-from-github-copilot)

---

[⬅ السابق: Copilot](62-copilot.md) · [الفهرس](README.md) · [التالي: Copilot Coding Agent ➡](64-copilot-coding-agent.md)
