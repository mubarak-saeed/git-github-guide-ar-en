# الدرس 79: Auto-merge

[English version](../../en/github/79-auto-merge.md)

## ما هو؟

الدمج التلقائي (Auto-merge) يتيح لك أن تقول لـGitHub: ادمج Pull Request هذا تلقائيًا متى تحقق كل متطلب — الموافقات مستلمة، والفحوصات المطلوبة خضراء، والمحادثات محلولة. تختار طريقة الدمج مسبقًا، ويكمل GitHub الدمج دون مراقبتك الصفحة. يعمل لكل Pull Request على حدة؛ أما Merge Queue (الدرس 78) فيرتّب أيضًا Pull Requests في القائمة ويعيد اختبارها معًا.

## لماذا تحتاجه؟

- التوقف عن مراقبة Pull Requests التي تنتظر CI فقط.
- الدمج لحظة نجاح المتطلبات، حتى خارج ساعات العمل.
- تقليل Pull Requests القديمة الموافق عليها غير المدمجة.

## مثال عملي خطوة خطوة (Practical Example)

1. Admin يفعّل **Allow auto-merge** في **Settings → General → Pull Requests**.
2. افتح Pull Request وتأكد أن Branch Protection يعرّف المتطلبات.
3. انقر **Enable auto-merge** واختر Merge أو Squash أو Rebase.
4. إذا تغيّرت المتطلبات لاحقًا — Push جديد أو مراجعة ملغاة — ينتظر GitHub مجددًا؛ ويمكنك تعطيل Auto-merge في أي وقت.
5. عندما ينجح آخر فحص، يدمج GitHub ويشعرك.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Settings → General → Allow auto-merge`، ثم في Pull Request: **Enable auto-merge**. مع GitHub CLI:

```bash
gh pr merge --auto --squash   # enable auto-merge for the current branch's PR
gh pr merge --disable-auto    # turn it back off
```

## جرّبه على GitHub (Try it on GitHub)

تصفح [Pull Requests لهذا Repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls) وابحث عن خيار Auto-merge في واحد يخصك؛ مفتاح Repository في [Settings → General](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings).

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| تفعيل Auto-merge قبل انتهاء المراجعة فعلًا | يدمج ثانية نجاح المتطلبات. إذا ما زلت تريد نظرة بشرية أخيرة، انتظر. |
| توقّع Auto-merge دون Branch Protection | دون متطلبات، لا شيء للانتظار؛ قواعد الحماية تعطي Auto-merge معناه. |
| الخلط بينه وبين Merge Queue | Auto-merge ينتظر؛ القائمة تعيد أيضًا اختبار التركيبات. Repositories المزدحمة قد تريد الاثنين. |

## تمرين (Exercise)

على Repository اختباري بفحص مطلوب، فعّل Auto-merge على Pull Request بينما CI ما زال يعمل ولاحظ GitHub يدمجه عندما ينجح الفحص.

## المصادر الرسمية (Official References)

- [GitHub Docs: Automatically merging a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/automatically-merging-a-pull-request)
- [GitHub Docs: Managing auto-merge for pull requests in your repository](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-auto-merge-for-pull-requests-in-your-repository)

---

[⬅ السابق: Merge Queue](78-merge-queue.md) · [الفهرس](README.md) · [التالي: Audit Log ➡](80-audit-log.md)
