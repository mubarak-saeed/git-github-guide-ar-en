# Lesson 71: OAuth Apps

[النسخة العربية](../../ar/github/71-oauth-apps.md)

## What it is

An OAuth App lets a user sign in with GitHub and authorize your application to act **on their behalf**. The app redirects the user to GitHub, receives a temporary code at its callback URL, exchanges it (with its client secret) for an access token, and calls the API as that user. Permissions come from OAuth **scopes** such as `read:user` or `repo`, which are broader than a GitHub App's fine-grained permissions.

## Why you need it

- Add "Sign in with GitHub" to a website.
- Let users connect their own repositories to your tool.
- Act for a specific user, with their consent, rather than as a bot.

## Practical Example

1. Register the app under **Settings → Developer settings → OAuth Apps**, with the exact callback URL.
2. Redirect the user to GitHub's authorize URL with your client ID, requested scopes, and a random `state` value.
3. On callback, verify `state`, then exchange the code for a token from your server using the client secret.
4. Call `GET /user` with the token to confirm who authorized you.
5. Request the smallest scopes that work, and let users revoke access from their settings.

## Commands and UI Steps

UI steps: `Settings → Developer settings → OAuth Apps → New OAuth App`. Authorization flow:

```text
Your site → github.com/login/oauth/authorize?client_id=...&scope=read:user&state=...
          → callback with ?code=...&state=...
Your server → POST github.com/login/oauth/access_token (code + client secret)
          → access token → api.github.com as the user
```

## Try it on GitHub

Manage your OAuth Apps at [github.com/settings/developers](https://github.com/settings/developers). Compare with lesson 70 before choosing: new integrations usually fit a GitHub App better.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Exchanging the code in the browser | The client secret must stay on your server. Anything shipped to the browser is public. |
| Asking for the `repo` scope by default | It grants broad access to private repositories. Start with `read:user` or `public_repo` if that suffices. |
| Skipping the `state` check | Without it, your callback can be tricked into accepting someone else's authorization (CSRF). |

## Exercise

Register a test OAuth App with callback `http://localhost:3000/callback`, walk through the authorize redirect with scope `read:user`, and identify where the code, `state`, and token each appear. Do not commit the client secret.

## Official References

- [GitHub Docs: Creating an OAuth app](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/creating-an-oauth-app)
- [GitHub Docs: Authorizing OAuth apps](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps)
- [GitHub Docs: Scopes for OAuth apps](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps)

---

[⬅ Previous: GitHub Apps](70-github-apps.md) · [Index](README.md) · [Next: Models & MCP ➡](72-models-and-mcp.md)
