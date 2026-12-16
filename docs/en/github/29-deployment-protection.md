# Lesson 29: Deployment Protection

[النسخة العربية](../../ar/github/29-deployment-protection.md)

## What it is

Deployment protection rules are gates on an environment that a job must pass before it may deploy. The main rules are required reviewers (a person must approve), a wait timer, and deployment branch policies that limit which branches or tags may deploy.

## Why you need it

- Production deploys get a human decision, not just a green build.
- A wait timer creates a window to cancel a mistaken release.
- Branch policies stop a random feature branch from reaching production.

## Practical Example

### Step 1: Open the environment

Go to **Settings → Environments** and select the environment, for example `production`.

### Step 2: Require reviewers

Under **Deployment protection rules**, enable **Required reviewers** and add the people or teams who may approve.

### Step 3: Limit branches

Set **Deployment branches and tags** to only `main` (or your release tags).

### Step 4: Approve a deployment

When a run reaches the protected job, it pauses; a reviewer approves or rejects it from the run page.

## UI steps

```text
Repository → Settings → Environments → production
  → Required reviewers: add reviewers
  → Wait timer: optional delay in minutes
  → Deployment branches and tags: Selected branches and tags → main
```

Availability of some rules depends on your plan and on whether the repository is public or private; check the official page below for the current details.

## Try it on GitHub

[Environment settings of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/environments)

## Common Mistakes

- Protecting the environment but letting the deploy job reference a different, unprotected environment name.
- Making the only reviewer the same person who deploys, with self-review allowed, so the gate means nothing.
- Forgetting that a paused job waits for approval and eventually times out if nobody acts.

## Exercise

1. Protect a `production` environment with one required reviewer.
2. Trigger a deploy, approve it from the run page, and watch the job continue.

## Official References

- [Using environments for deployment: protection rules](https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment#deployment-protection-rules)
- [Reviewing deployments](https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment#reviewing-deployments)

---

[⬅ Previous: Environments](28-environments.md) · [Index](README.md) · [Next: Secrets & Variables ➡](30-secrets-and-variables.md)
