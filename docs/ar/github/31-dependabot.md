# الدرس 31: Dependabot

[English version](../../en/github/31-dependabot.md)

## ما هو؟

Dependabot يراقب الاعتماديات (Dependencies) التي يعلنها مشروعك (في ملفات مثل `package.json` أو `requirements.txt`). يستطيع تنبيهك إلى الثغرات المعروفة (Vulnerabilities)، وفتح Pull Requests تصلحها، و— بملف إعدادات — فتح Pull Requests دورية لتحديث النسخ وفق جدولة.

## لماذا تحتاجه؟

- الاعتماديات القديمة هي المصدر الأكثر شيوعًا للثغرات المعروفة.
- تصل Pull Requests التحديث مع سجلات التغييرات (Changelogs)، جاهزة للمراجعة والاختبار في CI.
- التحديثات الصغيرة المتكررة أكثر أمانًا من ترقية ضخمة واحدة لاحقًا.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: فعّل التنبيهات

في **Settings → Advanced Security** (أو تبويب **Security**)، فعّل تنبيهات Dependabot وتحديثات الأمان (Security Updates).

### الخطوة 2: أضف ملف الإعدادات

أنشئ `.github/dependabot.yml` يسرد كل نظام حزم (Package Ecosystem) وجدولة.

### الخطوة 3: راجِع الـPull Requests

يفتح Dependabot طلبات تحديث؛ دع CI يعمل، واقرأ ملاحظات الإصدار (Release Notes)، ثم اعمل Merge.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```yaml
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: "npm"
    directory: "/"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 5
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
```

تضمين نظام `github-actions` يُبقي الـActions في الـWorkflows عندك محدّثة أيضًا.

## جرّبه على GitHub (Try it on GitHub)

[تنبيهات Dependabot في هذا الـRepository](https://github.com/mubarak-saeed/git-github-guide-ar-en/security/dependabot)

## أخطاء شائعة (Common Mistakes)

- تفعيل تحديثات النسخ دون التنبيهات، فلا تُعلَّم النسخ ذات الثغرات أبدًا.
- عمل Merge لطلبات التحديث دون CI، فيتحول تحديث مؤتمت إلى كسر مؤتمت.
- تعيين المجلد (Directory) خطأً في Monorepo، فلا يجد Dependabot شيئًا بصمت.

## تمرين (Exercise)

1. أضف `dependabot.yml` لنظام الحزم الرئيسي عندك ولـ`github-actions`.
2. انتظر أول Pull Request تحديث (أو شغّله يدويًا) وراجِعه.

## المصادر الرسمية (Official References)

- [About Dependabot version updates](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/about-dependabot-version-updates)
- [Configuration options for the dependabot.yml file](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file)
- [About Dependabot alerts](https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts)

---

[⬅ السابق: Secrets & Variables](30-secrets-and-variables.md) · [الفهرس](README.md) · [التالي: CodeQL ➡](32-codeql.md)
