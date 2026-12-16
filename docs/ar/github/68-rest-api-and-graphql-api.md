# الدرس 68: REST API & GraphQL API

[English version](../../en/github/68-rest-api-and-graphql-api.md)

## ما هو؟

يقدّم GitHub واجهتين برمجيتين (APIs). **REST API** يعرض الموارد (Resources) عند روابط مثل `/repos/{owner}/{repo}/issues`، باستخدام طرق HTTP (`GET` و`POST` و`PATCH` و`DELETE`). أما **GraphQL API** فله نقطة نهاية (Endpoint) واحدة `/graphql`، ترسل إليها استعلامًا (Query) يسمّي الحقول التي تريدها بالضبط، بما فيها البيانات المتداخلة في طلب واحد. كلاهما يتطلب مصادقة (Authentication) لمعظم العمليات ويفرض حدود معدل (Rate Limits).

## لماذا تحتاجه؟

- أتمتة التقارير وLabels وReleases وفحوصات Repository.
- بناء تكاملات (Integrations) تتفاعل مع Issues وPull Requests.
- جلب البيانات التي تحتاجها لوحة معلومات (Dashboard) بدقة، وبطلبات أقل مع GraphQL.

## مثال عملي خطوة خطوة (Practical Example)

1. اقرأ هذا Repository بطلب REST عام (لا حاجة إلى Token للبيانات العامة).
2. لاحظ حقول JSON وترويسات حد المعدل (Rate-Limit Headers) في الاستجابة.
3. أنشئ Fine-Grained Token بصلاحية قراءة فقط للاستدعاءات المُصادقة، وأرسله في ترويسة `Authorization: Bearer` — لا في الرابط أبدًا.
4. افتح GraphQL Explorer، ونفّذ استعلامًا عن اسم هذا Repository وIssues المفتوحة، وقارن الشكل مع REST.
5. تعامل مع تقسيم الصفحات (Pagination): REST يستخدم ترويسات `Link`، وGraphQL يستخدم المؤشرات (Cursors) (`pageInfo` / `after`).

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
# REST: public repository data
curl -L -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/mubarak-saeed/git-github-guide-ar-en

# REST with a token (keep the token out of code and history)
curl -L -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer $GITHUB_TOKEN" \
  "https://api.github.com/repos/mubarak-saeed/git-github-guide-ar-en/issues?state=open&per_page=5"
```

```graphql
query {
  repository(owner: "mubarak-saeed", name: "git-github-guide-ar-en") {
    name
    issues(states: OPEN, first: 5) { nodes { number title } }
  }
}
```

## جرّبه على GitHub (Try it on GitHub)

افتح نتيجة REST لـ[هذا Repository](https://api.github.com/repos/mubarak-saeed/git-github-guide-ar-en) في متصفحك، ثم نفّذ الاستعلام أعلاه في [GraphQL Explorer](https://docs.github.com/en/graphql/overview/explorer).

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| تجاهل حدود المعدل (Rate Limits) | تحقق من `X-RateLimit-Remaining` (REST) أو حقل `rateLimit` (GraphQL)، وخزّن الاستجابات مؤقتًا (Cache)، واستخدم الطلبات المشروطة (Conditional Requests). |
| وضع Tokens في الروابط أو الكود | مكان Tokens هو الترويسات (Headers) وتخزين الأسرار (Secret Storage). Token المسرّب يجب إلغاؤه (Revoke)، لا مجرد حذفه من الملف. |
| جلب كل شيء ثم التصفية محليًا | استخدم معلمات الاستعلام (Query Parameters) أو نقاط نهاية البحث (Search Endpoints) أو استعلام GraphQL دقيقًا بدلًا من ذلك. |

## تمرين (Exercise)

استخدم REST لسرد أحدث خمس Issues مفتوحة في هذا Repository، ثم اكتب استعلام GraphQL يعيد العناوين نفسها. لاحظ حقلًا واحدًا أعطاك إياه GraphQL في طلب واحد بينما يحتاج REST إلى استدعاء آخر له.

## المصادر الرسمية (Official References)

- [GitHub Docs: REST API documentation](https://docs.github.com/en/rest)
- [GitHub Docs: GraphQL API documentation](https://docs.github.com/en/graphql)
- [GitHub Docs: Rate limits for the REST API](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)

---

[⬅ السابق: GitHub CLI](67-github-cli.md) · [الفهرس](README.md) · [التالي: Webhooks ➡](69-webhooks.md)
