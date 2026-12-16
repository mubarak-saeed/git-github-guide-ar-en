# الدرس 74: Teams

[English version](../../en/github/74-teams.md)

## ما هو؟

الفريق (Team) مجموعة مسماة من أعضاء المنظمة، مثل `@your-org/backend`. تمنح الفريق الوصول إلى Repositories مرة واحدة، وتذكره في Issues وPull Requests، وتطلب مراجعته عبر CODEOWNERS. يمكن أن تكون Teams متداخلة: فريق أب مثل `engineering` قد يحتوي فرقًا أبناء مثل `backend` و`frontend`، والأبناء يرثون وصول الأب إلى Repositories.

## لماذا تحتاجه؟

- منح وصول Repository وسحبه لمجموعة كاملة دفعة واحدة.
- توجيه المراجعات إلى الأشخاص المناسبين بذكر `@org/team` وCODEOWNERS.
- عكس بنيتك الحقيقية، بما فيها المجموعات المتداخلة.

## مثال عملي خطوة خطوة (Practical Example)

1. في المنظمة، افتح **Teams → New team**.
2. سمِّه حسب مسؤوليته، مثل `backend`، واختر فريقًا أبًا إذا انتمى إلى مجموعة أكبر.
3. أضف الأعضاء ومشرف فريق واحدًا على الأقل (**Team Maintainer**) يستطيع إدارة العضوية.
4. امنح الفريق الوصول إلى Repositories محددة بأدنى دور يعمل، مثل Write للمساهمين وMaintain للقادة.
5. أشر إلى الفريق في ملف `CODEOWNERS` حتى تُطلب مراجعة أعضائه تلقائيًا.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Organization → Teams → New team → members → Repositories → Add repository`. في CODEOWNERS:

```text
# .github/CODEOWNERS
/src/api/   @OWNER/backend
/docs/      @OWNER/docs-team
```

## جرّبه على GitHub (Try it on GitHub)

استبدل `OWNER` بمنظمتك في `https://github.com/orgs/OWNER/teams`. في هذا Repository، تحقق مما إذا كان [ملف CODEOWNERS](https://github.com/mubarak-saeed/git-github-guide-ar-en/blob/main/.github/CODEOWNERS) موجودًا ومن يسمّي.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| منح الوصول شخصًا شخصًا | لا يتوسع ومن السهل نسيانه عند رحيل شخص. امنح للفرق (Teams). |
| دور Admin لكل فريق | معظم الفرق تحتاج Write أو Maintain. احتفظ بـAdmin لمالكي ذلك Repository. |
| فرق فارغة أو قديمة | الفريق الذي لا يشرف عليه أحد ما زال يستقبل طلبات مراجعة. راجع العضوية بانتظام. |

## تمرين (Exercise)

صمّم ثلاثة فرق لمشروع (مثل `backend` و`frontend` و`docs`)، وعيّن لكل منها دور Repository، واكتب أسطر CODEOWNERS التي تطلب مراجعتها.

## المصادر الرسمية (Official References)

- [GitHub Docs: About teams](https://docs.github.com/en/organizations/organizing-members-into-teams/about-teams)
- [GitHub Docs: Creating a team](https://docs.github.com/en/organizations/organizing-members-into-teams/creating-a-team)
- [GitHub Docs: About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)

---

[⬅ السابق: Organizations](73-organizations.md) · [الفهرس](README.md) · [التالي: Protected Branches ➡](75-protected-branches.md)
