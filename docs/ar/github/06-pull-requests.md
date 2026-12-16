# الدرس 6: Pull Requests

[English version](../../en/github/06-pull-requests.md)

## ما هو؟

الـ**Pull Request** (PR) هو اقتراح لدمج Branch في آخر، مغلّف بصفحة نقاش. يعرض الـDiff بالضبط، ويشغّل فحوصات آلية (Automated Checks)، ويجمع المراجعات والتعليقات، ويسجّل القرار. الاسم يأتي من طلبك من مالك الـRepository أن "يسحب" (Pull) تعديلاتك. الـPull Request هو حيث تُفرض جودة الكود قبل أن يصل أي شيء إلى `main`.

## لماذا تحتاجه؟

- مراجعة قبل الدمج: زملاء الفريق يلتقطون الأخطاء ويقترحون تحسينات بينما التعديل ما زال رخيصًا.
- الفحوصات الآلية (الاختبارات، Linting) تعمل على الكود المقترح، لا بعد وصوله.
- سجل دائم قابل للربط لسبب عمل التعديل ومن اعتمده.

## مثال عملي خطوة خطوة (Practical Example)

1. ادفع Feature Branch إلى GitHub؛ يعرض GitHub شريطًا يعرض **Compare & pull request**.
2. أكّد الـBase Branch (عادة `main`) والـCompare Branch (Feature Branch الخاص بك).
3. اكتب عنوانًا واضحًا ووصفًا: ما الذي تغيّر، ولماذا، وكيف تختبره. اربط الـIssues ذات الصلة بـ`Fixes #123`.
4. اطلب مراجعين (Reviewers)، وأضف Labels أو Milestone إذا كان مشروعك يستخدمها، ثم اضغط **Create pull request**.
5. ردّ على تعليقات المراجعة بدفع Commits إضافية إلى الـBranch نفسه — الـPull Request يتحدث تلقائيًا.
6. عندما تكون الاعتمادات والفحوصات خضراء، ادمج واحذف الـBranch.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
git switch -c feature/login-page
# ... edit, commit ...
git push -u origin feature/login-page

# With the GitHub CLI, open the pull request from the terminal
gh pr create --base main --title "feat: add login page" --body "Adds the login page. Tested manually."
gh pr checks        # status of automated checks
gh pr merge --squash --delete-branch
```

الأجزاء الرئيسية في صفحة الـPull Request: **Conversation** (النقاش والفحوصات)، و**Commits** (Commits الـBranch)، و**Files changed** (الـDiff، حيث تعيش تعليقات الأسطر)، وصندوق الدمج أسفل تبويب Conversation.

## جرّبه على GitHub (Try it on GitHub)

شاهد Pull Requests حقيقية — مفتوحة ومدمجة — في Repository هذا الدليل: [Pull requests](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls).

## أخطاء شائعة (Common Mistakes)

- **Pull Requests عملاقة** تمس عشرات الملفات غير المترابطة: المراجعون لا يستطيعون مراجعتها جيدًا؛ قسّم العمل.
- **أوصاف فارغة:** لا يجب أن يخمّن المراجعون القصد أو خطوات الاختبار.
- **Base Branch خاطئ:** الدمج في `develop` بينما قصدت `main` (أو العكس) يخلق عمل تنظيف؛ افحص ترويسة المقارنة قبل الإنشاء.
- **تجاهل الفحوصات الفاشلة:** الفحوصات الحمراء تمنع الدمج في Repositories مضبوطة جيدًا لسبب وجيه.
- **فتح Pull Request جديد لكل إصلاح:** ادفع Commits إلى الـBranch نفسه بدلًا من ذلك؛ الـPull Request الموجود يتحدث.
- **نسيان حذف الـBranch** بعد الدمج، تاركًا Branches قديمة تتراكم.

## تمرين (Exercise)

1. في Repository للتمرين، ادفع Feature Branch صغيرًا وافتح Pull Request بعنوان ووصف وملاحظات اختبار.
2. افتح تبويب **Files changed** واترك تعليقًا على أحد أسطرك، ثم ردّ عليه.
3. ادمج الـPull Request بـ**Squash and merge** واحذف الـBranch.

## المصادر الرسمية (Official References)

- [GitHub Docs: About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
- [GitHub Docs: Creating a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request)
- [GitHub Docs: Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)

---

[⬅ السابق: Clone & Fork](05-clone-and-fork.md) · [الفهرس](README.md) · [التالي: Draft Pull Requests ➡](07-draft-pull-requests.md)
