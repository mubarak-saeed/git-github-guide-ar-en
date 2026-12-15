# Lesson 32: CodeQL

[النسخة العربية](../../ar/github/32-codeql.md)

## What it is

CodeQL is GitHub's code-scanning engine. It builds a database from your code and runs queries that look for security problems — such as SQL injection or cross-site scripting — and reports them as alerts in the **Security** tab, with the data-flow path that makes the code vulnerable.

## Why you need it

- It finds vulnerability patterns that tests and linters miss.
- Alerts appear on pull requests, before vulnerable code merges.
- It is free for public repositories.

## Practical Example

### Step 1: Open code scanning setup

Go to **Settings → Advanced Security → Code scanning** (or **Security → Code scanning → Set up**).

### Step 2: Choose default setup

For supported languages, default setup needs no workflow file; GitHub manages the analysis.

### Step 3: Read the alerts

Open **Security → Code scanning** and follow an alert's path through your code before fixing it.

## UI steps / YAML

```text
Repository → Security → Code scanning → Set up → Default
```

For advanced setup, GitHub adds a workflow using `github/codeql-action/init`, `autobuild`, and `analyze`, triggered on push, pull request, and a weekly schedule. Prefer default setup unless you need custom queries or build steps.

## Try it on GitHub

[Code scanning of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/security/code-scanning)

## Common Mistakes

- Dismissing alerts without reading the data-flow path; many are real.
- Scanning only on a schedule, so problems are found after merging instead of on the pull request.
- Expecting CodeQL to cover every language — check the supported-language list in the docs.

## Exercise

1. Enable default setup on a repository with a supported language.
2. Open one alert (or confirm a clean result) in the Security tab.

## Official References

- [About code scanning with CodeQL](https://docs.github.com/en/code-security/code-scanning/introduction-to-code-scanning/about-code-scanning-with-codeql)
- [Configuring default setup for code scanning](https://docs.github.com/en/code-security/code-scanning/enabling-code-scanning/configuring-default-setup-for-code-scanning)

---

[⬅ Previous: Dependabot](31-dependabot.md) · [Index](README.md) · [Next: GitHub Pages ➡](33-github-pages.md)
