# Lesson 79: Auto-merge

[النسخة العربية](../../ar/github/79-auto-merge.md)

## What it is

Auto-merge lets you tell GitHub: merge this pull request automatically once every requirement is met — approvals received, required checks green, conversations resolved. You pick the merge method in advance, and GitHub completes the merge without you watching the page. It works per pull request; a merge queue (lesson 78) additionally serializes and re-tests queued pull requests together.

## Why you need it

- Stop babysitting pull requests that are only waiting on CI.
- Merge at the moment requirements pass, even outside working hours.
- Reduce stale, approved-but-unmerged pull requests.

## Practical Example

1. An admin enables **Allow auto-merge** in **Settings → General → Pull Requests**.
2. Open your pull request and make sure branch protection defines the requirements.
3. Click **Enable auto-merge** and choose merge, squash, or rebase.
4. If requirements later change — a new push, a dismissed review — GitHub waits again; you can disable auto-merge at any time.
5. When the last check passes, GitHub merges and notifies you.

## Commands and UI Steps

UI steps: `Settings → General → Allow auto-merge`, then on the pull request: **Enable auto-merge**. With GitHub CLI:

```bash
gh pr merge --auto --squash   # enable auto-merge for the current branch's PR
gh pr merge --disable-auto    # turn it back off
```

## Try it on GitHub

Browse [this repository's pull requests](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls) and look for the auto-merge option on one of yours; the repository toggle is in [Settings → General](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings).

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Enabling auto-merge before review is really done | It merges the second requirements pass. If you still want a final human look, wait. |
| Expecting auto-merge without branch protection | With no requirements, there is nothing to wait for; protection rules give auto-merge its meaning. |
| Confusing it with the merge queue | Auto-merge waits; the queue also re-tests combinations. Busy repositories may want both. |

## Exercise

On a test repository with a required check, enable auto-merge on a pull request while CI is still running and observe GitHub merge it when the check passes.

## Official References

- [GitHub Docs: Automatically merging a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/automatically-merging-a-pull-request)
- [GitHub Docs: Managing auto-merge for pull requests in your repository](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-auto-merge-for-pull-requests-in-your-repository)

---

[⬅ Previous: Merge Queue](78-merge-queue.md) · [Index](README.md) · [Next: Audit Log ➡](80-audit-log.md)
