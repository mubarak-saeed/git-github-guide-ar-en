# Lesson 70: GitHub Apps

[النسخة العربية](../../ar/github/70-github-apps.md)

## What it is

A GitHub App is an integration with its own identity. You register the app once, then **install** it on selected user or organization accounts and repositories. It requests fine-grained permissions (for example, read issues, write pull requests), receives webhooks, and acts as `your-app[bot]` using short-lived installation tokens — not as a person.

## Why you need it

- Automate reviews, labels, or checks across many repositories safely.
- Give an integration only the permissions and repositories it needs.
- Keep automation working when team members change, unlike a personal token.

## Practical Example

1. Decide the exact permissions and events first; start read-only where possible.
2. Register the app under your account or organization settings (**Developer settings → GitHub Apps → New GitHub App**).
3. Set the homepage and webhook URL, generate a private key, and store it as a secret.
4. Install the app on one test repository only.
5. In your code, sign a JWT with the private key, exchange it for an installation access token, and call the API with that token.
6. Confirm actions appear as the app's bot account, then widen the installation gradually.

## Commands and UI Steps

UI steps: `Settings → Developer settings → GitHub Apps → New GitHub App`, then `Install App` on the chosen account. Token flow:

```text
private key → signed JWT → POST /app/installations/{id}/access_tokens
            → short-lived installation token → REST/GraphQL calls
```

## Try it on GitHub

See your registered apps at [github.com/settings/apps](https://github.com/settings/apps). To inspect what an app can access in this repository, an admin opens [Settings → GitHub Apps](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/installations).

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Requesting every permission "just in case" | Broad permissions turn a small bug or leak into a large incident. Request the minimum. |
| Treating the private key like a normal config value | It can impersonate the app. Store it in a secret manager and rotate it if exposed. |
| Installing on all repositories immediately | Start with one test repository, verify behavior, then expand. |

## Exercise

Register a throwaway GitHub App with read-only **Issues** permission and no webhook, install it on a test repository, and list what the installation can access. Delete the app afterwards.

## Official References

- [GitHub Docs: About creating GitHub Apps](https://docs.github.com/en/apps/creating-github-apps/about-creating-github-apps/about-creating-github-apps)
- [GitHub Docs: Registering a GitHub App](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app)
- [GitHub Docs: Differences between GitHub Apps and OAuth apps](https://docs.github.com/en/apps/creating-github-apps/about-creating-github-apps/differences-between-github-apps-and-oauth-apps)

---

[⬅ Previous: Webhooks](69-webhooks.md) · [Index](README.md) · [Next: OAuth Apps ➡](71-oauth-apps.md)
