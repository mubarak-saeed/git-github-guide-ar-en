# Lesson 23: Workflows

[النسخة العربية](../../ar/github/23-workflows.md)

## What it is

A workflow is an automated process defined in a YAML file inside `.github/workflows/`. It starts when an event happens (a push, a pull request, a schedule, or a manual click), then runs one or more jobs on a runner. Each job contains steps, and each step either runs a shell command or uses a ready-made action.

## Why you need it

- It repeats the same checks on every change, so nothing depends on memory.
- It catches broken code before it reaches `main`.
- It documents your build and test process as code, reviewed like any other file.

## Practical Example

### Step 1: Create the file

Add `.github/workflows/ci.yml` to your repository with the content below.

### Step 2: Commit and push

Push the file to GitHub. The push itself triggers the workflow.

### Step 3: Watch the run

Open the **Actions** tab, select the run, and expand each step to read its log.

## Commands / YAML

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Show files
        run: ls -la
      - name: Run tests
        run: echo "replace with your test command"
```

## Try it on GitHub

[Actions tab of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions)

## Common Mistakes

- Putting the file outside `.github/workflows/` — GitHub only discovers workflows in that folder.
- Wrong indentation in YAML. YAML is space-sensitive; never use tabs.
- Giving the workflow more `permissions` than it needs. Start with `contents: read` and widen only when required.
- Expecting a workflow added in a pull request from a fork to run with secrets — for safety, it does not.

## Exercise

1. Create a workflow that runs on every pull request and prints the branch name.
2. Add a second job that runs only after the first one succeeds (`needs:`).

## Official References

- [About workflows](https://docs.github.com/en/actions/using-workflows/about-workflows)
- [Workflow syntax for GitHub Actions](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions)
- [Events that trigger workflows](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows)

---

[⬅ Previous: GitHub Actions](22-github-actions.md) · [Index](README.md) · [Next: Reusable Workflows ➡](24-reusable-workflows.md)
