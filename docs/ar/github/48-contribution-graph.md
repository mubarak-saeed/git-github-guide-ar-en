# الدرس 48: Contribution Graph

[English version](../../en/github/48-contribution-graph.md)

## ما هو؟

رسم المساهمات (Contribution graph) هو تقويم المربعات في ملفك الشخصي الذي يعرض نشاطك خلال العام الماضي. المربعات الأغمق تعني مساهمات أكثر في ذلك اليوم؛ وأسفله يعرض خط زمني (Timeline) عملك الأخير.

## لماذا تحتاجه؟

- يعرض الاستمرارية والنشاط الأخير في لمحة.
- يساعدك على التأمل في عاداتك عبر الزمن.
- مع تفعيل المساهمات الخاصة (Private contributions)، يمكنه عكس العمل في Repositories خاصة دون كشف التفاصيل.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح ملفك الشخصي واعثر على تقويم المساهمات.
2. مرّر فوق مربع لترى التاريخ وعدد المساهمات؛ واستخدم روابط السنوات لعرض سنوات سابقة.
3. اضغط **Contribution settings** فوق التقويم لإظهار المساهمات الخاصة أو إخفائها.
4. إذا غاب Commit، تحقق من الأسباب المعتادة أدناه قبل افتراض فقدان البيانات.

## أوامر / خطوات الواجهة (Commands / UI Steps)

1. ملفك الشخصي ← تقويم المساهمات ← مرّر فوق يوم لعرض التفاصيل.
2. **Contribution settings** ← **Private contributions** لتضمين نشاط خاص مجهّل الهوية.
3. مرّر إلى الخط الزمني للنشاط، أو اضغط سنة، لمراجعة عمل أقدم.

المساهمات التي تُحتسب تشمل Commits إلى Branch الافتراضي (Default branch) (أو `gh-pages`) في Repository، وفتح Issues وPull Requests، والمراجعات (Reviews)، والمناقشات (Discussions) — عندما يكون بريد الـCommit مرتبطًا بحسابك.

## جرّبه على GitHub (Try it on GitHub)

➡ [اعرض رسم مساهمات ملف شخصي](https://github.com/mubarak-saeed)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| عمل Commit ببريد غير مرتبط بحسابك | أضف ذلك البريد إلى حساب GitHub عندك، أو اضبط `git config user.email` على بريد حسابك؛ وتُحتسب الـCommits السابقة بمجرد ارتباط البريد. |
| عمل Commit إلى Feature branch فقط | تُحتسب الـCommits عندما تصل إلى الـBranch الافتراضي أو `gh-pages`. |
| مطاردة سلسلة مثالية (Streak) | الرسم سجل، لا علامة. أيام الراحة طبيعية وصحية. |
| توقّع ظهور أسماء Repositories خاصة | المساهمات الخاصة مجهّلة الهوية؛ تظهر الأعداد فقط. |

## تمرين (Exercise)

1. اعثر على أنشط يوم لك هذا العام في الرسم.
2. تحقق أن `git config user.email` المحلي يطابق بريدًا في حسابك.
3. قرر إن كنت ستعرض المساهمات الخاصة، واضبط ذلك عن قصد.

## المصادر الرسمية (Official References)

- [Contributions on your profile](https://docs.github.com/en/account-and-profile/concepts/contributions-on-your-profile)
- [Why are my contributions not showing up on my profile?](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/managing-contribution-settings-on-your-profile/why-are-my-contributions-not-showing-up-on-your-profile)

---

[⬅ السابق: Achievements](47-achievements.md) · [الفهرس](README.md) · [التالي: Security Tab ➡](49-security-tab.md)
