# Lesson 6: Pull Requests

[النسخة العربية](../../ar/github/06-pull-requests.md)

## What it is

A **pull request** (PR) is a proposal to merge one branch into another, wrapped in a discussion page. It shows the exact diff, runs automated checks, collects reviews and comments, and records the decision. The name comes from asking the repository owner to "pull" your changes in. A pull request is where code quality is enforced before anything reaches `main`.

## Why you need it

- Review before merge: teammates catch bugs and suggest improvements while change is still cheap.
- Automated checks (tests, linting) run on the proposed code, not after it lands.
- A permanent, linkable record of why a change was made and who approved it.

## Practical Example

1. Push a feature branch to GitHub; GitHub shows a banner offering to **Compare & pull request**.
2. Confirm the base branch (usually `main`) and the compare branch (your feature branch).
3. Write a clear title and a description: what changed, why, and how to test it. Link related issues with `Fixes #123`.
4. Request reviewers, add labels or a milestone if your project uses them, then click **Create pull request**.
5. Respond to review comments by pushing more commits to the same branch — the pull request updates automatically.
6. When approvals and checks are green, merge and delete the branch.

## Commands / UI Steps

```bash
git switch -c feature/login-page
# ... edit, commit ...
git push -u origin feature/login-page

# With the GitHub CLI, open the pull request from the terminal
gh pr create --base main --title "feat: add login page" --body "Adds the login page. Tested manually."
gh pr checks        # status of automated checks
gh pr merge --squash --delete-branch
```

Key parts of the pull request page: **Conversation** (discussion and checks), **Commits** (the branch's commits), **Files changed** (the diff, where line comments live), and the merge box at the bottom of the Conversation tab.

## Try it on GitHub

See real pull requests — open and merged — in this guide's repository: [Pull requests](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls).

## Common Mistakes

- **Giant pull requests** touching dozens of unrelated files: reviewers cannot review them well; split the work.
- **Empty descriptions:** reviewers should not have to guess intent or testing steps.
- **Wrong base branch:** merging into `develop` when you meant `main` (or the reverse) creates cleanup work; check the compare header before creating.
- **Ignoring failing checks:** red checks block merging in well-configured repositories for a reason.
- **Opening a new pull request for every fix:** push commits to the same branch instead; the existing pull request updates.
- **Forgetting to delete the branch** after merging, leaving stale branches to accumulate.

## Exercise

1. In a practice repository, push a small feature branch and open a pull request with a title, description, and testing notes.
2. Open the **Files changed** tab and leave a comment on one of your own lines, then reply to it.
3. Merge the pull request with **Squash and merge** and delete the branch.

## Official References

- [GitHub Docs: About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
- [GitHub Docs: Creating a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request)
- [GitHub Docs: Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)

---

[Previous: Clone & Fork](05-clone-and-fork.md) · [Index](README.md) · [Next: Draft Pull Requests](07-draft-pull-requests.md)
