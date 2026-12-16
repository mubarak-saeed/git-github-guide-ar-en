# Lesson 2: Branches

[النسخة العربية](../../ar/github/02-branches.md)

## What it is

A **branch** is an independent line of development inside a repository. Technically it is just a movable pointer to a commit, so creating one is cheap and instant. The default branch (usually `main`) holds the stable, deployable version of the project, while short-lived branches hold work in progress: a feature, a bug fix, or an experiment.

## Why you need it

- You can develop and test changes without breaking the stable version everyone relies on.
- Several people can work in parallel without overwriting each other's unfinished work.
- A branch is the unit that gets reviewed and merged through a pull request (Lesson 6).

## Practical Example

1. Open a repository on GitHub and click the branch selector above the file list (it shows the current branch name, such as `main`).
2. Type a new name such as `feature/login-page` and choose **Create branch: feature/login-page from 'main'**.
3. Edit a file while that branch is selected and commit; the change exists only on your branch, not on `main`.
4. Switch back to `main` in the selector and confirm the file is unchanged there.
5. When the work is done, open a pull request to merge the branch, then delete the branch.

## Commands / UI Steps

The same flow from your computer:

```bash
git switch main
git pull                       # start from the latest main
git switch -c feature/login-page
# ... edit files ...
git add .
git commit -m "feat: add login page"
git push -u origin feature/login-page
```

| Action | Command |
|---|---|
| List local branches | `git branch` |
| List remote branches | `git branch -r` |
| Switch to an existing branch | `git switch feature/login-page` |
| Delete a merged local branch | `git branch -d feature/login-page` |
| Delete a remote branch | `git push origin --delete feature/login-page` |

## Try it on GitHub

See all branches of this guide's repository, including which ones are merged or stale: [Branches in mubarak-saeed/git-github-guide-ar-en](https://github.com/mubarak-saeed/git-github-guide-ar-en/branches).

## Common Mistakes

- **Working directly on `main`:** every change should travel through a branch and a pull request so it can be reviewed and checked.
- **Branching from an outdated `main`:** pull first, or you will merge against old code and invite conflicts.
- **Long-lived branches:** a branch that lives for weeks drifts far from `main`; keep branches small and merge within days.
- **Unclear names** like `fix` or `new-branch`: use a prefix and a topic, such as `fix/login-redirect` or `docs/readme-typos`.
- **Keeping merged branches forever:** delete them after merging; the pull request and merge commit preserve the record.

## Exercise

1. In a practice repository, create a branch named `feature/about-page` from `main`, either in the web UI or with `git switch -c`.
2. Commit a small change on that branch and push it.
3. Open the repository's **Branches** page and find your branch; note how GitHub shows its ahead/behind status versus `main`.

## Official References

- [GitHub Docs: About branches](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches)
- [GitHub Docs: Creating and deleting branches within your repository](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-and-deleting-branches-within-your-repository)

---

[Previous: Repositories](01-repositories.md) · [Index](README.md) · [Next: Commits](03-commits.md)
