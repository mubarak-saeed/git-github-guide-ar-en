# Lesson 68: REST API & GraphQL API

[النسخة العربية](../../ar/github/68-rest-api-and-graphql-api.md)

## What it is

GitHub offers two APIs. The **REST API** exposes resources at URLs such as `/repos/{owner}/{repo}/issues`, using HTTP methods (`GET`, `POST`, `PATCH`, `DELETE`). The **GraphQL API** has one endpoint, `/graphql`, where you send a query naming exactly the fields you want, including nested data in a single request. Both require authentication for most operations and enforce rate limits.

## Why you need it

- Automate reports, labels, releases, and repository checks.
- Build integrations that react to issues and pull requests.
- Fetch precisely the data a dashboard needs, in fewer requests with GraphQL.

## Practical Example

1. Read this repository with a public REST request (no token needed for public data).
2. Notice the JSON fields and the rate-limit headers in the response.
3. Create a fine-grained token with read-only access for authenticated calls, and send it in the `Authorization: Bearer` header — never in the URL.
4. Open the GraphQL Explorer, run a query for this repository's name and open issues, and compare the shape with REST.
5. Handle pagination: REST uses `Link` headers, GraphQL uses cursors (`pageInfo` / `after`).

## Commands and UI Steps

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

## Try it on GitHub

Open the REST result for [this repository](https://api.github.com/repos/mubarak-saeed/git-github-guide-ar-en) in your browser, then run the query above in the [GraphQL Explorer](https://docs.github.com/en/graphql/overview/explorer).

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Ignoring rate limits | Check `X-RateLimit-Remaining` (REST) or the `rateLimit` field (GraphQL), cache responses, and use conditional requests. |
| Putting tokens in URLs or code | Tokens belong in headers and secret storage. A leaked token must be revoked, not just deleted from the file. |
| Fetching everything, then filtering locally | Use query parameters, search endpoints, or a precise GraphQL query instead. |

## Exercise

Use REST to list this repository's five most recent open issues, then write a GraphQL query that returns the same titles. Note one field GraphQL gave you in a single request that REST would need another call for.

## Official References

- [GitHub Docs: REST API documentation](https://docs.github.com/en/rest)
- [GitHub Docs: GraphQL API documentation](https://docs.github.com/en/graphql)
- [GitHub Docs: Rate limits for the REST API](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)

---

[⬅ Previous: GitHub CLI](67-github-cli.md) · [Index](README.md) · [Next: Webhooks ➡](69-webhooks.md)
