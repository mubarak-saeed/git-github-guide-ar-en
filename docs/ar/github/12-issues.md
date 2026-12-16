# الدرس 12: Issues

[English version](../../en/github/12-issues.md)

## ما هو؟

الـ**Issue** هو وحدة عمل أو نقاش متتبّعة داخل Repository: بلاغ خطأ (Bug Report)، أو طلب ميزة (Feature Request)، أو مهمة (Task)، أو سؤال يحتاج إجابة. لكل Issue رقم (`#42`)، وعنوان، ووصف، وتعليقات، وLabels، ومكلَّفون (Assignees)، وحالة مفتوح/مغلق. الـIssues هي قائمة مهام المشروع المشتركة وذاكرته — بخلاف رسائل المحادثة، تبقى قابلة للبحث والربط إلى الأبد.

## لماذا تحتاجه؟

- الأخطاء والأفكار تُسجَّل بدل أن تُنسى في سلاسل محادثة.
- يصبح العمل مرئيًا: يستطيع أي شخص رؤية ما هو مخطط أو جارٍ أو محظور (Blocked).
- تستطيع الـPull Requests الإشارة إلى Issues وإغلاقها تلقائيًا، رابطًة الكود بسببه.

## مثال عملي خطوة خطوة (Practical Example)

1. افتح تبويب **Issues** في الـRepository واضغط **New issue**.
2. اكتب عنوانًا محددًا، مثل "Login button does nothing on Safari"، لا "Bug".
3. في الوصف، ضمّن خطوات إعادة الإنتاج (Steps to Reproduce)، والسلوك المتوقع، والسلوك الفعلي، وتفاصيل البيئة للأخطاء؛ أو المشكلة والحل المقترح للميزات.
4. أضف Labels (الدرس 19)، وكلّف شخصًا مسؤولًا، وأرفق Milestone (الدرس 18) إذا كان ينتمي إلى Release.
5. ناقش في التعليقات؛ عندما يصلحه Pull Request، اكتب `Fixes #42` في وصف الـPull Request حتى يغلق الدمج الـIssue تلقائيًا.
6. أغلق الـIssues المنتهية أو المكررة أو التي لم تعد ذات صلة، بتعليق إغلاق قصير.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Create, list, and close issues with the GitHub CLI
gh issue create --title "Login button does nothing on Safari" \
  --body "Steps to reproduce: ..." --label bug
gh issue list --state open
gh issue view 42
gh issue close 42 --comment "Fixed in #57."
```

مرشحات بحث مفيدة في تبويب Issues:

```text
is:issue is:open label:bug
is:issue assignee:@me
is:issue milestone:"v1.0" no:assignee
```

## جرّبه على GitHub (Try it on GitHub)

تصفح Issues هذا الدليل لترى كيف خُططت الدروس نفسها وتُتبّعت: [Issues](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues).

## أخطاء شائعة (Common Mistakes)

- **عناوين غامضة** مثل "Problem" أو "Help": يجب أن يتيح العنوان للقارئ الفرز (Triage) دون فتح الـIssue.
- **خطوات إعادة إنتاج مفقودة** في بلاغات الأخطاء: إذا لم يستطع المشرفون إعادة إنتاجه، لا يستطيعون إصلاحه.
- **Issue واحد يحتوي خمسة طلبات غير مترابطة:** قسّمها حتى يمكن مناقشة كل واحد وتكليفه وإغلاقه مستقلًا.
- **استخدام Issues لمحادثة دعم:** الأسئلة تنتمي إلى Discussions (الدرس 14) عندما يفعّلها المشروع.
- **عدم إغلاق Issues قديمة أبدًا:** قائمة Issues بمئات العناصر الميتة تتوقف عن كونها مفيدة؛ افرز بانتظام.
- **الإبلاغ عن ثغرات أمنية علنًا:** استخدم الإبلاغ الخاص عن الثغرات (Private Vulnerability Reporting) أو `SECURITY.md` في المشروع بدلًا من ذلك.

## تمرين (Exercise)

1. في Repository للتمرين، افتح Issue يصف تحسينًا صغيرًا، بعنوان واضح ومعايير قبول (Acceptance Criteria).
2. ضع له Label، وكلّف نفسك به، وأضف تعليقًا بخطتك.
3. أصلحه في Pull Request يحتوي `Fixes #<number>` وتأكد أن الـIssue يغلق عند الدمج.

## المصادر الرسمية (Official References)

- [GitHub Docs: About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/about-issues)
- [GitHub Docs: Creating an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue)
- [GitHub Docs: Searching and filtering issues and pull requests](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/filtering-and-searching-issues-and-pull-requests)

---

[⬅ السابق: Archive & Transfer](11-archive-and-transfer.md) · [الفهرس](README.md) · [التالي: Sub-issues & Task Lists ➡](13-sub-issues-and-task-lists.md)
