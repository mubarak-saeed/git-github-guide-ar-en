# Lesson 4: Merge & Rebase

[النسخة العربية](../../ar/github/04-merge-and-rebase.md)

## What it is

**Merge** and **rebase** are the two ways to combine one branch into another. A merge joins the two histories with a dedicated merge commit, preserving exactly when branches diverged and came back together. A rebase replays your branch's commits on top of the target branch, producing a straight, linear history — but it rewrites those commits with new SHAs. On GitHub, a pull request offers three merge methods: merge commit, squash and merge, and rebase and merge.

## Why you need it

- Merging is how finished work reaches `main` safely and traceably.
- Rebasing keeps a branch up to date with `main` and produces a clean, readable history.
- Choosing deliberately avoids tangled history or, worse, rewritten history that breaks teammates' clones.

## Practical Example

1. Finish a feature branch and open a pull request into `main`.
2. If GitHub reports conflicts, update your branch first: locally run `git fetch origin`, then `git rebase origin/main`, resolve any conflicts, and push with `git push --force-with-lease`.
3. Once checks pass and the pull request is approved, click the merge button's dropdown and choose a method: **Create a merge commit** for full history, **Squash and merge** to collapse the branch into one commit, or **Rebase and merge** to replay its commits onto `main`.
4. Confirm the merge, then delete the branch when GitHub offers to.

## Commands / UI Steps

```bash
# Merge a branch into main locally
git switch main
git pull
git merge feature/login-page

# Rebase your branch onto the latest main
git switch feature/login-page
git fetch origin
git rebase origin/main
git push --force-with-lease    # safe force push after rewriting your own branch

# Abort a rebase that goes wrong
git rebase --abort
```

| Method | History result | Good for |
|---|---|---|
| Merge commit | Branch structure preserved | Teams that want full traceability |
| Squash and merge | One commit per pull request | Messy work-in-progress commits |
| Rebase and merge | Linear, each commit kept | Clean, well-crafted commit series |

## Try it on GitHub

Use the compare view of this guide's repository to see how two branches or commits differ before merging: [Compare changes](https://github.com/mubarak-saeed/git-github-guide-ar-en/compare).

## Common Mistakes

- **Rebasing a shared branch:** never rebase commits other people have pulled; it rewrites history under them. Rebase only your own unshared work.
- **Using plain `--force` after a rebase:** prefer `--force-with-lease`, which refuses to overwrite work you have not seen.
- **Merging with failing checks or unresolved conflicts:** the merge button is not a formality; red checks mean stop.
- **Squashing when individual commits matter:** squashing loses the step-by-step story, which sometimes is the valuable part.
- **Letting branches drift for weeks:** merge or rebase onto `main` frequently so conflicts stay small.

## Exercise

1. In a practice repository, create a branch, commit a change, and meanwhile commit a different change on `main`.
2. Rebase the branch onto `main` and inspect the result with `git log --oneline --graph`.
3. Repeat the setup in a second branch and merge it instead; compare the two history shapes.

## Official References

- [GitHub Docs: About pull request merges](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges)
- [GitHub Docs: About Git rebase](https://docs.github.com/en/get-started/using-git/about-git-rebase)
- [GitHub Docs: Resolving a merge conflict on GitHub](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-on-github)

---

[Previous: Commits](03-commits.md) · [Index](README.md) · [Next: Clone & Fork](05-clone-and-fork.md)
