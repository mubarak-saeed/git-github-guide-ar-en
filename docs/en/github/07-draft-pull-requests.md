# Lesson 7: Draft Pull Requests

[النسخة العربية](../../ar/github/07-draft-pull-requests.md)

## What it is

A **draft pull request** is a pull request explicitly marked as not ready for review. It shows the diff and runs checks like a normal pull request, but it cannot be merged, and requested reviewers are not notified until you mark it ready. It signals "work in progress — feedback welcome, approval not requested yet." Draft pull requests are available in public repositories and in private repositories on paid plans.

## Why you need it

- Get early feedback on direction before investing in polish.
- Run CI checks on unfinished work to catch breakage early.
- Make work visible to the team without creating review pressure or accidental merges.

## Practical Example

1. Push your work-in-progress branch early, even if the feature is incomplete.
2. Start creating a pull request as usual, but instead of clicking **Create pull request**, click the dropdown arrow beside it and choose **Create draft pull request**.
3. In the description, state what is done, what remains, and what kind of feedback you want.
4. Keep pushing commits as you progress; checks rerun on each push.
5. When the work is complete, click **Ready for review** at the bottom of the pull request. Reviewers are now notified and merging becomes possible.
6. If a ready pull request needs major rework, convert it back with **Convert to draft**.

## Commands / UI Steps

```bash
# Create a draft pull request with the GitHub CLI
gh pr create --draft --title "wip: new dashboard" --body "Early draft; layout only."

# Mark it ready for review later
gh pr ready

# Convert a ready pull request back to draft
gh pr ready --undo
```

| State | Mergeable? | Reviewers notified? | Use when |
|---|---|---|---|
| Draft | No | No | Work in progress, early feedback |
| Ready for review | Yes, once approved | Yes | Complete and tested |

## Try it on GitHub

Start from the compare view of this guide's repository, pick two branches, and look for the **Create draft pull request** option in the create button's dropdown: [Compare and create a pull request](https://github.com/mubarak-saeed/git-github-guide-ar-en/compare). Existing pull requests, including any drafts, are listed under [Pull requests](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls).

## Common Mistakes

- **Leaving a finished pull request in draft:** nobody is notified, so nobody reviews it; mark it ready when done.
- **Requesting reviewers on a draft and expecting reviews:** notifications wait until the pull request is ready.
- **Using draft as a substitute for a description:** still explain what remains and what feedback you need.
- **Abandoned drafts piling up:** close drafts that will never be finished so the pull request list stays meaningful.
- **Assuming draft means private:** a draft in a public repository is visible to everyone, just not mergeable.

## Exercise

1. Push an intentionally incomplete branch in a practice repository and open it as a draft pull request.
2. Push one more commit and watch the pull request and its checks update.
3. Click **Ready for review**, then convert it back to draft, noting how the merge box changes each time.

## Official References

- [GitHub Docs: Creating a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request)
- [GitHub Docs: Changing the stage of a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/changing-the-stage-of-a-pull-request)

---

[Previous: Pull Requests](06-pull-requests.md) · [Index](README.md) · [Next: Tags & Releases](08-tags-and-releases.md)
