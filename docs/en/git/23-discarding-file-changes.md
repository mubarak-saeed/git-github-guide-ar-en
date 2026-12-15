# Lesson 23: Discarding file changes — `git restore`

[النسخة العربية](../../ar/git/23-discarding-file-changes.md)

## What it is

`git restore <file>` throws away your uncommitted edits to a tracked file and brings back the version from the last commit (more precisely, from the staging area, which normally matches the last commit).

> ⚠️ **Warning — this is destructive.** Discarded edits are **gone**. They were never committed, so Git has no copy of them and there is no undo. Read the file's diff before you discard it.

```mermaid
flowchart LR
    A["Last commit<br/>saved version"] -->|"git restore file.txt"| B["Working directory<br/>edits replaced by saved version"]
    C["Your uncommitted edits"] -.->|"discarded forever"| D["🗑"]
```

## Why you need it

- An experiment went wrong and you want the file back exactly as it was at the last commit.
- You edited a file by accident (a stray change, a wrong find-and-replace) and want a clean copy.
- You want to start a file over from a known-good state instead of untangling bad edits by hand.

## Practical Example

1. You made edits to `app.txt` that you no longer want. First, **look at what you are about to lose**:

   ```bash
   git diff -- app.txt
   ```

2. If you are sure, discard the edits:

   ```bash
   git restore app.txt
   git status -s
   ```

   The file no longer appears in `git status`: it matches the last commit again, and the edits are gone.

3. To discard changes in **all** tracked files at once:

   ```bash
   git restore .
   ```

   > ⚠️ **Warning:** `git restore .` discards every uncommitted edit in the current folder and below, with no confirmation and no undo. Run `git status` and `git diff` first.

4. To restore a file as it was in an **older commit** (instead of the latest):

   ```bash
   git restore --source=HEAD~1 -- app.txt
   ```

   This copies the file's content from the previous commit into your working directory as an unstaged change. Review it with `git diff`, then either commit it or discard it with `git restore app.txt`.

5. If a change is **staged** and you want to discard it completely, unstage and discard in one step:

   ```bash
   git restore --staged --worktree app.txt
   ```

   > ⚠️ **Warning:** this deletes both the staged version and the working-directory version of your edits.

## Commands

| Command | What it does |
|---|---|
| `git diff -- file.txt` | Review the edits before discarding them |
| `git restore file.txt` | Discard uncommitted edits to one file |
| `git restore file1.txt file2.txt` | Discard edits to several files |
| `git restore .` | Discard all uncommitted edits here and below |
| `git restore --source=HEAD~1 -- file.txt` | Copy the file's version from an older commit |
| `git restore --staged --worktree file.txt` | Discard staged and unstaged edits together |

## Common Mistakes

- **Discarding without reviewing:** once restored, uncommitted edits cannot be recovered — not even with `git reflog`, because they were never committed. Always run `git diff` first; if in doubt, stash the work instead (Lesson 20).
- **Expecting `git restore` to delete untracked files:** it only affects tracked files. New, untracked files (`??`) are untouched; removing them is `git clean` (Lesson 30).
- **Restoring a staged file and wondering why nothing changed:** plain `git restore file.txt` restores from the staging area, so a staged change survives. Unstage first (previous lesson) or use `--staged --worktree`.
- **Confusing `git restore` with `git restore --staged`:** without `--staged` your edits are deleted; with `--staged` only the staging mark is removed and the edits stay.

## Exercise

1. In a practice repository, edit a tracked file and view the change with `git diff`.
2. Discard it with `git restore <file>` and confirm `git status` is clean and the file matches the last commit.
3. Edit two files, then discard both with `git restore .`.
4. Create a new untracked file, run `git restore .`, and confirm the new file is still there. Why?
5. Use `git restore --source=HEAD~1 -- <file>` to bring back an older version, review it, then discard it again.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-restore](https://git-scm.com/docs/git-restore)
- [Pro Git: Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

---

[Previous: Unstaging a file — `git restore --staged`](22-unstaging-a-file.md) · [Index](README.md) · [Next: Amending the last commit — `git commit --amend`](24-amending-the-last-commit.md)
