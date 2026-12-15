# Lesson 21: Restoring Stashed Work — `git stash pop/apply`

[النسخة العربية](../../ar/git/21-restoring-stashed-work.md)

## What it is

Restoring brings stashed changes back into your working folder. There are two ways:

- `git stash pop` restores the newest stash **and removes it** from the stash list.
- `git stash apply` restores a stash but **keeps it** in the list, so you can apply it again elsewhere.

Both work like a small merge: Git combines the stashed changes with your current folder, and if the same lines changed in both places, you resolve a conflict just as in a merge.

```mermaid
flowchart LR
    S["stash@{0}"] --> P["git stash pop<br/>restore + remove entry"]
    S --> A["git stash apply<br/>restore + keep entry"]
    P --> W["Changes back<br/>in your folder"]
    A --> W
```

## Why you need it

- To resume the work you shelved for an urgent task.
- To move changes to the correct branch: stash on the wrong branch, switch, then pop.
- To try the same changes on more than one branch with `apply`.

## Practical Example

1. Check what is stashed, then restore the newest entry and remove it from the list:

   ```bash
   git stash list
   git stash pop
   ```

   ```text
   On branch main
   Changes not staged for commit:
           modified:   app.txt

   Dropped refs/stash@{0} (51f3ca511229f02f5f61b1f9b34ecd713e150481)
   ```

   The `Dropped` line confirms the entry was removed after a successful restore. Your changes are back as uncommitted edits, ready to continue or commit.

2. To restore without removing the entry — for example to apply the same changes on another branch too — use `apply`:

   ```bash
   git stash apply
   ```

3. To restore a specific older entry instead of the newest, name it (quoted, so shells like zsh do not expand the braces):

   ```bash
   git stash apply 'stash@{1}'
   git stash pop 'stash@{1}'
   ```

4. By default, changes that were staged when you stashed come back **unstaged**. To restore the staged/unstaged split exactly as it was, add `--index`:

   ```bash
   git stash pop --index
   ```

5. If restoring conflicts with your current files, Git reports a conflict and — importantly — **keeps the stash entry**:

   ```text
   CONFLICT (content): Merge conflict in app.txt
   The stash entry is kept in case you need it again.
   ```

   Resolve the file as in the merge-conflict lesson (the markers label the sides `Updated upstream` and `Stashed changes`), stage it, and commit or continue working. Once you are satisfied, remove the kept entry yourself:

   ```bash
   git stash drop
   ```

6. To discard a stash without restoring it, or clear the whole list:

   ```bash
   git stash drop 'stash@{1}'
   git stash clear
   ```

   `clear` removes every entry at once and cannot be undone through the stash list, so check `git stash list` first.

## Commands

| Command | What it does |
|---|---|
| `git stash pop` | Restore the newest stash and remove its entry |
| `git stash apply` | Restore the newest stash and keep its entry |
| `git stash pop 'stash@{1}'` | Restore a specific entry and remove it |
| `git stash apply 'stash@{1}'` | Restore a specific entry and keep it |
| `git stash pop --index` | Restore, preserving which changes were staged |
| `git stash list` | List entries, newest first |
| `git stash show -p 'stash@{1}'` | Inspect an entry's diff before restoring |
| `git stash drop 'stash@{1}'` | Delete one entry without restoring it |
| `git stash clear` | Delete all entries |
| `git stash branch fix-branch 'stash@{0}'` | Restore onto a new branch created from the stash's base commit |

## Common Mistakes

- **Restoring onto the wrong branch:** a stash can be applied on any branch. Check `git branch --show-current` before popping, especially when the stash was made elsewhere.
- **Popping with a dirty folder:** if your current uncommitted changes touch the same lines as the stash, you get a conflict. Commit or stash your current work first, or restore onto a clean folder.
- **Losing the staged/unstaged split:** without `--index`, everything returns unstaged. If the split mattered, you must re-stage selectively — or pop with `--index` next time.
- **Assuming a conflicted pop removed the entry:** it did not; Git keeps it and says so. After resolving, drop it manually, otherwise you may apply the same work twice later.
- **Applying the same stash twice by accident:** because `apply` keeps the entry, it is easy to restore it again and duplicate changes. Prefer `pop` unless you deliberately need the entry kept.
- **Clearing the list to "tidy up":** `git stash clear` deletes every entry, including ones you meant to keep. Drop entries one by one after checking `git stash list`.
- **"No stash entries found.":** popping with an empty list is harmless; it simply means there is nothing to restore.

## Exercise

1. In a practice repository, stash a change with a message, then restore it with `git stash pop` and confirm the stash list is empty.
2. Stash again, restore with `git stash apply`, and confirm the entry remains. Drop it with `git stash drop`.
3. Stage a change, stash it, and pop it once without `--index` and once with `--index`, comparing `git status` each time.
4. Create a conflict on purpose: stash a change to a line, commit a different change to the same line, then pop. Resolve the conflict and drop the kept entry.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-stash](https://git-scm.com/docs/git-stash)
- [Pro Git: Stashing and Cleaning](https://git-scm.com/book/en/v2/Git-Tools-Stashing-and-Cleaning)

---

[Previous: Stashing Work in Progress — `git stash`](20-stashing-work-in-progress.md) · [Index](README.md) · [Next: Unstaging a File — `git restore --staged`](22-unstaging-a-file.md)
