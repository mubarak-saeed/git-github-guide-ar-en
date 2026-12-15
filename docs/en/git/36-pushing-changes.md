# Lesson 36: Pushing Changes — `git push`

[النسخة العربية](../../ar/git/36-pushing-changes.md)

## What it is

`git push` uploads your local commits to a remote branch, publishing your work so teammates can fetch it and so it is backed up outside your machine.

Pushing moves commits, not files: only work you have **committed** is sent. Uncommitted changes and untracked files stay exactly where they are.

Git accepts a push only if it is a **fast-forward** for the remote branch — that is, the remote branch has no commits you do not already have. If a teammate pushed in the meantime, your push is rejected so their work is never silently overwritten.

```mermaid
flowchart LR
    A[Your commits<br/>on local main] -->|git push| B[Remote main<br/>fast-forward]
    C[Teammate pushed first] -.->|"push rejected:<br/>fetch first"| A
```

## Why you need it

- To share finished work with your team and make it available for review in a pull request.
- To back up your commits: work that exists only on your laptop is one disk failure away from being lost.
- To trigger whatever the remote runs on new commits, such as CI checks or a deployment.

## Practical Example

### Step 1: Commit, then push

```bash
git add app.txt
git commit -m "feat: add app file"
git push
```

Plain `git push` works when your current branch has an **upstream** branch configured (Lesson 39) — which is automatic for branches you cloned or pushed with `-u`. The output confirms what moved:

```text
To https://github.com/username/repository.git
   471c9e8..0dd6668  main -> main
```

The remote `main` advanced from `471c9e8` to `0dd6668`. If everything is already published, Git answers `Everything up-to-date`.

### Step 2: The first push of a new project

A branch that has never been pushed has no upstream yet, so plain `git push` stops and tells you the exact command to run:

```text
fatal: The current branch main has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin main
```

Run it once — `git push -u origin main` is the short form — and plain `git push` works from then on. This is covered in detail in the next lesson.

### Step 3: When the push is rejected

If a teammate pushed to the same branch while you were working, your push is refused:

```text
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/username/repository.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
```

This is Git protecting your teammate's commits, not an error in your work. The fix is always the same rhythm:

```bash
git pull    # integrate their commits (merge or rebase, Lesson 35)
git push    # now your push is a fast-forward again
```

Resolve any conflict during the pull, then push. Never force your way past this rejection on a shared branch — that is what Lesson 41 is careful about.

### Previewing a push

```bash
git push --dry-run
```

This shows what would be sent without sending anything.

## Commands

| Command | What it does |
|---|---|
| `git push` | Push the current branch to its upstream branch |
| `git push origin main` | Push local `main` to `main` on `origin`, explicitly |
| `git push -u origin main` | First push: publish and set the upstream branch |
| `git push --dry-run` | Preview what would be pushed, sending nothing |
| `git status -sb` | Show how many commits you are ahead of the upstream |

## Common Mistakes

- **Pushing before committing:** uncommitted and untracked work is never pushed. If `git status` still shows your changes, commit them first.
- **Treating a rejection as a failure to force past:** `(fetch first)` and `(non-fast-forward)` mean the remote has work you lack. Pull, integrate, then push — do not reach for `--force`.
- **Pushing from the wrong branch:** `git push` publishes the branch you are on. Check `git branch` or `git status -sb` first, especially before pushing `main`.
- **Assuming a successful push means the work is merged:** pushing a feature branch only publishes it. It reaches `main` through a merge or a pull request.
- **Pushing secrets "just once":** a pushed commit is copied to every clone and stays in history even if you delete the file later. Keep secrets out of commits entirely.

## Exercise

1. In a practice repository connected to a remote, commit a change and push it with plain `git push`. Read the `old..new main -> main` line.
2. Run `git push` again and confirm `Everything up-to-date`.
3. Make a change without committing and run `git push --dry-run`; confirm nothing is sent, then commit and push for real.
4. Using two clones of the same repository, commit in both, push from the first, and try to push from the second. Read the rejection, then recover with `git pull` followed by `git push`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Pro Git: Working with Remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)

---

[Previous: Pulling Updates — `git pull`](35-pulling-updates.md) · [Index](README.md) · [Next: Pushing a New Branch — `git push -u origin branch`](37-pushing-a-new-branch.md)
