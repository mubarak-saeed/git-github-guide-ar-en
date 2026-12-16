# Lesson 78: Merge Queue

[النسخة العربية](../../ar/github/78-merge-queue.md)

## What it is

A merge queue lines up approved pull requests and merges them one at a time, testing each against the latest state of the base branch plus the pull requests ahead of it. GitHub creates temporary merge-group branches and runs your required checks there, so `main` stays green even when many pull requests land in a day. It is enabled through branch protection or a ruleset, and your workflows must respond to the `merge_group` event.

## Why you need it

- End the cycle of "update branch, wait for CI, someone else merged first".
- Catch conflicts between pull requests that each passed alone.
- Keep a busy `main` branch always releasable.

## Practical Example

1. Confirm the repository is eligible and that `main` already requires status checks.
2. In branch protection or the ruleset, enable **Require merge queue** and choose grouping and timeout settings.
3. Add `merge_group` to your workflow triggers so required checks run for the queue.
4. On an approved pull request, choose **Merge when ready** to enqueue it.
5. Watch the queue: GitHub tests the merge group, then merges automatically if checks pass.

## Commands and UI Steps

```yaml
# Required checks must also run for the merge queue
on:
  pull_request:
  merge_group:
```

UI steps: `Settings → Branches → rule for main → Require merge queue`. Contributors then use **Merge when ready** on the pull request.

## Try it on GitHub

Queue settings live with branch protection at [Settings → Branches](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/branches); queued pull requests appear in the [pull request list](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls). Availability depends on plan and repository type — check the official page below.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Forgetting the `merge_group` trigger | Required checks never report for the merge group and the queue stalls. |
| Very long CI on every queue entry | The queue multiplies CI runs. Keep required checks fast and move slow suites elsewhere. |
| Enabling it on a quiet repository | With one merge a day, the queue adds waiting without benefit. Use it when contention is real. |

## Exercise

Check whether your busiest repository qualifies for a merge queue. List its required checks and confirm each workflow would run on `merge_group`; note any that would stall the queue.

## Official References

- [GitHub Docs: Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)
- [GitHub Docs: About protected branches: require merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-merge-queue)

---

[⬅ Previous: Required Checks](77-required-checks.md) · [Index](README.md) · [Next: Auto-merge ➡](79-auto-merge.md)
