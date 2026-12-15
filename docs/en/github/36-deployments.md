# Lesson 36: Deployments

[النسخة العربية](../../ar/github/36-deployments.md)

## What it is

A deployment is GitHub's record that a specific commit was deployed to an environment, together with its status history: queued, in progress, success, or failure. When a workflow job uses an `environment:`, GitHub creates the deployment automatically; tools can also create deployments through the REST API.

## Why you need it

- You can answer “what is running in production, and since when?” from one page.
- Each deployment links back to the commit, the workflow run, and the live URL.
- Statuses make failed or partial deploys visible instead of silent.

## Practical Example

### Step 1: Deploy through an environment

Give your deploy job an `environment:` with a name and URL (see Lesson 28).

### Step 2: Watch the status

The run page and the repository home show the deployment progressing to success or failure.

### Step 3: Review the history

Open the **Deployments** page (or the environment) to see past deployments and which commit each one shipped.

## UI steps / Commands

```text
Repository → (right sidebar) Deployments → choose an environment
```

```bash
# List deployments with the GitHub CLI
gh api repos/OWNER/REPO/deployments --jq '.[].environment'
```

A deployment is only a record — something (usually your workflow) must still perform the actual release and report the status.

## Try it on GitHub

[Deployments of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/deployments)

## Common Mistakes

- Confusing the deployment record with the deployment itself; GitHub tracks it, your workflow does it.
- Deploying without an environment, so no history or URL is recorded.
- Leaving old deployments marked active after a rollback, which misleads the history.

## Exercise

1. Run a workflow job that targets an environment and find the deployment it creates.
2. Open the deployment and trace it back to its commit and run.

## Official References

- [Deploying with GitHub Actions](https://docs.github.com/en/actions/deployment/about-deployments/deploying-with-github-actions)
- [Viewing deployment history](https://docs.github.com/en/actions/deployment/about-deployments/viewing-deployment-history)
- [REST API: Deployments](https://docs.github.com/en/rest/deployments/deployments)

---

[⬅ Previous: Container Registry](35-container-registry.md) · [Index](README.md) · [Next: README.md ➡](37-readme-file.md)
