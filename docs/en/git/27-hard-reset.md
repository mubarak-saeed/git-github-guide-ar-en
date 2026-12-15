# Lesson 27: Hard reset — `git reset --hard`

[النسخة العربية](../../ar/git/27-hard-reset.md)

## What it is

`git reset --hard HEAD~1` moves your branch **one commit backwards** and makes your staging area and working directory **exactly match** that older commit. The undone commit's changes are removed from your files, and any uncommitted edits are wiped out too.

> ⚠️ **Warning — this is the most destructive reset.** Uncommitted changes destroyed by `--hard` are **gone forever**: they were never committed, so Git has no copy. The undone commits themselves can usually be recovered with `git reflog` (Lesson 29), but uncommitted work cannot.

```mermaid
flowchart LR
    A["... → C1 → C2<br/>(HEAD) + uncommitted edits"] -->|"git reset --hard HEAD~1"| B["... → C1<br/>(HEAD)"]
    B --> C["Files exactly match C1<br/>C2's changes and edits: gone"]
```

## Why you need it

- A local experiment in commits went completely wrong and you want to return to a known-good commit, discarding everything after it.
- Your working directory is a mess of half-finished edits and you want a perfectly clean copy of the last commit.
- You need to abandon a local commit entirely — not keep its changes staged (`--soft`) or unstaged (`--mixed`), but erase them from your files.

## Practical Example

1. Before anything else, **check what you are about to destroy**:

   ```bash
   git status
   git log --oneline
   ```

   If `git status` shows uncommitted work you might want, stash it first (Lesson 20) or commit it on a temporary branch.

2. Suppose the last commit created `temp.txt` and you also have an uncommitted edit in `app.txt`. Discard both:

   ```bash
   git reset --hard HEAD~1
   ```

   Git reports `HEAD is now at <hash> <message>`. Afterwards, `temp.txt` no longer exists, `app.txt` matches the older commit, and `git status` is clean.

3. To wipe only uncommitted edits and keep all commits, reset to the current commit:

   ```bash
   git reset --hard HEAD
   ```

   > ⚠️ **Warning:** this deletes every staged and unstaged edit in tracked files, with no confirmation and no undo. Untracked files (`??`) survive — removing those is `git clean` (Lesson 30).

4. To go back to a specific older commit by its hash (from `git log --oneline`):

   ```bash
   git reset --hard <commit-hash>
   ```

> ⚠️ **Warning — never hard-reset published history.** If the commits were already pushed and others pulled them, resetting and force-pushing rewrites shared history and breaks your teammates' branches. For a published commit, use `git revert` (next lesson), which undoes changes safely with a new commit.

## Commands

| Command | What it does |
|---|---|
| `git status` | **Always run first** — see what uncommitted work would be destroyed |
| `git reset --hard HEAD~1` | Undo the last commit and erase its changes from your files |
| `git reset --hard HEAD` | Erase all uncommitted edits, keeping every commit |
| `git reset --hard <commit-hash>` | Move the branch to a specific commit and match it exactly |
| `git reflog` | Find undone commits if you reset too far (Lesson 29) |

## Common Mistakes

- **Running `--hard` with uncommitted work you still need:** it is deleted instantly and permanently. Check `git status` first; stash or commit anything you might want.
- **Using `--hard` when `--soft` or `--mixed` was enough:** if you only wanted to redo the commit, the gentler resets keep your changes. Reach for `--hard` only when you truly want the changes gone.
- **Hard-resetting pushed commits and force-pushing:** this rewrites shared history. Published mistakes are fixed with `git revert`, not reset.
- **Expecting untracked files to disappear:** `--hard` only affects tracked files. New files (`??`) remain; see `git clean` (Lesson 30).
- **Assuming a hard reset is unrecoverable in every way:** undone *commits* usually survive in the reflog for a while and can be restored (Lesson 29). Uncommitted *edits* do not.

## Exercise

1. In a practice repository, make a commit, then add an uncommitted edit to a tracked file and create a new untracked file.
2. Run `git status` and predict what `git reset --hard HEAD` will and will not delete.
3. Run it and verify your prediction.
4. Make another commit, then remove it completely with `git reset --hard HEAD~1`. Confirm with `git log --oneline` and `git status`.
5. Find the removed commit in `git reflog` — you will learn to restore it in Lesson 29.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-reset](https://git-scm.com/docs/git-reset)
- [Pro Git: Reset Demystified](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified)

---

[Previous: Mixed reset — `git reset --mixed`](26-mixed-reset.md) · [Index](README.md) · [Next: Reverting a published commit — `git revert`](28-reverting-a-published-commit.md)
