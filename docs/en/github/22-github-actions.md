# Lesson 22: GitHub Actions

[النسخة العربية](../../ar/github/22-github-actions.md)

## What it is

**GitHub Actions** is GitHub's automation and CI/CD platform. You describe automated jobs in YAML files under `.github/workflows/`; GitHub runs them on hosted virtual machines (or your own runners) when events occur — a push, a pull request, a schedule, or a manual trigger. Typical jobs: running tests, linting, building releases, and deploying. A workflow contains jobs, jobs contain steps, and steps run shell commands or reusable actions from the Marketplace.

## Why you need it

- Every push and pull request is tested automatically, catching breakage before merge.
- Repetitive work — builds, releases, deployments, scheduled checks — runs without human effort.
- Automation lives in the repository next to the code, versioned and reviewed like everything else.

## Practical Example

1. In your repository, create the file `.github/workflows/ci.yml`.
2. Define a workflow that triggers on pushes to `main` and on pull requests, checks out the code, and runs your test command.
3. Commit and push; open the repository's **Actions** tab to watch the run start.
4. Click the run to see each job and step, with full logs; a green check means success, a red X means failure.
5. Open a pull request and notice the same checks appear in its merge box; branch protection can require them to pass before merging.

## Commands / UI Steps

A minimal workflow, `.github/workflows/ci.yml`:

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run tests
        run: |
          echo "Replace with your real test command"
          # npm test   /   pytest   /   go test ./...
```

```bash
# Inspect workflow runs with the GitHub CLI
gh run list
gh run view --log-failed
gh workflow list
```

| Concept | Meaning |
|---|---|
| Workflow | One YAML file in `.github/workflows/` |
| Event | What triggers it: `push`, `pull_request`, `schedule`, … |
| Job | A set of steps running on one machine |
| Step | One command or one reusable action |
| Runner | The machine executing the job (`ubuntu-latest`, …) |

## Try it on GitHub

See this guide's own workflow runs in its Actions tab: [Actions](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions). In your own repository, the same tab is `https://github.com/OWNER/REPO/actions`.

## Common Mistakes

- **Workflow file in the wrong place:** it must live in `.github/workflows/` on the branch being tested, with a `.yml` or `.yaml` extension.
- **YAML indentation errors:** Actions is strict about spaces; a misaligned line can silently disable a workflow.
- **Unpinned third-party actions:** pin actions to a version (or full commit SHA for sensitive workflows) so updates cannot surprise you.
- **Putting secrets in the YAML:** use repository or environment secrets (a later lesson), never literal tokens.
- **Jobs that pass locally but fail in CI:** CI starts from a clean machine; missing dependencies or environment assumptions surface there first.
- **Ignoring red checks:** a failing workflow that everyone merges past provides no protection at all.

## Exercise

1. Add the minimal `ci.yml` above to a practice repository, replacing the echo with a real command.
2. Push and watch the run in the **Actions** tab; open the logs of each step.
3. Deliberately break the command (for example `exit 1`), push, observe the failure, then fix it.

## Official References

- [GitHub Docs: Understand GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [GitHub Docs: Quickstart for GitHub Actions](https://docs.github.com/en/actions/get-started/quickstart)
- [GitHub Docs: Workflow syntax for GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

---

[Previous: Saved Replies](21-saved-replies.md) · [Index](README.md) · [Next: Workflows](23-workflows.md)
