# Lesson 34: Fetching Without Merging — `git fetch`

[النسخة العربية](../../ar/git/34-fetching-without-merging.md)

## What it is

`git fetch` downloads the latest commits and branches from a remote into your local repository — **without touching your working files or your current branch**.

What it updates is your set of **remote-tracking branches**, such as `origin/main`: your local record of where the remote's `main` branch stood at the last fetch. After fetching, you can inspect exactly what is coming before you decide to merge it.

```mermaid
flowchart LR
    A[Remote<br/>main: new commits] -->|git fetch| B[origin/main<br/>updated locally]
    B -.->|"your main and files<br/>unchanged"| C[Local main]
    B -->|"merge or pull<br/>when you are ready"| C
```

## Why you need it

- To see what your teammates pushed before it lands in your working directory — the safe first step of every sync.
- To check how far behind (or ahead) your branch is: `git status` only knows about the remote as of your last fetch.
- To review incoming changes with `git log` and `git diff` before merging, so surprises are found early.
- To discover new branches others pushed, and — with `--prune` — to clean up records of branches they deleted.

## Practical Example

Suppose a teammate pushed a new commit to `main` on GitHub while you were working.

### Step 1: Check your status before fetching

```bash
git status -sb
```

```text
## main...origin/main
```

This looks up to date, but it only reflects your last fetch. Git does not contact the remote for `git status`.

### Step 2: Fetch

```bash
git fetch
```

```text
From https://github.com/username/repository
   471c9e8..0dd6668  main       -> origin/main
```

The line reads: the remote's `main` moved from commit `471c9e8` to `0dd6668`, and your `origin/main` record now points at the new commit. Your own `main` and your files have not changed at all.

### Step 3: See where you stand

```bash
git status -sb
```

```text
## main...origin/main [behind 1]
```

Now Git can tell you the truth: your `main` is one commit behind `origin/main`.

### Step 4: Inspect the incoming work

```bash
git log --oneline HEAD..origin/main
git diff HEAD..origin/main
```

The first command lists the commits you do not have yet; the second shows their combined changes. Nothing is merged until you say so — with `git merge origin/main`, or by pulling (next lesson).

### Useful options

Fetch from a specific remote, or one branch only:

```bash
git fetch origin
git fetch origin main
```

Fetch from every remote at once (useful with `origin` + `upstream`):

```bash
git fetch --all
```

Remove remote-tracking branches whose branch was deleted on the remote:

```bash
git fetch --prune
```

## Commands

| Command | What it does |
|---|---|
| `git fetch` | Download new commits from the default remote, merging nothing |
| `git fetch origin` | Fetch from the remote named `origin` |
| `git fetch origin main` | Fetch only the `main` branch from `origin` |
| `git fetch --all` | Fetch from all configured remotes |
| `git fetch --prune` | Also delete records of remote branches that no longer exist |
| `git status -sb` | Show ahead/behind counts against the upstream branch |
| `git log --oneline HEAD..origin/main` | List incoming commits you do not have yet |
| `git diff HEAD..origin/main` | Show the incoming changes before merging |

## Common Mistakes

- **Thinking fetch updates your files:** it does not. If `git status` says `behind 1` and your files look old, that is expected — merge or pull to apply the changes.
- **Trusting `git status` without fetching:** "up to date" only means "up to date with what you last downloaded". Fetch first when the answer matters.
- **Confusing `origin/main` with `main`:** `origin/main` is a read-only record that only fetch moves; you commit on `main`, never directly on `origin/main`.
- **Stale branch list:** branches deleted on the remote keep appearing in `git branch -r` until you run `git fetch --prune` (Lesson 38).
- **Fetching and then forgetting to integrate:** fetching alone never brings the work into your branch. The sync is finished only after a merge, rebase, or pull.

## Exercise

1. Clone a practice repository twice, into two folders, to simulate two teammates.
2. In the first clone, commit a change and push it.
3. In the second clone, run `git status -sb` and note that it still claims to be up to date. Then run `git fetch` and check `git status -sb` again.
4. In the second clone, list the incoming commit with `git log --oneline HEAD..origin/main` and view it with `git diff HEAD..origin/main`. Confirm your files did not change.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-fetch](https://git-scm.com/docs/git-fetch)
- [Pro Git: Working with Remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)

---

[Previous: Connecting a Remote — `git remote`](33-connecting-a-remote.md) · [Index](README.md) · [Next: Pulling Updates — `git pull`](35-pulling-updates.md)
