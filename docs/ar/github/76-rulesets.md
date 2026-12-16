# الدرس 76: Rulesets

[English version](../../en/github/76-rulesets.md)

## ما هو؟

Rulesets هي الطريقة الأحدث والأكثر مرونة لفرض قواعد Repository. يستهدف Ruleset فروعًا (Branches) أو وسومًا (Tags) أو Pushes؛ وقد يعيش على مستوى Repository أو المنظمة أو المؤسسة (Enterprise)؛ ويدعم وضع **التقييم (Evaluate)** الذي يبلّغ عن المخالفات دون منع؛ ويسمّي **جهات تجاوز (Bypass Actors)** صريحة. عندما تنطبق عدة Rulesets، يفرض GitHub النتيجة المجمعة الأكثر تقييدًا. Rulesets المنظمة تستطيع استهداف Repositories بنمط الاسم أو بخصائص مخصصة (Custom Properties) (الدرس 83).

## لماذا تحتاجه؟

- تطبيق سياسة واحدة على Repositories كثيرة من مستوى المنظمة.
- اختبار قاعدة في وضع Evaluate قبل أن تبدأ بمنع الناس.
- حماية Tags وPushes، لا Branches فقط.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح **Settings → Rules → Rulesets** وأنشئ Branch Ruleset.
2. عيّن الفرض (Enforcement) على **Evaluate** أولًا، واستهدف Default Branch.
3. أضف قواعد مثل: طلب Pull Request، وطلب Status Checks، ومنع Force Pushes.
4. أضف Bypass Actors فقط لمن أو لتطبيقات لديها حاجة حقيقية، ودوّن السبب.
5. راقب رؤى القاعدة (Rule Insights) للمخالفات، وأصلح سير العمل، ثم بدّل الفرض إلى **Active**.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Repository → Settings → Rules → Rulesets → New ruleset → New branch ruleset`. مجموعة بداية معقولة:

```text
Target: default branch
Rules: require pull request · require status checks · block force pushes
Enforcement: Evaluate → review insights → Active
Bypass: none, or a named release team with a reason
```

## جرّبه على GitHub (Try it on GitHub)

افتح [Rulesets لهذا Repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/rules) (يتطلب صلاحية Admin)، أو `https://github.com/OWNER/REPO/settings/rules` في Repository الخاص بك.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| تشغيل Branch Protection وRulesets بإعدادات متعارضة | كلاهما ينطبق، والنتيجة الأشد تفوز، مما يربك الجميع. وحّد بوعي. |
| تخطّي وضع Evaluate | القاعدة التي تمنع الفريق كله في اليوم الأول تُعطّل لا تُصلح. |
| قوائم تجاوز صامتة | كل Bypass Actor يضعف القاعدة. أبقِ القائمة قصيرة وراجعها. |

## تمرين (Exercise)

أنشئ Branch Ruleset في وضع Evaluate على Repository اختباري يطلب Pull Request لـ`main`. افتح Pull Request، وتحقق من Rule Insights، ثم فعّل Ruleset.

## المصادر الرسمية (Official References)

- [GitHub Docs: About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
- [GitHub Docs: Creating rulesets for a repository](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)

---

[⬅ السابق: Protected Branches](75-protected-branches.md) · [الفهرس](README.md) · [التالي: Required Checks ➡](77-required-checks.md)
