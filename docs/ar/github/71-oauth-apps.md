# الدرس 71: OAuth Apps

[English version](../../en/github/71-oauth-apps.md)

## ما هو؟

OAuth App يتيح للمستخدم تسجيل الدخول بـGitHub وتفويض تطبيقك للعمل **نيابة عنه**. يعيد التطبيق توجيه المستخدم إلى GitHub، ويستقبل رمزًا مؤقتًا (Code) عند Callback URL، ويستبدله (باستخدام Client Secret) بـAccess Token، ويستدعي API باسم ذلك المستخدم. تأتي الصلاحيات من نطاقات OAuth (**Scopes**) مثل `read:user` أو `repo`، وهي أوسع من صلاحيات GitHub App الدقيقة.

## لماذا تحتاجه؟

- إضافة «Sign in with GitHub» إلى موقع.
- السماح للمستخدمين بربط Repositories الخاصة بهم بأداتك.
- العمل باسم مستخدم محدد، وبموافقته، بدلًا من Bot.

## مثال عملي خطوة خطوة (Practical Example)

1. سجّل التطبيق في **Settings → Developer settings → OAuth Apps**، مع Callback URL الدقيق.
2. وجّه المستخدم إلى رابط التفويض (Authorize URL) في GitHub مع Client ID والنطاقات (Scopes) المطلوبة وقيمة `state` عشوائية.
3. عند Callback، تحقق من `state`، ثم استبدل Code بـToken من خادمك باستخدام Client Secret.
4. استدعِ `GET /user` بـToken للتأكد ممن فوّضك.
5. اطلب أصغر نطاقات تعمل، واسمح للمستخدمين بإلغاء الوصول من إعداداتهم.

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Settings → Developer settings → OAuth Apps → New OAuth App`. تدفق التفويض (Authorization Flow):

```text
Your site → github.com/login/oauth/authorize?client_id=...&scope=read:user&state=...
          → callback with ?code=...&state=...
Your server → POST github.com/login/oauth/access_token (code + client secret)
          → access token → api.github.com as the user
```

## جرّبه على GitHub (Try it on GitHub)

أدر OAuth Apps الخاصة بك في [github.com/settings/developers](https://github.com/settings/developers). قارن مع الدرس 70 قبل الاختيار: التكاملات الجديدة عادة يناسبها GitHub App أكثر.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| استبدال Code في المتصفح | يجب أن يبقى Client Secret على خادمك. أي شيء يُرسل إلى المتصفح عام. |
| طلب نطاق `repo` افتراضيًا | يمنح وصولًا واسعًا إلى Repositories الخاصة. ابدأ بـ`read:user` أو `public_repo` إذا كفى. |
| تخطّي فحص `state` | بدونه، يمكن خداع Callback لقبول تفويض شخص آخر (CSRF). |

## تمرين (Exercise)

سجّل OAuth App اختباريًا بـCallback هو `http://localhost:3000/callback`، وامشِ في إعادة توجيه التفويض بنطاق `read:user`، وحدّد أين يظهر كل من Code و`state` وToken. لا تضع Client Secret في Commit.

## المصادر الرسمية (Official References)

- [GitHub Docs: Creating an OAuth app](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/creating-an-oauth-app)
- [GitHub Docs: Authorizing OAuth apps](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps)
- [GitHub Docs: Scopes for OAuth apps](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps)

---

[⬅ السابق: GitHub Apps](70-github-apps.md) · [الفهرس](README.md) · [التالي: Models & MCP ➡](72-models-and-mcp.md)
