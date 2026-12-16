# Lesson 50: Secret Scanning

[النسخة العربية](../../ar/github/50-secret-scanning.md)

## What it is

**Secret scanning** searches your repository — including its history — for known patterns of leaked credentials such as API keys and tokens, and raises an alert when it finds one.

## Why you need it

- A leaked secret in a public repository can be found and abused within minutes.
- Alerts tell you exactly which secret, in which file and commit, so you can act fast.
- It complements push protection (next lesson), which tries to stop secrets before they land.

## Practical Example

1. In your repository, go to **Settings → Code security** and enable **Secret scanning** (availability depends on visibility and plan; it is free for public repositories).
2. When an alert appears under **Security → Secret scanning**, treat the secret as compromised: **revoke or rotate it first** at the provider.
3. Then remove it from the code and, if needed, from history; move the replacement into environment variables or a secrets manager.
4. Close the alert with an accurate reason: revoked, false positive, used in tests, or won't fix.

## UI Steps

1. Repository **Settings → Code security** → enable **Secret scanning**.
2. **Security → Secret scanning** → open an alert to see the secret type and location.
3. Revoke/rotate the credential, clean the code, then close the alert with a reason.

## Try it on GitHub

➡ [Open this guide repository's Security tab to find secret scanning](https://github.com/mubarak-saeed/git-github-guide-ar-en/security)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Deleting the line and thinking you are safe | The secret remains in history and may already be copied. Revoke/rotate it first. |
| Closing alerts as false positives to clear the list | Only close with a reason that is true; a real secret closed wrongly stays exploitable. |
| Committing the new secret in a config file | Use environment variables or GitHub Actions secrets, and keep real values out of the repository. |

## Exercise

1. Check whether secret scanning is enabled on a repository you own.
2. Read one alert (or the empty state) and note the closing reasons.
3. Audit your project for hard-coded credentials.

## Official References

- [About secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning)
- [Enabling secret scanning for your repository](https://docs.github.com/en/code-security/secret-scanning/enabling-secret-scanning-features/enabling-secret-scanning-for-your-repository)
- [Managing alerts from secret scanning](https://docs.github.com/en/code-security/secret-scanning/managing-alerts-from-secret-scanning/managing-alerts-from-secret-scanning)

---

[⬅ Previous: Security Tab](49-security-tab.md) · [Index](README.md) · [Next: Push Protection ➡](51-push-protection.md)
