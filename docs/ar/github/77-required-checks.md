# الدرس 77: Required Checks

[English version](../../en/github/77-required-checks.md)

## ما هو؟

فحص الحالة المطلوب (Required Status Check) هو مهمة CI (CI Job) أو حالة خارجية يجب أن تنجح قبل أن يستطيع Pull Request الدمج في Protected Branch. تأتي الفحوصات من مهام GitHub Actions أو تطبيقات أخرى تبلّغ عن حالات Commit (Commit Statuses). تختارها بالاسم في Branch Protection أو Ruleset؛ واختياريًا، وضع **Strict** يطلب أيضًا أن يكون Branch محدّثًا مع Base Branch قبل الدمج.

## لماذا تحتاجه؟

- ضمان نجاح الاختبارات (Tests) وLinters فعلًا قبل وصول الكود.
- منع الدمج على فحص أخضر عمل على كود قديم.
- جعل بوابات الجودة مرئية ومتماثلة للجميع.

## مثال عملي خطوة خطوة (Practical Example)

1. تأكد أن Workflow يعمل على أحداث `pull_request` حتى تظهر الفحوصات على Pull Requests.
2. افتح Pull Request مرة واحدة حتى يتعلم GitHub أسماء الفحوصات.
3. في Branch Protection أو Ruleset، فعّل **Require status checks to pass** واختر أسماء المهام الدقيقة.
4. فعّل **Require branches to be up to date** إذا أردت وضع Strict، مع العلم أنه يعني مزيدًا من Rebase.
5. أعد تسمية مهمة فقط مع تحديث قائمة الفحوصات المطلوبة، وإلا ستنتظر عمليات الدمج إلى الأبد.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```yaml
# .github/workflows/ci.yml
name: CI
on: [pull_request]
jobs:
  test:            # this job name becomes the check name
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm test
```

خطوات الواجهة: `Settings → Branches → rule for main → Require status checks → search "test"`.

## جرّبه على GitHub (Try it on GitHub)

اعرض فحوصات هذا Repository في [Actions](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions) وإعدادات الحماية في [Settings → Branches](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/branches).

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| طلب فحص لا يعمل أبدًا على Pull Requests | Workflow يُشغّل على `push` فقط لا يبلّغ أبدًا على Pull Request، فينتظر الدمج إلى الأبد. |
| إعادة تسمية مهمة دون تحديث الحماية | الاسم المطلوب القديم لا يبلّغ أبدًا بعد. حدّث الاثنين في التغيير نفسه. |
| أسماء مهام Matrix | كل تركيبة Matrix اسم فحص منفصل. اطلب المهمة منها، أو أضف مهمة ملخص واحدة. |

## تمرين (Exercise)

في Repository اختباري، أضف Workflow بمهمة `test`، واطلبها على `main`، وافتح Pull Request يُفشل الاختبار. تأكد أن الدمج ممنوع، وأصلح الاختبار، وادمج.

## المصادر الرسمية (Official References)

- [GitHub Docs: About protected branches: require status checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-status-checks-before-merging)
- [GitHub Docs: Troubleshooting required status checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/troubleshooting-required-status-checks)

---

[⬅ السابق: Rulesets](76-rulesets.md) · [الفهرس](README.md) · [التالي: Merge Queue ➡](78-merge-queue.md)
