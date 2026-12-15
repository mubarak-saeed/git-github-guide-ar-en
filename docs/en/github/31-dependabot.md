# Lesson 31: Dependabot

[النسخة العربية](../../ar/github/31-dependabot.md)

## What it is

Dependabot watches the dependencies your project declares (in files such as `package.json` or `requirements.txt`). It can alert you about known vulnerabilities, open pull requests that fix them, and — with a configuration file — open routine version-update pull requests on a schedule.

## Why you need it

- Outdated dependencies are the most common source of known vulnerabilities.
- Update pull requests arrive with changelogs, ready to review and test in CI.
- Small, frequent updates are safer than one huge upgrade later.

## Practical Example

### Step 1: Enable alerts

In **Settings → Advanced Security** (or the **Security** tab), enable Dependabot alerts and security updates.

### Step 2: Add the config file

Create `.github/dependabot.yml` listing each package ecosystem and a schedule.

### Step 3: Review the pull requests

Dependabot opens update PRs; let CI run, read the release notes, then merge.

## Commands / YAML

```yaml
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: "npm"
    directory: "/"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 5
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
```

Including the `github-actions` ecosystem keeps the actions in your workflows up to date too.

## Try it on GitHub

[Dependabot alerts of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/security/dependabot)

## Common Mistakes

- Enabling version updates but not alerts, so vulnerable versions are never flagged.
- Merging update PRs without CI, turning an automated update into an automated breakage.
- Setting the directory wrong in a monorepo, so Dependabot silently finds nothing.

## Exercise

1. Add a `dependabot.yml` for your main ecosystem and for `github-actions`.
2. Wait for (or manually trigger) the first update pull request and review it.

## Official References

- [About Dependabot version updates](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/about-dependabot-version-updates)
- [Configuration options for the dependabot.yml file](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file)
- [About Dependabot alerts](https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts)

---

[⬅ Previous: Secrets & Variables](30-secrets-and-variables.md) · [Index](README.md) · [Next: CodeQL ➡](32-codeql.md)
