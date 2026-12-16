# الدرس 17: Projects

[English version](../../en/github/17-projects.md)

## ما هو؟

**GitHub Projects** أداة تخطيط تنظّم Issues وPull Requests — من Repository واحد أو عدة — في جداول ولوحات (Boards) وخرائط طريق (Roadmaps). للـProject حقول مخصصة (الحالة، الأولوية، التكرار Iteration، المكلَّفون، التواريخ)، وعروض متعددة بمرشحات وتجميع، وأتمتات تنقل العناصر كلما تغيّرت حالتها. إنها الطبقة حيث تصبح الـIssues الفردية خطة مرئية.

## لماذا تحتاجه؟

- عرض اللوحة (Board) يعرض ما هو مخطط وجارٍ ومنتهٍ بنظرة.
- الحقول المخصصة والمرشحات تتيح لـProject واحد خدمة جماهير مختلفة: مطورين، مديرين، تخطيط Release.
- العناصر تبقى مرتبطة بـIssues وPull Requests حقيقية، فلا تنحرف الخطة عن العمل الفعلي أبدًا.

## مثال عملي خطوة خطوة (Practical Example)

1. من ملفك الشخصي أو منظمتك أو تبويب **Projects** في Repository، اضغط **New project** واختر قالبًا مثل **Board** أو **Table**.
2. أضف Issues وPull Requests موجودة، أو أنشئ عناصر مسودة (Draft Items) لأفكار غير جاهزة بعد لتكون Issues.
3. اضبط حقل **Status** على كل عنصر (Todo، In progress، Done) واسحب البطاقات بين أعمدة اللوحة كلما تحرك العمل.
4. أضف حقولًا مخصصة مثل **Priority** أو **Iteration**، ثم أنشئ عرضًا ثانيًا مجمّعًا أو مرشّحًا بها.
5. فعّل أتمتات مدمجة، مثل نقل عنصر إلى **Done** عندما يغلق Issue الخاص به أو يندمج Pull Request الخاص به.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Create and inspect projects with the GitHub CLI
gh project create --owner @me --title "Guide roadmap"
gh project list --owner @me
gh project item-add <project-number> --owner @me \
  --url https://github.com/OWNER/REPO/issues/42
```

| العرض (View) | الأفضل لـ |
|---|---|
| Board | تدفق عمل يومي حسب الحالة |
| Table | تحرير جماعي للحقول، تخطيط بأسلوب جدول بيانات |
| Roadmap | خط زمني للعناصر حسب التاريخ أو التكرار |

## جرّبه على GitHub (Try it on GitHub)

شاهد لوحة Project هذا الدليل نفسها، التي تتتبّع خطة الدروس: [Projects for mubarak-saeed](https://github.com/users/mubarak-saeed/projects). تبويب Projects في الـRepository في [Projects](https://github.com/mubarak-saeed/git-github-guide-ar-en/projects).

## أخطاء شائعة (Common Mistakes)

- **تكرار العمل كعناصر مسودة إلى الأبد:** حوّل المسودات إلى Issues حقيقية عندما يُعرَّف العمل، حتى يلتصق بها النقاش والتاريخ.
- **حقول وعروض كثيرة جدًا:** ابدأ بـStatus وحقل أو حقلين؛ أضف تعقيدًا فقط عندما يحتاجه سؤال حقيقي.
- **لوحة لا يحدّثها أحد:** اعتمد على أتمتات مرتبطة بحالة Issue وPull Request بدل نقل البطاقات يدويًا.
- **Project عملاق واحد لكل شيء:** Projects منفصلة لكل منتج أو مبادرة تبقي المرشحات والعروض ذات معنى.
- **الخلط بين Projects وMilestones:** الـMilestones تجمّع العمل حسب هدف Release داخل Repository واحد (الدرس 18)؛ والـProjects تخطط عبر Repositories بحقول مخصصة.

## تمرين (Exercise)

1. أنشئ Board Project لـRepository تمرين وأضف ثلاثة Issues إليه.
2. انقل بطاقة واحدة إلى **In progress** وأضف حقل **Priority** بقيم على كل عنصر.
3. أنشئ عرض Table مجمّعًا حسب Priority، ثم أغلق Issue واحدًا وافحص هل نقلت الأتمتة بطاقته.

## المصادر الرسمية (Official References)

- [GitHub Docs: About Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects)
- [GitHub Docs: Creating a project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project)
- [GitHub Docs: Automating your project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project)

---

[⬅ السابق: CODEOWNERS](16-codeowners.md) · [الفهرس](README.md) · [التالي: Milestones ➡](18-milestones.md)
