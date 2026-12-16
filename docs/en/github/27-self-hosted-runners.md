# Lesson 27: Self-hosted Runners

[النسخة العربية](../../ar/github/27-self-hosted-runners.md)

## What it is

A self-hosted runner is a machine you own — a server, a VM, or your own computer — that you register with GitHub to execute workflow jobs. Instead of `runs-on: ubuntu-latest`, a job targets your machine with the `self-hosted` label plus any custom labels you add.

## Why you need it

- You need hardware GitHub does not offer, such as a GPU or a specific architecture.
- Jobs must reach a private network, database, or internal service.
- You want full control over the installed tools and environment.

## Practical Example

### Step 1: Open the runner settings

In the repository, go to **Settings → Actions → Runners → New self-hosted runner**.

### Step 2: Install and register

Run the download and `./config.sh` commands GitHub shows you; they contain a short-lived registration token.

### Step 3: Start the runner

Run `./run.sh` for a quick test, or install it as a service for permanent use.

### Step 4: Target it in a workflow

Set `runs-on: [self-hosted, linux]` (adjust the labels to your machine).

## UI steps / Commands

```text
Repository → Settings → Actions → Runners → New self-hosted runner
```

```yaml
jobs:
  build:
    runs-on: [self-hosted, linux, x64]
    steps:
      - uses: actions/checkout@v4
      - run: ./build.sh
```

Keep the runner updated, and prefer ephemeral (single-job) runners for isolation.

## Try it on GitHub

[Runner settings of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/actions/runners)

## Common Mistakes

- Using a self-hosted runner on a public repository with fork pull requests — untrusted code would run on your machine. GitHub strongly advises against this.
- Leaving the runner running as an administrator/root account.
- Forgetting the machine must stay online; jobs queue silently when it is off.

## Exercise

1. Register a runner on a spare machine or VM and run a hello-world job on it.
2. Add a custom label and target it from a workflow.

## Official References

- [About self-hosted runners](https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/about-self-hosted-runners)
- [Adding self-hosted runners](https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/adding-self-hosted-runners)

---

[⬅ Previous: Actions Cache & Artifacts](26-actions-cache-and-artifacts.md) · [Index](README.md) · [Next: Environments ➡](28-environments.md)
