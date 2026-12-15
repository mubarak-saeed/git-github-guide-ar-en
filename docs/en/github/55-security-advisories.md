# Lesson 55: Security Advisories

[النسخة العربية](../../ar/github/55-security-advisories.md)

## What it is

A **repository security advisory** is a private workspace where maintainers prepare a fix and disclosure for a vulnerability, then publish it so users know which versions are affected and which release fixes it. Published advisories can receive a CVE ID and feed the GitHub Advisory Database.

## Why you need it

- It coordinates the fix, the patched release, and the public announcement.
- Dependabot uses advisory data to alert downstream users automatically.
- A temporary private fork lets collaborators develop the fix without exposing it.

## Practical Example

1. Go to **Security → Advisories → New draft security advisory** (or start from a private vulnerability report).
2. Fill in the summary, affected versions, patched versions, severity, and description.
3. Optionally create a temporary private fork to develop and test the fix with collaborators.
4. Publish the advisory together with the patched release, and request a CVE ID if appropriate.

## UI Steps

1. Repository → **Security → Advisories** → **New draft security advisory**.
2. Describe impact, affected and patched versions, and workarounds.
3. Develop the fix (optionally in the temporary private fork), release it, then **Publish advisory**.

## Try it on GitHub

➡ [Open this guide repository's advisories](https://github.com/mubarak-saeed/git-github-guide-ar-en/security/advisories)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Publishing the advisory before a fix is available | Users learn about the flaw with no upgrade path. Coordinate advisory and patched release. |
| Vague affected-version ranges | State exact affected and patched versions so Dependabot and users can act correctly. |
| Forgetting downstream users | A clear advisory is what triggers alerts in dependent projects; write it for them. |

## Exercise

1. Open the advisories page of a repository you own.
2. Create a draft advisory for a fictional issue and fill every field, then delete the draft.
3. Find one published advisory in the GitHub Advisory Database and note its structure.

## Official References

- [About repository security advisories](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/about-repository-security-advisories)
- [Creating a repository security advisory](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/creating-a-repository-security-advisory)
- [About the GitHub Advisory Database](https://docs.github.com/en/code-security/security-advisories/global-security-advisory-database/about-the-github-advisory-database)

---

[⬅ Previous: Private Vulnerability Reporting](54-private-vulnerability-reporting.md) · [Index](README.md) · [Next: Fine-grained Tokens ➡](56-fine-grained-tokens.md)
