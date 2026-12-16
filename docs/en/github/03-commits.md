# Lesson 3: Commits

[النسخة العربية](../../ar/github/03-commits.md)

## What it is

A **commit** is a saved snapshot of your project at a point in time, together with a message explaining the change, its author, and a unique identifier called a SHA (for example `a1b2c3d`). Commits form a chain: each one points to its parent, and together they are the repository's history. On GitHub you can browse commits, inspect exactly which lines changed, and link to a specific commit forever.

## Why you need it

- History you can trust: who changed what, when, and why.
- Safe experimentation: any earlier state can be viewed, compared, or restored.
- Small, well-described commits make code review and bug hunting far easier.

## Practical Example

1. Edit a file in your local clone and check what changed with `git status` and `git diff`.
2. Stage the file and commit it with a clear message: `git commit -m "fix: correct login redirect"`.
3. Push the branch to GitHub with `git push`.
4. On GitHub, open the repository and click the **commits** link above the file list (or the clock icon) to see your commit at the top of the list.
5. Click the commit message to open its page: GitHub shows the full diff, the author, and the SHA you can copy and share.

## Commands / UI Steps

```bash
git status                     # what changed?
git diff                       # unstaged changes, line by line
git add path/to/file           # stage one file
git commit -m "type: summary"  # save the snapshot
git log --oneline -5           # last five commits, short form
git show HEAD                  # inspect the latest commit
```

Commit URLs on GitHub look like this:

```text
https://github.com/OWNER/REPO/commits/main/          history of a branch
https://github.com/OWNER/REPO/commit/<full-sha>      one specific commit
```

In issues and pull requests, typing a SHA or `#123` automatically creates a link, and writing `Fixes #123` in a commit or pull request description closes that issue when the change merges into the default branch.

## Try it on GitHub

Browse the commit history of this guide's repository and open any commit to see its diff: [Commits on main](https://github.com/mubarak-saeed/git-github-guide-ar-en/commits/main/).

## Common Mistakes

- **Huge commits** mixing unrelated changes: commit one logical change at a time so each can be reviewed or reverted independently.
- **Meaningless messages** like `update` or `fix stuff`: say what changed and, when it is not obvious, why.
- **Committing generated files or secrets:** use `.gitignore` for build output and never commit passwords or keys.
- **Wrong author email:** commits will not link to your GitHub account if your local Git email differs from the one registered on GitHub.
- **Amending or force-pushing shared history:** rewriting commits others already pulled creates confusion; reserve it for your own unshared branches.

## Exercise

1. Make two separate small changes in a practice repository and commit each one separately with a descriptive message.
2. Push, then open the commits page on GitHub and compare the two commit diffs.
3. Copy the short SHA of one commit and paste it into a new issue to see GitHub turn it into a link.

## Official References

- [GitHub Docs: About commits](https://docs.github.com/en/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/about-commits)
- [GitHub Docs: Creating a commit with multiple authors](https://docs.github.com/en/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/creating-a-commit-with-multiple-authors)

---

[Previous: Branches](02-branches.md) · [Index](README.md) · [Next: Merge & Rebase](04-merge-and-rebase.md)
