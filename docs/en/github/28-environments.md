# Lesson 28: Environments

[النسخة العربية](../../ar/github/28-environments.md)

## What it is

An environment is a named deployment target — such as `staging` or `production` — defined in the repository settings. A job declares which environment it deploys to, and that environment can carry its own secrets, variables, URL, and protection rules.

## Why you need it

- The same workflow can deploy to staging and production with different settings.
- Production secrets stay separate from staging secrets.
- Each deployment is recorded against the environment, with its URL.

## Practical Example

### Step 1: Create the environment

Go to **Settings → Environments → New environment** and name it, for example `production`.

### Step 2: Add environment secrets

Inside the environment, add the secrets and variables only that target needs.

### Step 3: Reference it in a job

Add `environment:` to the deploy job, optionally with the site URL.

## UI steps / YAML

```text
Repository → Settings → Environments → New environment
```

```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment:
      name: production
      url: https://example.com
    steps:
      - run: ./deploy.sh
        env:
          API_KEY: ${{ secrets.API_KEY }}  # resolved from the environment first
```

## Try it on GitHub

[Environment settings of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/environments)

## Common Mistakes

- Putting production secrets at repository level, where every job can read them, instead of inside the production environment.
- Naming environments inconsistently (`prod`, `production`, `Production`) so protection rules miss the real target.
- Expecting an environment to exist just because a workflow mentions it — a job referencing a new name creates it without protection rules, so create and protect it in settings first.

## Exercise

1. Create `staging` and `production` environments with different variables.
2. Deploy a dummy job to each and check the deployment history.

## Official References

- [Using environments for deployment](https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment)
- [Managing environments for deployment](https://docs.github.com/en/actions/deployment/targeting-different-environments/managing-environments-for-deployment)

---

[⬅ Previous: Self-hosted Runners](27-self-hosted-runners.md) · [Index](README.md) · [Next: Deployment Protection ➡](29-deployment-protection.md)
