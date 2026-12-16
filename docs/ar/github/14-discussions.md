# الدرس 14: Discussions

[English version](../../en/github/14-discussions.md)

## ما هو؟

**GitHub Discussions** منتدى داخل Repository لمحادثات ليست عملًا متتبّعًا: أسئلة وأفكار وإعلانات ومحادثة مجتمع. تُنظَّم الـDiscussions في فئات (Categories) (مثل Q&A وIdeas وAnnouncements)، وتدعم ردودًا متسلسلة (Threaded Replies)، واستطلاعات (Polls)، وتعليم إجابة كمقبولة في فئات Q&A. بخلاف الـIssues، ليس للـDiscussion حالة عمل مفتوح/مغلق — إنها محادثة، لا مهمة.

## لماذا تحتاجه؟

- يبقي متتبّع الـIssues مركّزًا على أخطاء ومهام قابلة للتنفيذ.
- يعطي المستخدمين مكانًا ليسألوا "كيف أفعل…؟" ويجدوا إجابات سابقة عبر البحث.
- يبني مجتمعًا حول مشروع دون حاجة إلى منتدى خارجي.

## مثال عملي خطوة خطوة (Practical Example)

1. مالك Repository يفعّل Discussions في **Settings → General → Features** بتفعيل **Discussions**؛ يظهر تبويب **Discussions**.
2. خصّص الفئات لتناسب المشروع، مثل Q&A (قابلة للإجابة)، وIdeas، وAnnouncements (للمشرفين فقط).
3. مستخدم لديه سؤال يفتح Discussion جديدًا في Q&A بدل تقديم Issue.
4. آخرون يردّون في سلاسل؛ عندما يحل ردّ المشكلة، يعلّمه الكاتب أو مشرف كإجابة مقبولة، تُبرَز للقراء المستقبليين.
5. إذا كشف Discussion عن خطأ حقيقي، حوّله إلى Issue من قائمة الـDiscussion وواصل التتبّع هناك.

## أوامر / خطوات الواجهة (Commands / UI Steps)

الـDiscussions ميزة واجهة ويب أساسًا. الإجراءات الرئيسية:

| الإجراء | أين |
|---|---|
| تفعيل Discussions | **Settings → General → Features** في الـRepository |
| بدء Discussion | تبويب **Discussions** ← **New discussion** ← اختر فئة |
| تعليم إجابة مقبولة | **Mark as answer** على ردّ (فئات Q&A) |
| التحويل إلى Issue | قائمة **⋯** في الـDiscussion ← **Create issue from discussion** |
| تثبيت إعلان | قائمة **⋯** في الـDiscussion ← **Pin discussion** |

كتابة `@username` تذكر شخصًا، و`#123` تربط Issue أو Pull Request، وتنسيق Markdown يعمل تمامًا كما في الـIssues.

## جرّبه على GitHub (Try it on GitHub)

زُر تبويب Discussions هذا الدليل — إذا لم يكن مفعّلًا هناك بعد، يستطيع المالك تشغيله في إعدادات الـRepository: [Discussions](https://github.com/mubarak-saeed/git-github-guide-ar-en/discussions). في Repository الخاص بك الرابط هو `https://github.com/OWNER/REPO/discussions`.

## أخطاء شائعة (Common Mistakes)

- **تقديم أسئلة كـIssues** عندما توجد Discussions: الأسئلة في المتتبّع تدفن الأخطاء الحقيقية.
- **الإبلاغ عن أخطاء في Discussions:** الأخطاء تحتاج تتبّعًا وLabels وإغلاقًا — حوّلها إلى Issues.
- **عدم تعليم إجابات مقبولة أبدًا:** الزوار المستقبليون لا يستطيعون معرفة أي ردّ حلّ المشكلة فعلًا.
- **فئات كثيرة جدًا:** ابدأ بقليل؛ الفئات الفارغة تجعل المجتمع يبدو مهجورًا.
- **توقّع Discussions في كل Repository:** الميزة اختيارية (Opt-in)، فافحص التبويب قبل ربط الناس به.

## تمرين (Exercise)

1. فعّل Discussions في Repository للتمرين وراجع الفئات الافتراضية.
2. انشر Discussion من نوع Q&A يسأل سؤالًا حقيقيًا عن مشروعك، ثم أجب عنه من منظور ثانٍ (أو اطلب من صديق).
3. علّم أفضل ردّ كإجابة وثبّت Discussion إعلان يرحّب بالزوار.

## المصادر الرسمية (Official References)

- [GitHub Docs: About discussions](https://docs.github.com/en/discussions/collaborating-with-your-community-using-discussions/about-discussions)
- [GitHub Docs: Enabling or disabling GitHub Discussions for a repository](https://docs.github.com/en/discussions/managing-discussions-for-your-community/enabling-or-disabling-github-discussions-for-a-repository)
- [GitHub Docs: Participating in a discussion](https://docs.github.com/en/discussions/collaborating-with-your-community-using-discussions/participating-in-a-discussion)

---

[⬅ السابق: Sub-issues & Task Lists](13-sub-issues-and-task-lists.md) · [الفهرس](README.md) · [التالي: Code Review ➡](15-code-review.md)
