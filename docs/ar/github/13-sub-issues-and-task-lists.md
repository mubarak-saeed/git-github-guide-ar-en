# الدرس 13: Sub-issues & Task Lists

[English version](../../en/github/13-sub-issues-and-task-lists.md)

## ما هو؟

**Sub-issues** تقسّم Issue كبيرًا إلى Issues فرعية أصغر، لكل واحد نقاشه ومكلَّفه وLabels وحالة مفتوح/مغلق الخاصة به؛ ويعرض الأب (Parent) التقدم العام كلما أُغلق الأبناء. **Task List** أبسط: قائمة تحقق (Checklist) داخل وصف Issue أو Pull Request، مكتوبة بـMarkdown `- [ ]`، حيث يمكن أن تكون العناصر نصًا عاديًا أو إشارات إلى Issues أخرى. الـSub-issues للعمل الذي يستحق سلسلة نقاش خاصة به؛ والـTask Lists لخطوات داخل قطعة عمل واحدة.

## لماذا تحتاجه؟

- الميزات الكبيرة (Epics) تصبح قطعًا قابلة للإدارة والتكليف بدل Issue واحد ساحق.
- التقدم مرئي بنظرة: يعرض الـParent Issue كم Sub-issue أُنجز.
- الـTask Lists تبقي قوائم تحقق صغيرة — خطوات Release، معايير مراجعة — ملتصقة بالعمل نفسه.

## مثال عملي خطوة خطوة (Practical Example)

1. أنشئ Parent Issue يصف ميزة، مثل "Add user profiles".
2. في الـParent Issue، استخدم قسم Sub-issues لإنشاء أبناء مثل "Design profile page" و"Add profile API" و"Write profile tests"، أو أرفق Issues موجودة كـSub-issues.
3. كلّف كل Sub-issue بمالك وتتبّعها مستقلًا؛ إغلاق ابن يحدّث تقدم الأب.
4. داخل Sub-issue واحد، أضف Task List لخطواته الداخلية وعلّم العناصر كلما أكملتها.
5. أغلق الأب عندما تنتهي كل الـSub-issues ويُتحقق من الميزة.

## أوامر / خطوات الواجهة (Commands / UI Steps)

Markdown الـTask List الذي تستطيع لصقه في أي Issue أو Pull Request:

```markdown
- [x] Design the profile page
- [ ] Implement the profile API
- [ ] #58 Write profile tests
- [ ] Update the documentation
```

الإشارة إلى Issue آخر داخل Task List (كما مع `#58` أعلاه) تربط الاثنين وتعرض حالة ذلك الـIssue في المكان نفسه. بـGitHub CLI تستطيع إنشاء الـIssues الفرعية بسرعة، ثم إرفاقها كـSub-issues من صفحة الـParent Issue:

```bash
gh issue create --title "Design profile page" --body "Part of the user profiles feature."
gh issue create --title "Add profile API" --body "Part of the user profiles feature."
```

## جرّبه على GitHub (Try it on GitHub)

افتح قائمة Issues هذا الدليل وابحث عن Parent Issue مع Sub-issues أو Task Lists يتتبّع خطة الدروس: [Issues](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues). في Repository الخاص بك، افتح أي Issue وابحث عن قسم Sub-issues في منطقة الشريط الجانبي.

## أخطاء شائعة (Common Mistakes)

- **جعل كل شيء Sub-issue:** الخطوات الصغيرة تنتمي إلى Task List؛ الـSub-issues للعمل الذي يحتاج نقاشه أو مالكه الخاص.
- **تداخل عميق دون حاجة:** مستويان (أب وأبناء) يكفيان عادة؛ الأشجار الأعمق تصبح صعبة المتابعة.
- **Task Lists لا يحدّثها أحد:** مربع غير معلّم لعمل منتهٍ يضلّل الجميع؛ علّم العناصر كلما تقدمت.
- **تكرار العمل نفسه** كعنصر Task List وIssue منفصل معًا، فيُتتبّع التقدم في مكانين.
- **إغلاق الأب مبكرًا:** انتظر حتى ينتهي الأبناء، أو انقل الأبناء المتبقين صراحة إلى مكان آخر.

## تمرين (Exercise)

1. في Repository للتمرين، أنشئ Parent Issue لميزة صغيرة وأضف ثلاثة Sub-issues.
2. أضف Task List بثلاث خطوات على الأقل داخل Sub-issue واحد وعلّم واحدًا منجزًا.
3. أغلق Sub-issue واحدًا ولاحظ مؤشر تقدم الأب يتغير.

## المصادر الرسمية (Official References)

- [GitHub Docs: Adding sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues)
- [GitHub Docs: About task lists](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/about-task-lists)
- [GitHub Docs: About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/about-issues)

---

[⬅ السابق: Issues](12-issues.md) · [الفهرس](README.md) · [التالي: Discussions ➡](14-discussions.md)
