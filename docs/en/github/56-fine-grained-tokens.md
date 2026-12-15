# Lesson 56: Fine-grained Tokens

[النسخة العربية](../../ar/github/56-fine-grained-tokens.md)

## What it is

A **fine-grained personal access token** authenticates scripts and tools to the GitHub API with narrowly scoped access: you choose the resource owner, specific repositories, exact permissions, and an expiry date. It replaces broad classic tokens for most uses.

## Why you need it

- Least privilege: a leaked token can only do what you explicitly allowed.
- Expiry dates limit how long a forgotten token stays dangerous.
- Organization owners can require approval and set maximum lifetimes.

## Practical Example

1. Go to **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.
2. Name it after its purpose, set a short expiration, and choose the resource owner.
3. Select only the repositories it needs and grant the minimum permissions (for example, read-only **Contents**).
4. Generate it, copy it once into a secret manager or environment variable, and test it with the API call below.

## Commands

```bash
# Test a token without printing it (paste it when prompted by your shell tooling)
export GH_TOKEN="<your-token>"
gh api user --jq .login

# Or call the REST API directly
curl -H "Authorization: Bearer $GH_TOKEN" https://api.github.com/user
```

Never commit a token to a repository; secret scanning (lesson 50) exists because people do.

## Try it on GitHub

➡ [Create a fine-grained token](https://github.com/settings/personal-access-tokens/new)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Granting all repositories and write permissions "just in case" | Scope to the exact repositories and read-only permissions the task needs. |
| Setting no expiration | Choose the shortest practical lifetime and rotate before it expires. |
| Pasting the token into code, issues, or chat | Store it in a secret manager or environment variable; if it leaks, revoke it immediately in settings. |

## Exercise

1. Create a fine-grained token limited to one repository with read-only access.
2. Use it to call `gh api user` and confirm it works.
3. Revoke it and confirm the same call now fails.

## Official References

- [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- [About authentication to GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github)

---

[⬅ Previous: Security Advisories](55-security-advisories.md) · [Index](README.md) · [Next: SSH Keys ➡](57-ssh-keys.md)
