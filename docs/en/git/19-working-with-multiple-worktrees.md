# Lesson 19: Working with Multiple Worktrees — `git worktree`

[النسخة العربية](../../ar/git/19-working-with-multiple-worktrees.md)

## What it is

Normally a repository has one working folder, and switching branches changes the files in that folder. `git worktree` lets one repository have several working folders at the same time, each checked out to a different branch. All folders share the same history and the same `.git` data; only the checked-out files and the current branch differ.

```mermaid
flowchart LR
    R["One repository<br/>(shared history)"] --> W1["myproject/<br/>branch: main"]
    R --> W2["myproject-hotfix/<br/>branch: hotfix"]
    R --> W3["myproject-review/<br/>branch: feature/login"]
```

## Why you need it

- To fix an urgent bug on `main` while your feature work stays untouched in its own folder — no stashing, no switching.
- To run or test two branches side by side, for example comparing behavior before and after a change.
- To review a teammate's branch in a separate folder without disturbing your own work.

## Practical Example

1. From inside your repository, add a worktree for a new `hotfix` branch in a sibling folder:

   ```bash
   git worktree add ../myproject-hotfix -b hotfix
   ```

   ```text
   Preparing worktree (new branch 'hotfix')
   HEAD is now at 6456ace feat: base
   ```

   The `-b` option creates the branch. To check out an existing branch instead, name it without `-b`: `git worktree add ../myproject-review feature/login`.

2. List all worktrees:

   ```bash
   git worktree list
   ```

   ```text
   /home/you/myproject         6456ace [main]
   /home/you/myproject-hotfix  6456ace [hotfix]
   ```

3. Work in the new folder as usual. Commits made there belong to `hotfix`; your original folder on `main` is unaffected:

   ```bash
   cd ../myproject-hotfix
   echo "fix" > fix.txt
   git add fix.txt
   git commit -m "fix: urgent bug"
   ```

4. When you are done, remove the worktree from the main repository:

   ```bash
   cd ../myproject
   git worktree remove ../myproject-hotfix
   ```

   Removing a worktree deletes its folder but **not** its branch; `hotfix` remains and can be merged or deleted as usual.

5. If you deleted a worktree folder manually instead of using `git worktree remove`, Git still lists it as `prunable`. Clean up the stale record with:

   ```bash
   git worktree prune
   ```

## Commands

| Command | What it does |
|---|---|
| `git worktree add ../folder -b hotfix` | New folder with a new branch `hotfix` |
| `git worktree add ../folder feature/login` | New folder checked out to an existing branch |
| `git worktree add --detach ../folder <commit>` | New folder at a commit, without a branch |
| `git worktree list` | List all worktrees with their branches |
| `git worktree remove ../folder` | Remove a worktree and its folder (branch is kept) |
| `git worktree prune` | Clean up records of manually deleted worktree folders |
| `git worktree lock ../folder` / `git worktree unlock ../folder` | Protect a worktree from removal/pruning, and release it |
| `git worktree move ../old ../new` | Move a worktree folder to a new path |

## Common Mistakes

- **Checking out the same branch twice:** a branch can be checked out in only one worktree at a time. Trying otherwise fails with `fatal: 'main' is already used by worktree at '...'`. Use a different branch, or `--detach` if you only need to look at a commit.
- **Deleting the folder manually:** the repository keeps a stale record and the branch stays "used" by the missing worktree. Prefer `git worktree remove`; if you already deleted the folder, run `git worktree prune`.
- **Removing a worktree with uncommitted changes:** Git refuses with `fatal: '../folder' contains modified or untracked files, use --force to delete it`. Commit or stash the work first; use `--force` only when you are sure nothing is needed.
- **Thinking each worktree is a separate clone:** they share one history. A commit made in one worktree is immediately visible in the others (`git log --all`), and deleting a branch affects all of them.
- **Nesting a worktree inside the main folder:** put worktrees next to the repository (for example `../myproject-hotfix`), not inside it, so the extra files do not appear as untracked in the main worktree.
- **Forgetting where you are:** each folder has its own current branch. Run `git branch --show-current` when you enter a worktree, just as you would after switching branches.

## Exercise

1. In a practice repository, add a worktree `../practice-hotfix` with a new branch `hotfix`.
2. Commit a fix inside the hotfix folder, then return to the main folder and confirm its files did not change, while `git log --oneline --all` shows the hotfix commit.
3. Try adding another worktree for `main` and read Git's refusal.
4. Remove the hotfix worktree with `git worktree remove`, then confirm with `git branch` that the `hotfix` branch still exists.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-worktree](https://git-scm.com/docs/git-worktree)

---

[Previous: Cherry-Picking a Commit — `git cherry-pick`](18-cherry-picking-a-commit.md) · [Index](README.md) · [Next: Stashing Work in Progress — `git stash`](20-stashing-work-in-progress.md)
