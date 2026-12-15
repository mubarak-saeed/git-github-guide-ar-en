# Lesson 49: Security Tab

[النسخة العربية](../../ar/github/49-security-tab.md)

## What it is

The **Security tab** is a repository's home for security features: security policy, Dependabot alerts, code scanning and secret scanning alerts, security advisories, and reporting options. What appears depends on the repository and plan.

## Why you need it

- It centralizes vulnerabilities and alerts instead of scattering them across settings.
- Maintainers can triage and fix issues from one place.
- Visitors can find how to report a vulnerability responsibly.

## Practical Example

1. Open a repository you maintain and click **Security**.
2. Review the overview: which features are enabled, and any open alerts by severity.
3. Add a `SECURITY.md` policy if none exists, so reporters know the process (see lesson 42).
4. Enable the features you need — for example Dependabot alerts and secret scanning — from the overview or **Settings → Code security**.

## UI Steps

1. Repository → **Security** → review the overview and open alerts.
2. **Security → Policy** to view or create the security policy.
3. Repository **Settings → Code security** to enable or disable features.

## Try it on GitHub

➡ [Open this guide repository's Security tab](https://github.com/mubarak-saeed/git-github-guide-ar-en/security)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Ignoring the tab until an incident | Check open alerts regularly; many fixes are one dependency update away. |
| Assuming every feature is on by default | Availability varies by visibility and plan. Verify each feature's status in the overview. |
| Publishing vulnerability details in a public issue | Use private reporting or advisories instead (lessons 54–55). |

## Exercise

1. Open the Security tab of a repository you own.
2. List which features are enabled and which are not.
3. Enable one missing feature that fits your project.

## Official References

- [GitHub security features](https://docs.github.com/en/code-security/getting-started/github-security-features)
- [About the security overview](https://docs.github.com/en/code-security/security-overview/about-security-overview)
- [Enabling security features](https://docs.github.com/en/code-security/getting-started/enabling-security-features)

---

[⬅ Previous: Contribution Graph](48-contribution-graph.md) · [Index](README.md) · [Next: Secret Scanning ➡](50-secret-scanning.md)
