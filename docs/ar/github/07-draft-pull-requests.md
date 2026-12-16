# الدرس 7: Draft Pull Requests

[English version](../../en/github/07-draft-pull-requests.md)

## ما هو؟

الـ**Draft Pull Request** هو Pull Request مُعلَّم صراحة بأنه غير جاهز للمراجعة. يعرض الـDiff ويشغّل الفحوصات مثل Pull Request عادي، لكنه لا يمكن دمجه، ولا يُبلَّغ المراجعون المطلوبون حتى تعلّمه جاهزًا. يشير إلى "عمل جارٍ — الملاحظات مرحّب بها، والاعتماد غير مطلوب بعد". الـDraft Pull Requests متاحة في Repositories العامة وفي Repositories الخاصة على الخطط المدفوعة.

## لماذا تحتاجه؟

- احصل على ملاحظات مبكرة عن الاتجاه قبل الاستثمار في الصقل.
- شغّل فحوصات CI على عمل غير منتهٍ لالتقاط الكسر مبكرًا.
- اجعل العمل مرئيًا للفريق دون خلق ضغط مراجعة أو عمليات دمج عرضية.

## مثال عملي خطوة خطوة (Practical Example)

1. ادفع Branch العمل الجاري مبكرًا، حتى لو كانت الميزة غير مكتملة.
2. ابدأ إنشاء Pull Request كالمعتاد، لكن بدل ضغط **Create pull request**، اضغط سهم القائمة المنسدلة بجانبه واختر **Create draft pull request**.
3. في الوصف، اذكر ما أُنجز، وما يتبقى، ونوع الملاحظات التي تريدها.
4. واصل دفع Commits كلما تقدمت؛ الفحوصات تعيد التشغيل مع كل Push.
5. عندما يكتمل العمل، اضغط **Ready for review** أسفل الـPull Request. الآن يُبلَّغ المراجعون ويصبح الدمج ممكنًا.
6. إذا احتاج Pull Request جاهز إعادة عمل كبرى، حوّله مجددًا بـ**Convert to draft**.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Create a draft pull request with the GitHub CLI
gh pr create --draft --title "wip: new dashboard" --body "Early draft; layout only."

# Mark it ready for review later
gh pr ready

# Convert a ready pull request back to draft
gh pr ready --undo
```

| الحالة | قابل للدمج؟ | يُبلَّغ المراجعون؟ | استخدم عندما |
|---|---|---|---|
| Draft | لا | لا | عمل جارٍ، ملاحظات مبكرة |
| Ready for review | نعم، بعد الاعتماد | نعم | مكتمل ومختبَر |

## جرّبه على GitHub (Try it on GitHub)

ابدأ من عرض المقارنة (Compare) في Repository هذا الدليل، واختر Branchين، وابحث عن خيار **Create draft pull request** في القائمة المنسدلة لزر الإنشاء: [Compare and create a pull request](https://github.com/mubarak-saeed/git-github-guide-ar-en/compare). الـPull Requests الموجودة، بما فيها أي Drafts، مدرجة تحت [Pull requests](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls).

## أخطاء شائعة (Common Mistakes)

- **ترك Pull Request منتهٍ في Draft:** لا أحد يُبلَّغ، فلا أحد يراجعه؛ علّمه جاهزًا عند الانتهاء.
- **طلب مراجعين على Draft وتوقّع مراجعات:** الإشعارات تنتظر حتى يصبح الـPull Request جاهزًا.
- **استخدام Draft بديلًا عن الوصف:** اشرح مع ذلك ما يتبقى وما الملاحظات التي تحتاجها.
- **تراكم Drafts مهجورة:** أغلق الـDrafts التي لن تنتهي أبدًا حتى تبقى قائمة الـPull Requests ذات معنى.
- **افتراض أن Draft يعني خاصًّا:** الـDraft في Repository عام مرئي للجميع، فقط غير قابل للدمج.

## تمرين (Exercise)

1. ادفع Branch غير مكتمل عمدًا في Repository للتمرين وافتحه كـDraft Pull Request.
2. ادفع Commit إضافيًا وشاهد الـPull Request وفحوصاته تتحدث.
3. اضغط **Ready for review**، ثم حوّله مجددًا إلى Draft، ملاحظًا كيف يتغير صندوق الدمج كل مرة.

## المصادر الرسمية (Official References)

- [GitHub Docs: Creating a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request)
- [GitHub Docs: Changing the stage of a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/changing-the-stage-of-a-pull-request)

---

[⬅ السابق: Pull Requests](06-pull-requests.md) · [الفهرس](README.md) · [التالي: Tags & Releases ➡](08-tags-and-releases.md)
