# الدرس 22: GitHub Actions

[English version](../../en/github/22-github-actions.md)

## ما هو؟

**GitHub Actions** منصة GitHub للأتمتة وCI/CD. تصف مهام آلية في ملفات YAML تحت `.github/workflows/`؛ يشغّلها GitHub على أجهزة افتراضية مستضافة (أو Runners خاصة بك) عندما تحدث أحداث — Push أو Pull Request أو جدول (Schedule) أو تشغيل يدوي. مهام نموذجية: تشغيل اختبارات، وLinting، وبناء Releases، والنشر. الـWorkflow يحتوي Jobs، والـJobs تحتوي Steps، والـSteps تشغّل أوامر Shell أو Actions قابلة لإعادة الاستخدام من Marketplace.

## لماذا تحتاجه؟

- كل Push وPull Request يُختبَر تلقائيًا، ملتقطًا الكسر قبل الدمج.
- العمل المتكرر — عمليات بناء، Releases، عمليات نشر، فحوصات مجدولة — يعمل دون جهد بشري.
- الأتمتة تعيش في الـRepository بجانب الكود، ذات إصدارات ومراجعة مثل كل شيء آخر.

## مثال عملي خطوة خطوة (Practical Example)

1. في Repository الخاص بك، أنشئ الملف `.github/workflows/ci.yml`.
2. عرّف Workflow يُشغَّل عند Push إلى `main` وعند Pull Requests، ويسحب الكود (Checkout)، ويشغّل أمر الاختبار الخاص بك.
3. اعمل Commit وPush؛ افتح تبويب **Actions** في الـRepository لتشاهد التشغيل يبدأ.
4. اضغط التشغيل لترى كل Job وStep، مع سجلات كاملة؛ علامة خضراء تعني نجاحًا، وX حمراء تعني فشلًا.
5. افتح Pull Request ولاحظ الفحوصات نفسها تظهر في صندوق دمجه؛ حماية الـBranch تستطيع اشتراط نجاحها قبل الدمج.

## أوامر / خطوات الواجهة (Commands / UI Steps)

Workflow بسيط، `.github/workflows/ci.yml`:

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run tests
        run: |
          echo "Replace with your real test command"
          # npm test   /   pytest   /   go test ./...
```

```bash
# Inspect workflow runs with the GitHub CLI
gh run list
gh run view --log-failed
gh workflow list
```

| المفهوم | المعنى |
|---|---|
| Workflow | ملف YAML واحد في `.github/workflows/` |
| Event | ما يشغّله: `push`، `pull_request`، `schedule`، … |
| Job | مجموعة Steps تعمل على جهاز واحد |
| Step | أمر واحد أو Action قابل لإعادة الاستخدام واحد |
| Runner | الجهاز المنفّذ للـJob (`ubuntu-latest`، …) |

## جرّبه على GitHub (Try it on GitHub)

شاهد تشغيلات Workflow هذا الدليل نفسها في تبويب Actions الخاص به: [Actions](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions). في Repository الخاص بك، التبويب نفسه هو `https://github.com/OWNER/REPO/actions`.

## أخطاء شائعة (Common Mistakes)

- **ملف Workflow في مكان خاطئ:** يجب أن يعيش في `.github/workflows/` على الـBranch المختبَر، بامتداد `.yml` أو `.yaml`.
- **أخطاء مسافة بادئة في YAML:** Actions صارم بشأن المسافات؛ سطر غير محاذى يستطيع تعطيل Workflow بصمت.
- **Actions طرف ثالث غير مثبّتة:** ثبّت الـActions على إصدار (أو SHA Commit كامل لـWorkflows حساسة) حتى لا تفاجئك التحديثات.
- **وضع أسرار في YAML:** استخدم أسرار Repository أو Environment (درس لاحق)، لا Tokens حرفية أبدًا.
- **Jobs تنجح محليًا لكن تفشل في CI:** يبدأ CI من جهاز نظيف؛ التبعيات المفقودة أو افتراضات البيئة تظهر هناك أولًا.
- **تجاهل فحوصات حمراء:** Workflow فاشل يدمج الجميع متجاوزين إياه لا يقدّم حماية إطلاقًا.

## تمرين (Exercise)

1. أضف `ci.yml` البسيط أعلاه إلى Repository تمرين، مستبدلًا الـEcho بأمر حقيقي.
2. ادفع وشاهد التشغيل في تبويب **Actions**؛ افتح سجلات كل Step.
3. اكسر الأمر عمدًا (مثل `exit 1`)، وادفع، ولاحظ الفشل، ثم أصلحه.

## المصادر الرسمية (Official References)

- [GitHub Docs: Understand GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [GitHub Docs: Quickstart for GitHub Actions](https://docs.github.com/en/actions/get-started/quickstart)
- [GitHub Docs: Workflow syntax for GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

---

[⬅ السابق: Saved Replies](21-saved-replies.md) · [الفهرس](README.md) · [التالي: Workflows ➡](23-workflows.md)
