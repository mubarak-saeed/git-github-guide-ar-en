# Lesson 22: Unstaging a file — `git restore --staged`

[النسخة العربية](../../ar/git/22-unstaging-a-file.md)

## What it is

`git restore --staged <file>` removes a file's changes from the **staging area** and puts them back in the **working directory**. Nothing is deleted: your edits stay exactly as they are on disk; they are simply no longer marked as "ready for the next commit".

Think of it as the exact opposite of `git add` (Lesson 5).

```mermaid
flowchart LR
    A["Working directory<br/>your edited files"] -->|"git add"| B["Staging area"]
    B -->|"git restore --staged"| A
    B -->|"git commit"| C["History<br/>new commit"]
```

## Why you need it

- You staged a file by mistake — for example with `git add .` — and it does not belong in the next commit.
- You want to split your work into smaller, logical commits: unstage the unrelated file, commit the rest, then stage it again later.
- You staged a file, then realized you want to review or edit it more before it goes into a commit.

## Practical Example

Suppose you edited `app.txt` (a finished fix) and `notes.txt` (a draft), and staged both by accident:

1. Check what is staged:

   ```bash
   git add app.txt notes.txt
   git status -s
   ```

   ```text
   M  app.txt
   M  notes.txt
   ```

   The `M` in the first column means both files are staged.

2. Unstage only the draft:

   ```bash
   git restore --staged notes.txt
   git status -s
   ```

   ```text
   M  app.txt
   M notes.txt
   ```

   Now `app.txt` is still staged (`M `), while `notes.txt` is back to an unstaged change (` M`). The file itself was not touched — open it and your draft is still there.

3. Commit only what is staged:

   ```bash
   git commit -m "fix: correct app output"
   ```

4. To unstage everything at once:

   ```bash
   git restore --staged .
   ```

   Every staged change returns to the working directory, and nothing is lost.

> **Note:** Older tutorials use `git reset HEAD -- <file>` for this. It still works and does the same thing, but `git restore --staged` is the clearer, modern command.

## Commands

| Command | What it does |
|---|---|
| `git restore --staged file.txt` | Unstage one file, keeping its changes on disk |
| `git restore --staged file1.txt file2.txt` | Unstage several files at once |
| `git restore --staged .` | Unstage everything in the current folder and below |
| `git status -s` | Verify: staged changes show `M `, unstaged show ` M` |
| `git reset HEAD -- file.txt` | The older equivalent of unstaging |

## Common Mistakes

- **Fearing that unstaging deletes your work:** it does not. `--staged` only changes the staging area; the file on disk is untouched. Deleting changes is a different command (the next lesson), and it needs your explicit decision.
- **Confusing `git restore --staged` with `git restore`:** without `--staged`, `git restore file.txt` **discards** your edits to that file. The `--staged` flag is what makes this lesson's command safe.
- **Unstaging a brand-new file:** if the file was never committed, unstaging makes it untracked again (`??` in `git status -s`). That is normal — stage it again with `git add` when you are ready.
- **Expecting unstaging to undo a commit:** it cannot. Once changes are committed, you need `git reset` or `git revert` (later lessons in this section).

## Exercise

1. In a practice repository, edit two tracked files and stage both with `git add .`.
2. Run `git status -s` and confirm both show `M ` in the first column.
3. Unstage one file with `git restore --staged <file>` and check `git status -s` again. What changed, and what stayed the same?
4. Open the unstaged file and confirm your edits are still there.
5. Stage everything again, then unstage everything with `git restore --staged .`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-restore](https://git-scm.com/docs/git-restore)
- [Pro Git: Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

---

[Previous: Restoring stashed work — `git stash pop/apply`](21-restoring-stashed-work.md) · [Index](README.md) · [Next: Discarding file changes — `git restore`](23-discarding-file-changes.md)
