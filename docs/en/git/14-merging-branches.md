# Lesson 14: Merging Branches — `git merge`

[النسخة العربية](../../ar/git/14-merging-branches.md)

## What it is

`git merge` combines the work of another branch into the branch you are currently on. You always merge *into* the current branch, so first switch to the branch that should receive the work, then name the branch whose work you want to bring in.

There are two common shapes:

- **Fast-forward:** if the current branch has not moved since the other branch split off, Git simply slides the current branch pointer forward. No new commit is created.
- **Merge commit:** if both branches have new commits, Git creates a special commit with two parents that joins the two histories.

```mermaid
flowchart LR
    A["main: base"] --> B["main: main work"]
    A --> C["feature: feature work"]
    B --> D["Merge commit<br/>on main"]
    C --> D
```

## Why you need it

- To bring a finished feature branch back into `main`.
- To update your feature branch with the latest work from `main`.
- To combine parallel work from several people into one history.

## Practical Example

1. Finish the work on a feature branch and commit it:

   ```bash
   git switch -c feature/login
   echo "login page" > login.txt
   git add login.txt
   git commit -m "feat: add login page"
   ```

2. Switch to the branch that receives the work, then merge:

   ```bash
   git switch main
   git merge feature/login
   ```

   If `main` had no new commits since the branch was created, you will see a fast-forward:

   ```text
   Updating 7e21567..0ce8b6f
   Fast-forward
    login.txt | 1 +
    1 file changed, 1 insertion(+)
   ```

3. If both branches moved forward, Git creates a merge commit and opens your editor with a prepared message such as `Merge branch 'feature/login'`. Save and close the editor to accept it. The result looks like:

   ```text
   Merge made by the 'ort' strategy.
    login.txt | 1 +
    1 file changed, 1 insertion(+)
   ```

4. View the joined history as a graph:

   ```bash
   git log --oneline --graph --all --decorate
   ```

5. After a successful merge, the feature branch is no longer needed and can be deleted safely:

   ```bash
   git branch -d feature/login
   ```

6. To force a merge commit even when a fast-forward is possible — useful when you want the history to show that a feature was integrated as a unit — use:

   ```bash
   git merge --no-ff feature/login
   ```

## Commands

| Command | What it does |
|---|---|
| `git merge feature/login` | Merge `feature/login` into the current branch |
| `git merge --no-ff feature/login` | Always create a merge commit, even if fast-forward is possible |
| `git merge --squash feature/login` | Stage the branch's combined changes without committing; you commit them as one commit |
| `git merge --abort` | Cancel a merge that stopped with conflicts and restore the pre-merge state |
| `git log --oneline --graph --all` | Draw the branch and merge history |
| `git branch --merged` | List branches already merged into the current one |
| `git branch -d feature/login` | Delete the branch after merging it |

## Common Mistakes

- **Merging in the wrong direction:** `git merge feature/login` brings `feature/login` into the branch you are on; it does not send your work to `feature/login`. Always check `git branch --show-current` first.
- **Merging with uncommitted changes:** commit or stash your work first. Git may refuse the merge if it would overwrite your local changes.
- **Expecting a merge commit every time:** a fast-forward creates no merge commit, and that is normal. Use `--no-ff` only if your team wants merge commits to mark each feature.
- **"Already up to date.":** this message means the other branch has nothing your branch does not already contain. Nothing went wrong.
- **Merging a branch that does not exist:** you will get `merge: nope - not something we can merge`. Check the name with `git branch`.
- **Panicking at a conflict:** if both branches changed the same lines, the merge pauses and asks you to resolve it. That is the subject of the next lesson; nothing is lost, and `git merge --abort` returns you to the state before the merge.
- **Deleting the branch before merging:** after deletion the work is harder to find. Merge first, then delete with the safe `git branch -d`.

## Exercise

1. In a practice repository, create a branch `feature/about`, add a file, and commit.
2. Switch to `main` and merge the branch. Note whether it was a fast-forward.
3. Repeat, but this time commit something on `main` before merging, and observe the merge commit in `git log --oneline --graph --all`.
4. Delete both feature branches with `git branch -d` and confirm with `git branch`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)
- [Pro Git: Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)

---

[Previous: Creating and Switching Branches — `git branch` and `git switch`](13-creating-and-switching-branches.md) · [Index](README.md) · [Next: Resolving Merge Conflicts](15-resolving-merge-conflicts.md)
