# الدرس 75: Protected Branches

[English version](../../en/github/75-protected-branches.md)

## ما هو؟

حماية Branch (Branch Protection) تضيف قواعد إلى Branches المهمة، عادة `main`: طلب Pull Request قبل الدمج، وطلب مراجعات موافقة (Approving Reviews)، وطلب نجاح فحوصات الحالة (Status Checks)، وطلب Commits موقعة أو تاريخ خطي (Linear History)، ومنع Force Pushes وحذف Branch. تطابق القاعدة نمط اسم Branch، لذا قاعدة واحدة قد تغطي `main` أو عائلة مثل `release/*`.

## لماذا تحتاجه؟

- منع Pushes المباشرة وForce Pushes من كسر Branch الرئيسي.
- جعل المراجعة وCI إلزاميين بدل الاعتماد على العادة.
- حماية Release Branches بالانضباط نفسه مثل `main`.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح **Settings → Branches** وأضف قاعدة حماية Branch لـ`main`.
2. فعّل **Require a pull request before merging** وعيّن عدد الموافقات المطلوبة.
3. فعّل **Require status checks to pass** واختر فحوصات CI الخاصة بك (الدرس 77).
4. قرّر ما إذا كان Admins ملزمين أيضًا بالقاعدة؛ للحماية الحقيقية، اشملهم.
5. احفظ، ثم اختبر: حاول Push مباشرة إلى `main` وتأكد أن GitHub يرفضه، وافتح Pull Request لرؤية المتطلبات مدرجة.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Repository → Settings → Branches → Add branch protection rule → Branch name pattern: main`. إعدادات نموذجية:

```text
Require a pull request before merging        ✓  (1 approval)
Require status checks to pass                ✓  (your CI jobs)
Require conversation resolution              ✓
Block force pushes / branch deletion         ✓ (on by default)
Do not allow bypassing the above settings    ✓ (include admins)
```

## جرّبه على GitHub (Try it on GitHub)

افتح [إعدادات Branches لهذا Repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/branches) (يتطلب صلاحية Admin)، أو استخدم `https://github.com/OWNER/REPO/settings/branches` في Repository تملكه.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| حماية Branch مع إعفاء Admins | عندها القاعدة نصيحة لا حماية، لمن هم أقدر على كسرها. |
| نمط لا يطابق شيئًا | `Main` أو `main/` لن يحميا `main`. اختبر بـPush مباشر بعد الحفظ. |
| طلب موافقات لا يستطيع أحد منحها | في مشروع فردي، الموافقات المطلوبة قد تقفلك عن دمج عملك. عدّل العدد أو استخدم Rulesets مع Bypass Actors بوعي. |

## تمرين (Exercise)

في Repository اختباري، احمِ `main` بـPull Request مطلوب وموافقة واحدة. ادفع مباشرة إلى `main`، وسجّل الرفض، ثم ادمج عبر Pull Request بدلًا من ذلك.

## المصادر الرسمية (Official References)

- [GitHub Docs: About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [GitHub Docs: Managing a branch protection rule](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule)

---

[⬅ السابق: Teams](74-teams.md) · [الفهرس](README.md) · [التالي: Rulesets ➡](76-rulesets.md)
