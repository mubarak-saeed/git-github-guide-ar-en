# الدرس 61: Dev Containers

[English version](../../en/github/61-dev-containers.md)

## ما هو؟

إعداد حاوية التطوير (Dev container configuration) (`.devcontainer/devcontainer.json`) يصف بيئة تطوير Repository: الصورة الأساسية (Base image)، والأدوات والميزات المراد تثبيتها، والمنافذ المراد تمريرها، والأوامر المراد تشغيلها بعد الإنشاء. يستخدمه Codespaces وVS Code لبناء بيئات متطابقة.

## لماذا تحتاجه؟

- يحصل المساهمون الجدد على إعداد عامل بضغطة واحدة بدل README طويل من خطوات التثبيت.
- نسخ الأدوات مثبّتة في الـRepository، منهية انحراف «يعمل على جهازي».
- التعريف نفسه يعمل في Codespaces ومحليًا مع إضافة Dev Containers.

## مثال عملي خطوة خطوة (Practical Example)

1. في الـRepository عندك، أنشئ `.devcontainer/devcontainer.json` بالمثال أدناه.
2. اعمل له Commit، ثم أنشئ Codespace؛ يبني GitHub البيئة من إعدادك.
3. عدّل الميزات (مثل Node أو Python أو GitHub CLI) و`postCreateCommand` لتثبيت اعتماديات المشروع.
4. عندما تغيّر الإعداد، أعد بناء الـCodespace حتى يسري التعريف الجديد.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```json
{
  "name": "Guide dev container",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/devcontainers/features/node:1": {},
    "ghcr.io/devcontainers/features/github-cli:1": {}
  },
  "forwardPorts": [3000],
  "postCreateCommand": "npm install"
}
```

أبقِ `postCreateCommand` سريعًا وقابلًا لإعادة التشغيل بأمان (Idempotent): فهو يعمل على كل Codespace جديد.

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح Repository هذا الدليل، حيث تستطيع إضافة مجلد .devcontainer](https://github.com/mubarak-saeed/git-github-guide-ar-en)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| صورة ضخمة فيها كل شيء مثبّت | البناء البطيء يثني عن الاستخدام. ابدأ من أساس صغير وأضف الميزات اللازمة فقط. |
| أسرار مخبوزة في الصورة أو الإعداد | مرّر الأسرار عبر أسرار Codespaces أو متغيرات البيئة، لا ملف JSON أبدًا. |
| نسيان إعادة البناء بعد تحرير الإعداد | الـCodespaces الموجودة تبقي البيئة القديمة حتى إعادة البناء. |

## تمرين (Exercise)

1. أضف `devcontainer.json` بسيطًا إلى Repository اختباري.
2. أنشئ Codespace وتحقق أن أدوات ميزاتك موجودة.
3. أضف `postCreateCommand` وأعد البناء لتراه يعمل.

## المصادر الرسمية (Official References)

- [Introduction to dev containers](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers)
- [Creating a dev container configuration](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/creating-a-dev-container-configuration)
- [Adding features to a devcontainer file](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/adding-features-to-a-devcontainer-file)

---

[⬅ السابق: Codespaces](60-codespaces.md) · [الفهرس](README.md) · [التالي: Copilot ➡](62-copilot.md)
