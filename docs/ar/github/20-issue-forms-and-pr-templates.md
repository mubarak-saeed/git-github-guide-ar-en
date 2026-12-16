# الدرس 20: Issue Forms & PR Templates

[English version](../../en/github/20-issue-forms-and-pr-templates.md)

## ما هو؟

**Issue Forms** و**Pull Request Templates** ملفات في مجلد `.github/` تهيكل مسبقًا Issues وPull Requests جديدة. Issue Form (YAML) يعرض حقولًا — قوائم منسدلة، مربعات تحقق، مناطق نص مطلوبة — حتى تصل بلاغات الأخطاء بخطوات إعادة إنتاج وتفاصيل بيئة بدل "it doesn't work". Pull Request Template (Markdown) يملأ الوصف مسبقًا بأقسام مثل الملخص والاختبار وقائمة تحقق. يمكن عرض Issue Templates متعددة عبر منتقي قوالب (Template Chooser).

## لماذا تحتاجه؟

- بلاغات كاملة من البداية: جولات أقل لطلب تفاصيل مفقودة.
- أوصاف Pull Request متسقة يستطيع المراجعون مسحها بسرعة.
- الحقول المطلوبة وقوائم التحقق تفرض معايير المشروع تلقائيًا.

## مثال عملي خطوة خطوة (Practical Example)

1. أنشئ `.github/ISSUE_TEMPLATE/bug_report.yml` يعرّف نموذجًا بحقول مطلوبة للوصف وخطوات إعادة الإنتاج والسلوك المتوقع؛ اضبط `labels: ["bug"]` حتى تُوسم البلاغات الجديدة تلقائيًا.
2. اختياريًا أضف `.github/ISSUE_TEMPLATE/config.yml` لتخصيص المنتقي، مثل ربط الأسئلة بـDiscussions بدل Issues.
3. أنشئ `.github/pull_request_template.md` بأقسام للملخص والـIssue ذي الصلة والاختبار وقائمة تحقق.
4. اعمل Commit لكليهما إلى الـDefault Branch.
5. اضغط **New issue** واختر نموذج بلاغ الخطأ؛ ثم افتح Pull Request تجريبيًا وتأكد أن القالب يملأ وصفه مسبقًا.

## أوامر / خطوات الواجهة (Commands / UI Steps)

Issue Form بسيط، `.github/ISSUE_TEMPLATE/bug_report.yml`:

```yaml
name: Bug report
description: Report something that is not working
title: "[Bug]: "
labels: ["bug"]
body:
  - type: textarea
    id: description
    attributes:
      label: What happened?
    validations:
      required: true
  - type: textarea
    id: steps
    attributes:
      label: Steps to reproduce
      placeholder: 1. Go to ... 2. Click ... 3. See error
    validations:
      required: true
```

Pull Request Template بسيط، `.github/pull_request_template.md`:

```markdown
## Summary

<!-- What changed and why? -->

## Related issue

Fixes #

## Testing

- [ ] Tests pass locally
- [ ] Manually verified the change
```

## جرّبه على GitHub (Try it on GitHub)

افتح منتقي Issue جديد في هذا الدليل لترى كيف تقدّم القوالب نفسها: [New issue](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues/new/choose). في Repository الخاص بك، الصفحة نفسها هي `https://github.com/OWNER/REPO/issues/new/choose`.

## أخطاء شائعة (Common Mistakes)

- **قوالب على Branch غير افتراضي:** يقرؤها GitHub من الـDefault Branch؛ ادمجها هناك أولًا.
- **نماذج طويلة جدًا لا يكملها أحد:** اسأل فقط عن معلومات تستخدمها فعلًا في الفرز.
- **YAML غير صالح:** خطأ مسافة بادئة واحد يكسر النموذج بصمت؛ تحقق قبل عمل Commit.
- **نسيان إعداد منتقي القوالب:** دون `config.yml`، تبقى الـIssues الفارغة متاحة، وهو ما قد تريده أو لا.
- **قوائم تحقق يتجاهلها المراجعون:** أبقِ عناصر Pull Request Template قليلة وذات معنى.

## تمرين (Exercise)

1. في Repository للتمرين، أضف Issue Form لبلاغ خطأ بحقلين مطلوبين وLabel `bug` تلقائي.
2. أضف Pull Request Template بقسمي Summary وTesting.
3. افتح Issue تجريبيًا عبر النموذج وPull Request تجريبيًا، وتأكد أن كليهما مهيكل مسبقًا كما صُمم.

## المصادر الرسمية (Official References)

- [GitHub Docs: Configuring issue templates for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)
- [GitHub Docs: Syntax for issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms)
- [GitHub Docs: Creating a pull request template for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)

---

[⬅ السابق: Labels](19-labels.md) · [الفهرس](README.md) · [التالي: Saved Replies ➡](21-saved-replies.md)
