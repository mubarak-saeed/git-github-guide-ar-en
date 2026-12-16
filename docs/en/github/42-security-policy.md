# Lesson 42: SECURITY.md

[النسخة العربية](../../ar/github/42-security-policy.md)

## What it is

`SECURITY.md` is your security policy: which versions receive fixes and how to report a vulnerability privately instead of in a public issue. GitHub displays it under the **Security** tab, and it pairs well with private vulnerability reporting when enabled.

## Why you need it

- Researchers get a safe, private channel instead of public disclosure.
- Users can see which versions are still supported.
- It shows the project takes security seriously.

## Practical Example

### Step 1: Create the file

Add `SECURITY.md` in the root (GitHub also recognizes `docs/` and `.github/`).

### Step 2: State supported versions

A small table of versions and whether they receive security fixes.

### Step 3: Give a reporting path

An email address or, better, GitHub private vulnerability reporting if you enable it in settings.

## Markdown

```markdown
# Security Policy

## Supported versions

| Version | Supported |
| ------- | --------- |
| 2.x     | Yes       |
| 1.x     | No        |

## Reporting a vulnerability

Please report privately via the Security tab
(“Report a vulnerability”) instead of opening a public issue.
We aim to respond within 72 hours.
```

## Try it on GitHub

[Security policy of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/security/policy)

## Common Mistakes

- Asking for public issues about vulnerabilities, which exposes users before a fix exists.
- Promising response times you cannot meet.
- A supported-versions table that is never updated after a major release.

## Exercise

1. Write a `SECURITY.md` with supported versions and a private reporting path.
2. Open the Security tab and confirm the policy is displayed.

## Official References

- [Adding a security policy to your repository](https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository)
- [Configuring private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing/privately-reporting-a-security-vulnerability)

---

[⬅ Previous: CODE_OF_CONDUCT.md](41-code-of-conduct.md) · [Index](README.md) · [Next: FUNDING.yml ➡](43-funding-file.md)
