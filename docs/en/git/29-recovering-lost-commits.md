# Lesson 29: Recovering lost commits — `git reflog`

[النسخة العربية](../../ar/git/29-recovering-lost-commits.md)

## What it is

The **reflog** is Git's local diary of everywhere `HEAD` and your branch tips have pointed: every commit, reset, checkout, merge, and rebase is recorded. `git reflog` shows that diary.

This means a commit that "disappeared" — after a hard reset, a bad rebase, or deleting a branch — usually still exists in the repository and can be brought back, as long as you act before Git's garbage collection removes it (by default, reflog entries are kept for 90 days).

```mermaid
flowchart LR
    A["Commit C2<br/>(lost after reset --hard)"] --> B["git reflog<br/>find C2's hash / HEAD@{1}"]
    B --> C["git reset --hard HEAD@{1}<br/>or git branch recovered <hash>"]
    C --> D["C2 is back"]
```

## Why you need it

- You ran `git reset --hard` one commit too far and need the undone commit back.
- A rebase or amend went wrong and you want the state from before it.
- You deleted a branch that had commits not merged anywhere else.

## Practical Example

1. Suppose you committed important work, then accidentally reset it away:

   ```bash
   git add important.txt
   git commit -m "feat: important work"
   git reset --hard HEAD~1
   ```

   `important.txt` is gone and the commit is missing from `git log`.

2. Open the diary:

   ```bash
   git reflog
   ```

   ```text
   <hash> HEAD@{0}: reset: moving to HEAD~1
   <hash> HEAD@{1}: commit: feat: important work
   ```

   `HEAD@{1}` means "where HEAD pointed one step ago" — that is your lost commit. The hash on the left identifies it too.

3. Bring the branch back to it:

   ```bash
   git reset --hard 'HEAD@{1}'
   ```

   The quotes protect the braces from some shells. `important.txt` and the commit are back.

4. A safer alternative, when you are not sure: create a branch at the lost commit instead of moving your current branch:

   ```bash
   git branch recovered <commit-hash>
   git log --oneline recovered
   ```

   Inspect the recovered branch, and merge or cherry-pick from it only when you are certain.

5. To see the diary of a specific branch rather than `HEAD`:

   ```bash
   git reflog show main
   ```

> **Note:** The reflog is **local to your machine**. It is not pushed, not shared, and does not exist in a fresh clone. It also cannot recover work that was never committed — uncommitted edits destroyed by `git restore` or `git reset --hard` leave no reflog entry.

## Commands

| Command | What it does |
|---|---|
| `git reflog` | Show the diary of HEAD movements |
| `git reflog show main` | Show the diary of a specific branch |
| `git show 'HEAD@{1}'` | Inspect the commit HEAD pointed to one step ago |
| `git reset --hard 'HEAD@{1}'` | Move the current branch back to that commit |
| `git branch recovered <commit-hash>` | Create a branch at a lost commit, without moving yours |
| `git cherry-pick <commit-hash>` | Copy a single lost commit onto your branch |

## Common Mistakes

- **Waiting too long:** unreachable commits are eventually garbage-collected (reflog entries expire after 90 days by default, sooner for unreachable ones in some cases). Recover as soon as you notice the loss.
- **Expecting the reflog to save uncommitted work:** it records commits and HEAD movements only. Edits that were never committed cannot be recovered this way.
- **Resetting blindly to a reflog entry:** inspect first with `git show 'HEAD@{n}'` or create a `recovered` branch. A careless `--hard` can destroy current uncommitted work while rescuing old work.
- **Looking for the reflog on the remote:** it exists only in your local repository. A teammate's reflog cannot help you, and yours cannot help them.

## Exercise

1. In a practice repository, commit a file `important.txt`, then remove the commit with `git reset --hard HEAD~1`.
2. Run `git reflog` and find the lost commit. Which entry is it?
3. Inspect it with `git show 'HEAD@{1}'`, then restore it with `git reset --hard 'HEAD@{1}'` and verify the file is back.
4. Repeat the accident, but this time recover by creating a branch: `git branch recovered <hash>`. Compare the two approaches.
5. Run `git reflog show main` and identify the entries for your resets and commits.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-reflog](https://git-scm.com/docs/git-reflog)
- [Pro Git: Maintenance and Data Recovery](https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery)

---

[Previous: Reverting a published commit — `git revert`](28-reverting-a-published-commit.md) · [Index](README.md) · [Next: Cleaning untracked files — `git clean`](30-cleaning-untracked-files.md)
