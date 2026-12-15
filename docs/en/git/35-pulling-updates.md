# Lesson 35: Pulling Updates — `git pull`

[النسخة العربية](../../ar/git/35-pulling-updates.md)

## What it is

`git pull` brings your current branch up to date with its remote counterpart in one step. It is exactly two operations combined:

1. `git fetch` — download the new commits (previous lesson).
2. Integrate them into your current branch — by merging, or by rebasing if you ask for it.

If your branch has no new local commits, the integration is a **fast-forward**: Git simply moves your branch pointer forward to the downloaded commit, with no merge commit and no conflicts.

```mermaid
flowchart LR
    A[Remote main] -->|"1. git fetch"| B[origin/main]
    B -->|"2. merge or rebase<br/>into your branch"| C[Your main<br/>up to date]
```

## Why you need it

- To start your day with your teammates' latest work before you build on top of it.
- To integrate remote changes after a rejected push (Lesson 36) — pull first, then push again.
- To update a branch before opening or updating a pull request, so it merges cleanly.

## Practical Example

### Step 1: Pull with a clean working directory

Commit or stash your work first, then:

```bash
git pull
```

When you are simply behind, the result is a fast-forward:

```text
Updating 471c9e8..0dd6668
Fast-forward
 app.txt | 1 +
 1 file changed, 1 insertion(+)
```

Your files now contain the new work, and `git status -sb` shows no ahead/behind counts.

### Step 2: When both sides have new commits

If you committed locally **and** a teammate pushed, the branches have **diverged**. Modern Git refuses to guess how to combine them:

```text
fatal: Need to specify how to reconcile divergent branches.
```

Choose one of the two strategies explicitly:

```bash
git pull --no-rebase   # merge: keeps both histories, adds a merge commit
git pull --rebase      # rebase: replays your commits on top of the remote ones
```

Merge is the safer default for shared branches; rebase keeps a straight-line history and is common for your own feature branch. Either way, if the same lines were changed on both sides you resolve the conflict exactly as in the merge-conflict lesson, then continue.

### Step 3: Set your default once

So plain `git pull` stops asking, save your choice:

```bash
git config --global pull.rebase false   # always merge
# or
git config --global pull.rebase true    # always rebase
```

A third option, `git config --global pull.ff only`, allows only fast-forwards and stops with an error when branches diverge — useful if you prefer to decide case by case.

### Pulling a specific branch

```bash
git pull origin main
```

This fetches `main` from `origin` and integrates it into the branch you are currently on. Plain `git pull` uses the upstream branch configured for your current branch (Lesson 39).

## Commands

| Command | What it does |
|---|---|
| `git pull` | Fetch and integrate the upstream branch into the current branch |
| `git pull origin main` | Fetch `main` from `origin` and integrate it into the current branch |
| `git pull --no-rebase` | Integrate with a merge commit when branches diverged |
| `git pull --rebase` | Replay your local commits on top of the remote commits |
| `git pull --ff-only` | Update only if it is a fast-forward; otherwise stop |
| `git config --global pull.rebase false` | Make merge the default pull strategy |
| `git config --global pull.rebase true` | Make rebase the default pull strategy |

## Common Mistakes

- **Pulling with uncommitted changes:** Git may refuse, or the incoming changes may collide with your edits. Commit or stash first, then pull.
- **Pulling while on the wrong branch:** pull integrates into the branch you are on. Check `git branch` or `git status` before pulling, especially `git pull origin main` while standing on a feature branch.
- **Being surprised by the divergent-branches error:** it is Git protecting you from an accidental merge or rebase. Pick `--no-rebase` or `--rebase`, or set `pull.rebase` once.
- **Pulling instead of fetching when you only wanted to look:** if you are mid-task and just want to see what is coming, use `git fetch` (previous lesson) and pull when you are ready.
- **Expecting pull to push your work:** pull only receives. Your local commits still need `git push` to reach the remote.

## Exercise

1. Using the two clones from the previous lesson's exercise, push a new commit from the first clone.
2. In the second clone, run `git pull` and confirm the fast-forward message and the updated file.
3. Now commit different files in both clones, push from the first, and run `git pull` in the second. Read the divergent-branches message, then finish with `git pull --no-rebase`.
4. Repeat the divergence and resolve it with `git pull --rebase` instead. Compare `git log --oneline --graph` after each approach.
5. Set your preferred default with `git config --global pull.rebase`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-pull](https://git-scm.com/docs/git-pull)
- [Pro Git: Working with Remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)

---

[Previous: Fetching Without Merging — `git fetch`](34-fetching-without-merging.md) · [Index](README.md) · [Next: Pushing Changes — `git push`](36-pushing-changes.md)
