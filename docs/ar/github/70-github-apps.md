# الدرس 70: GitHub Apps

[English version](../../en/github/70-github-apps.md)

## ما هو؟

GitHub App هو تكامل (Integration) بهوية خاصة به. تسجّل التطبيق مرة واحدة، ثم **تثبّته (Install)** على حسابات مستخدمين أو منظمات (Organizations) وRepositories مختارة. يطلب صلاحيات دقيقة (Fine-Grained Permissions) (مثل قراءة Issues وكتابة Pull Requests)، ويستقبل Webhooks، ويعمل باسم `your-app[bot]` باستخدام Tokens تثبيت قصيرة العمر (Installation Tokens) — لا باسم شخص.

## لماذا تحتاجه؟

- أتمتة المراجعات (Reviews) أو Labels أو الفحوصات (Checks) عبر Repositories كثيرة بأمان.
- منح تكامل ما الصلاحيات وRepositories التي يحتاجها فقط.
- استمرار الأتمتة عند تغيّر أعضاء الفريق، بخلاف Personal Token.

## مثال عملي خطوة خطوة (Practical Example)

1. حدّد الصلاحيات والأحداث الدقيقة أولًا؛ وابدأ بقراءة فقط حيثما أمكن.
2. سجّل التطبيق في إعدادات حسابك أو منظمتك (**Developer settings → GitHub Apps → New GitHub App**).
3. عيّن الصفحة الرئيسية ورابط Webhook، وأنشئ مفتاحًا خاصًا (Private Key)، وخزّنه كسر (Secret).
4. ثبّت التطبيق على Repository اختباري واحد فقط.
5. في كودك، وقّع JWT بالمفتاح الخاص، واستبدله بـInstallation Access Token، واستدعِ API بذلك Token.
6. تأكد أن الإجراءات تظهر باسم حساب Bot الخاص بالتطبيق، ثم وسّع التثبيت تدريجيًا.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Settings → Developer settings → GitHub Apps → New GitHub App`، ثم `Install App` على الحساب المختار. تدفق Token:

```text
private key → signed JWT → POST /app/installations/{id}/access_tokens
            → short-lived installation token → REST/GraphQL calls
```

## جرّبه على GitHub (Try it on GitHub)

اعرض تطبيقاتك المسجلة في [github.com/settings/apps](https://github.com/settings/apps). لفحص ما يستطيع تطبيق الوصول إليه في هذا Repository، يفتح Admin قسم [Settings → GitHub Apps](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/installations).

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| طلب كل الصلاحيات «احتياطًا» | الصلاحيات الواسعة تحوّل خطأ صغيرًا أو تسريبًا إلى حادث كبير. اطلب الحد الأدنى. |
| التعامل مع المفتاح الخاص (Private Key) كقيمة إعداد عادية | يستطيع انتحال شخصية التطبيق. خزّنه في مدير أسرار (Secret Manager) وغيّره إذا انكشف. |
| التثبيت على كل Repositories فورًا | ابدأ بـRepository اختباري واحد، وتحقق من السلوك، ثم توسّع. |

## تمرين (Exercise)

سجّل GitHub App مؤقتًا بصلاحية **Issues** للقراءة فقط وبدون Webhook، وثبّته على Repository اختباري، واسرد ما يستطيع التثبيت الوصول إليه. احذف التطبيق بعد ذلك.

## المصادر الرسمية (Official References)

- [GitHub Docs: About creating GitHub Apps](https://docs.github.com/en/apps/creating-github-apps/about-creating-github-apps/about-creating-github-apps)
- [GitHub Docs: Registering a GitHub App](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app)
- [GitHub Docs: Differences between GitHub Apps and OAuth apps](https://docs.github.com/en/apps/creating-github-apps/about-creating-github-apps/differences-between-github-apps-and-oauth-apps)

---

[⬅ السابق: Webhooks](69-webhooks.md) · [الفهرس](README.md) · [التالي: OAuth Apps ➡](71-oauth-apps.md)
