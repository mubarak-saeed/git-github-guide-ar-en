# الدرس 15: Code Review

[English version](../../en/github/15-code-review.md)

## ما هو؟

**Code Review** هي ممارسة أن يفحص شخص أو أكثر تعديلات Pull Request قبل دمجها. على GitHub، يقرأ المراجعون الـDiff في تبويب **Files changed**، ويتركون تعليقات على أسطر أو نطاقات محددة، ويقترحون تعديلات كود دقيقة يستطيع الكاتب تطبيقها بضغطة واحدة، وينهون بحكم: **Approve** أو **Request changes** أو **Comment**. يجب عادة حلّ المحادثات قبل الدمج.

## لماذا تحتاجه؟

- زوج عيون ثانٍ يلتقط الأخطاء ومشاكل الأمان والكود غير الواضح قبل الشحن.
- المراجعة تنشر معرفة قاعدة الكود (Codebase) عبر الفريق.
- تفرض معايير مشتركة — الأسلوب، الاختبارات، التوثيق — باتساق.

## مثال عملي خطوة خطوة (Practical Example)

1. يفتح الكاتب Pull Request ويطلب مراجعة من أشخاص أو فرق محددة.
2. يفتح مراجع **Files changed**، ويقرأ الـDiff ملفًا ملفًا، ويعلّم الملفات كمشاهَدة كلما تقدم.
3. على سطر مشكوك فيه، يضغط المراجع **+** للتعليق، أو يستخدم ميزة الاقتراح لاقتراح كود بديل.
4. يضغط المراجع **Review changes**، ويلخّص ملاحظاته، ويرسل **Request changes** أو **Approve**.
5. يدفع الكاتب إصلاحات إلى الـBranch نفسه، ويردّ على السلاسل، ويحلّ المحادثات التي عولجت.
6. عندما تصل الاعتمادات وتنجح الفحوصات، يندمج الـPull Request.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Request reviewers when creating a pull request (GitHub CLI)
gh pr create --title "feat: add login page" --reviewer teammate-username

# Check out a pull request locally to test it during review
gh pr checkout 57

# Approve or request changes from the terminal
gh pr review 57 --approve --body "Looks good; tested locally."
gh pr review 57 --request-changes --body "Please handle the empty-input case."
```

تعديل مقترح في تعليق مراجعة يبدو هكذا ويستطيع الكاتب عمل Commit له مباشرة من الواجهة:

````markdown
```suggestion
if (!email) return showError("Email is required");
```
````

## جرّبه على GitHub (Try it on GitHub)

افتح أي Pull Request مدمج في Repository هذا الدليل واقرأ محادثة مراجعته وتبويب **Files changed**: [Pull requests](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls).

## أخطاء شائعة (Common Mistakes)

- **مراجعة العنوان فقط:** اقرأ الـDiff الفعلي، وشغّل التعديل أو اختبره عندما يكون خطيرًا.
- **اعتمادات ختم مطاطي (Rubber-stamp):** الاعتماد دون قراءة يهزم الغرض ويخفي المساءلة.
- **تعليقات غامضة** مثل "this is wrong": اشرح لماذا واقترح ما يُفعل بدلًا من ذلك.
- **التدقيق في أسلوب يجب أن يفرضه منسّق (Formatter):** أتمت التنسيق والـLinting؛ أنفق انتباه المراجعة على المنطق والتصميم.
- **Pull Requests ضخمة:** جودة المراجعة تنهار؛ اطلب من الكاتب التقسيم، أو راجع Commit بعد Commit.
- **ترك المراجعات تجلس أيامًا:** المراجعة البطيئة تحظر زملاء الفريق؛ اهدف للرد خلال يوم عمل واحد.

## تمرين (Exercise)

1. في Repository للتمرين، افتح Pull Request وراجعه بنفسك في تبويب **Files changed**، تاركًا تعليق سطر واحدًا على الأقل واقتراحًا واحدًا.
2. طبّق اقتراحك من الواجهة وشاهد Commit جديدًا يظهر على الـBranch.
3. أرسل مراجعة **Approve**، وحلّ المحادثة، وادمج.

## المصادر الرسمية (Official References)

- [GitHub Docs: About pull request reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)
- [GitHub Docs: Reviewing proposed changes in a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request)
- [GitHub Docs: Requesting a pull request review](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/requesting-a-pull-request-review)

---

[⬅ السابق: Discussions](14-discussions.md) · [الفهرس](README.md) · [التالي: CODEOWNERS ➡](16-codeowners.md)
