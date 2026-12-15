# Lesson 18: Cherry-Picking a Commit — `git cherry-pick`

[النسخة العربية](../../ar/git/18-cherry-picking-a-commit.md)

## What it is

`git cherry-pick` copies one specific commit from another branch and applies it as a new commit on your current branch. Unlike merging, which brings in a whole branch, cherry-picking takes only the commits you name.

The copied commit keeps the original changes, message, and author, but it gets a new hash because it now sits on a different parent.

```mermaid
flowchart LR
    A["main"] --> B["main work"]
    A --> C["fix: urgent bug<br/>(on feature)"]
    C --> D["feat: unfinished<br/>(on feature)"]
    B --> E["fix: urgent bug<br/>(copied onto main)"]
```

## Why you need it

- To bring an urgent bug fix from a feature branch into `main` (or a release branch) without taking the unfinished work around it.
- To move a commit that you accidentally made on the wrong branch.
- To backport a fix to an older release branch.

## Practical Example

Suppose a branch `feature` contains an urgent fix followed by unfinished work, and `main` needs only the fix.

1. Find the hash of the commit you want:

   ```bash
   git log --oneline feature
   ```

   ```text
   9f31c2a feat: unfinished
   ea2896c fix: urgent bug
   71197bb feat: base
   ```

2. Switch to the receiving branch and cherry-pick the fix:

   ```bash
   git switch main
   git cherry-pick ea2896c
   ```

   ```text
   [main 8a0be69] fix: urgent bug
    1 file changed, 1 insertion(+)
   ```

   The unfinished commit stays on `feature`; only the fix was copied, under the new hash `8a0be69`.

3. To record where the commit came from — helpful when backporting — add `-x`. Git appends a line to the message:

   ```bash
   git cherry-pick -x ea2896c
   ```

   ```text
   fix: urgent bug

   (cherry picked from commit ea2896ca1d45a931d8f9194b892f4b07f529d077)
   ```

4. To apply the changes without committing, so you can adjust them first:

   ```bash
   git cherry-pick -n ea2896c
   ```

   The changes are staged; review them with `git status` and commit when ready.

5. Several commits can be picked at once, either as a list or as a range. A range `A..B` picks the commits after `A` up to and including `B`, oldest first:

   ```bash
   git cherry-pick ea2896c 9f31c2a
   git cherry-pick main..feature
   ```

6. If the copied commit conflicts with your branch, Git pauses exactly as in a merge. Resolve the files, stage them, and continue — or cancel:

   ```bash
   git add app.txt
   git cherry-pick --continue
   # or: git cherry-pick --abort
   ```

## Commands

| Command | What it does |
|---|---|
| `git cherry-pick <hash>` | Copy one commit onto the current branch |
| `git cherry-pick <hash1> <hash2>` | Copy several commits, in the order given |
| `git cherry-pick A..B` | Copy the range of commits after `A` up to `B` |
| `git cherry-pick -x <hash>` | Copy and record the original hash in the message |
| `git cherry-pick -n <hash>` | Apply the changes staged, without committing |
| `git cherry-pick --continue` | Continue after resolving a conflict |
| `git cherry-pick --skip` | Skip the commit that is currently conflicting |
| `git cherry-pick --abort` | Cancel and restore the state before the cherry-pick |

## Common Mistakes

- **Cherry-picking instead of merging as a habit:** copied commits are duplicates. When the branches later merge, Git usually recognizes the change, but heavy cherry-picking makes history hard to follow. Prefer merging whole branches; cherry-pick for single, urgent, or backported fixes.
- **Picking a commit whose dependencies are missing:** if the fix builds on earlier commits from its branch, the cherry-pick may conflict or produce broken code. Check what the commit needs, and test after picking.
- **Picking onto the wrong branch:** like merge, cherry-pick applies to the branch you are currently on. Confirm with `git branch --show-current` first.
- **Expecting the hash to stay the same:** the copy is a new commit with a new hash. Use `-x` when you want the origin recorded.
- **Forgetting to commit after `-n`:** with `-n` nothing is committed yet; the changes sit in the staging area until you commit them yourself.
- **Cherry-picking a merge commit without `-m`:** Git refuses because a merge commit has two parents and it does not know which side to diff against. This is rare; prefer picking the individual commits instead.

## Exercise

1. In a practice repository, create a branch `feature` with two commits: a "fix" and an "unfinished" change.
2. Switch to `main`, commit something unrelated, then cherry-pick only the fix. Verify with `git log --oneline` and by listing the files.
3. Create a branch `release` from an older commit and cherry-pick the fix there with `-x`; read the resulting message with `git log -1`.
4. Cherry-pick a commit that conflicts with `main`, then cancel it with `git cherry-pick --abort`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-cherry-pick](https://git-scm.com/docs/git-cherry-pick)

---

[Previous: Interactive Rebase](17-interactive-rebase.md) · [Index](README.md) · [Next: Working with Multiple Worktrees — `git worktree`](19-working-with-multiple-worktrees.md)
