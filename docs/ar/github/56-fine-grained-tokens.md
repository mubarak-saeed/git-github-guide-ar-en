# الدرس 56: Fine-grained Tokens

[English version](../../en/github/56-fine-grained-tokens.md)

## ما هو؟

رمز الوصول الشخصي دقيق النطاق (Fine-grained personal access token) يصادق السكربتات والأدوات إلى GitHub API بوصول ضيّق النطاق: تختار مالك الموارد (Resource owner)، وRepositories محددة، وأذونات (Permissions) دقيقة، وتاريخ انتهاء. وهو يحل محل الرموز الكلاسيكية الواسعة (Classic tokens) لمعظم الاستخدامات.

## لماذا تحتاجه؟

- أقل امتياز (Least privilege): الرمز المسرّب لا يستطيع إلا ما سمحت به صراحة.
- تواريخ الانتهاء تحدّ من مدة بقاء رمز منسي خطيرًا.
- يستطيع مالكو المنظمات اشتراط الموافقة وتحديد حد أقصى للعمر.

## مثال عملي خطوة خطوة (Practical Example)

1. اذهب إلى **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.
2. سمِّه باسم غرضه، واضبط انتهاءً قصيرًا، واختر مالك الموارد.
3. اختر فقط الـRepositories التي يحتاجها وامنح الحد الأدنى من الأذونات (مثل **Contents** للقراءة فقط).
4. ولّده، وانسخه مرة واحدة إلى مدير أسرار أو متغير بيئة، واختبره باستدعاء API أدناه.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# Test a token without printing it (paste it when prompted by your shell tooling)
export GH_TOKEN=<redacted>
gh api user --jq .login

# Or call the REST API directly
curl -H "Authorization: Bearer $GH_TOKEN" https://api.github.com/user
```

لا تعمل Commit أبدًا لرمز في Repository؛ فحص الأسرار (الدرس 50) موجود لأن الناس يفعلون ذلك.

## جرّبه على GitHub (Try it on GitHub)

➡ [أنشئ رمزًا دقيق النطاق](https://github.com/settings/personal-access-tokens/new)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| منح كل الـRepositories وأذونات الكتابة «احتياطًا» | حدّد النطاق بالـRepositories بالضبط وأذونات القراءة فقط التي تحتاجها المهمة. |
| عدم ضبط انتهاء | اختر أقصر عمر عملي وبدّله قبل انتهائه. |
| لصق الرمز في الكود أو Issues أو المحادثة | خزّنه في مدير أسرار أو متغير بيئة؛ وإن تسرّب، ألغِه فورًا في الإعدادات. |

## تمرين (Exercise)

1. أنشئ رمزًا دقيق النطاق مقتصرًا على Repository واحد وبوصول قراءة فقط.
2. استخدمه لاستدعاء `gh api user` وتأكد أنه يعمل.
3. ألغِه وتأكد أن الاستدعاء نفسه يفشل الآن.

## المصادر الرسمية (Official References)

- [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- [About authentication to GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github)

---

[⬅ السابق: Security Advisories](55-security-advisories.md) · [الفهرس](README.md) · [التالي: SSH Keys ➡](57-ssh-keys.md)
