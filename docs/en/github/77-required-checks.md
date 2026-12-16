# Lesson 77: Required Checks

[النسخة العربية](../../ar/github/77-required-checks.md)

## What it is

A required status check is a CI job or external status that must succeed before a pull request can merge into a protected branch. Checks come from GitHub Actions jobs or other apps reporting commit statuses. You select them by name in branch protection or a ruleset; optionally, **strict** mode also requires the branch to be up to date with the base branch before merging.

## Why you need it

- Guarantee tests and linters actually pass before code lands.
- Prevent merging on a green check that ran against outdated code.
- Make quality gates visible and identical for everyone.

## Practical Example

1. Make sure your workflow runs on `pull_request` events so checks appear on pull requests.
2. Open a pull request once so GitHub learns the check names.
3. In branch protection or your ruleset, enable **Require status checks to pass** and select the exact job names.
4. Enable **Require branches to be up to date** if you want strict mode, knowing it means more rebasing.
5. Rename a job only together with updating the required-check list, or merges will wait forever.

## Commands and UI Steps

```yaml
# .github/workflows/ci.yml
name: CI
on: [pull_request]
jobs:
  test:            # this job name becomes the check name
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm test
```

UI steps: `Settings → Branches → rule for main → Require status checks → search "test"`.

## Try it on GitHub

See this repository's checks under [Actions](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions) and the protection settings at [Settings → Branches](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/branches).

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Requiring a check that never runs on pull requests | A workflow triggered only on `push` never reports on the pull request, so merging waits forever. |
| Renaming a job without updating protection | The old required name never reports again. Update both in the same change. |
| Matrix job names | Each matrix combination is a separate check name. Require the ones that matter, or add a single summary job. |

## Exercise

In a test repository, add a workflow with a `test` job, require it on `main`, and open a pull request that fails the test. Confirm merging is blocked, fix the test, and merge.

## Official References

- [GitHub Docs: About protected branches: require status checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-status-checks-before-merging)
- [GitHub Docs: Troubleshooting required status checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/troubleshooting-required-status-checks)

---

[⬅ Previous: Rulesets](76-rulesets.md) · [Index](README.md) · [Next: Merge Queue ➡](78-merge-queue.md)
