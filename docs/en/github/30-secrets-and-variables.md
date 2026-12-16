# Lesson 30: Secrets & Variables

[النسخة العربية](../../ar/github/30-secrets-and-variables.md)

## What it is

Secrets and variables store configuration outside your code. A **secret** is sensitive (an API key, a password): it is encrypted, masked in logs, and never shown again after saving. A **variable** is plain configuration (a region, a feature flag) that you may read back. Both can live at organization, repository, or environment level.

## Why you need it

- Credentials never enter Git history, where they would be copied forever.
- You rotate a key in one place instead of editing many files.
- Different environments get different values through the same workflow.

## Practical Example

### Step 1: Add a secret

Go to **Settings → Secrets and variables → Actions → New repository secret**.

### Step 2: Add a variable

Use the **Variables** tab on the same page for non-sensitive values.

### Step 3: Use them in a workflow

Read secrets from the `secrets` context and variables from the `vars` context, usually through `env:`.

## UI steps / YAML

```text
Repository → Settings → Secrets and variables → Actions
```

```yaml
steps:
  - name: Deploy
    env:
      API_KEY: ${{ secrets.API_KEY }}
      REGION: ${{ vars.REGION }}
    run: ./deploy.sh
```

The automatic `GITHUB_TOKEN` secret is created for every run; scope it with the `permissions:` key.

## Try it on GitHub

[Secrets settings of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/secrets/actions)

## Common Mistakes

- Printing a secret with `echo` to debug — masking helps, but transformed values can still leak.
- Storing a non-sensitive value as a secret, which makes it impossible to inspect later.
- Committing a `.env` file with real keys. If a key was ever committed, rotate it; deleting the file is not enough.
- Expecting Dependabot or Codespaces to read Actions secrets — each has its own secret store.

## Exercise

1. Add one secret and one variable, then use both in a workflow step.
2. Check the run log and confirm the secret value is masked.

## Official References

- [Using secrets in GitHub Actions](https://docs.github.com/en/actions/security-guides/using-secrets-in-github-actions)
- [Variables](https://docs.github.com/en/actions/learn-github-actions/variables)

---

[⬅ Previous: Deployment Protection](29-deployment-protection.md) · [Index](README.md) · [Next: Dependabot ➡](31-dependabot.md)
