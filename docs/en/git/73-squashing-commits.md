# Lesson 73: Squashing Commits

[النسخة العربية](../../ar/git/73-squashing-commits.md)

## What it is

Squashing combines several commits into a single commit. It turns a messy work-in-progress chain — `wip`, `fix typo`, `try again`, `finally works` — into one clean commit that describes the finished change.

```mermaid
flowchart LR
    A["wip"] --> B["fix typo"] --> C["try again"]
    D["feat: add search<br/>(one commit)"]
    C -.->|"squash"| D
```

Squashing is history rewriting (Lesson 71): the resulting commit is new, with a new hash.

## Why you need it

- To keep the project history readable: one commit per logical change (atomic commits, Lesson 87).
- To make review easier: reviewers see the final change, not your false starts.
- To make reverting or cherry-picking a feature a single operation.

## Practical Example

### Method 1: Interactive rebase (most common)

Suppose the last three commits should become one:

```bash
git log --oneline
git rebase -i HEAD~3
```

The editor lists the commits oldest first:

```text
pick a1b2c3d feat: add search box
pick d4e5f6a wip
pick 7890abc fix typo
```

Change `pick` to `squash` (or `s`) on every line except the first:

```text
pick a1b2c3d feat: add search box
squash d4e5f6a wip
squash 7890abc fix typo
```

Save and close. Git then opens the editor again with all three messages combined, so you can write one clean message. Delete the "wip" lines and keep a proper description.

Use `fixup` (or `f`) instead of `squash` when you want to discard that commit's message entirely without being asked to edit.

### Method 2: Soft reset

For squashing the last N commits into one, a soft reset is quicker:

```bash
git reset --soft HEAD~3
git commit -m "feat: add search"
```

`--soft` (Lesson 25) moves the branch back three commits but keeps all their changes staged, ready for a single new commit.

### Method 3: Squash a whole branch on merge

When merging a feature branch, you can collapse all its commits into one on the target branch:

```bash
git switch main
git merge --squash feature/search
git commit -m "feat: add search"
```

`git merge --squash` stages the branch's total changes without creating a merge commit and without recording the branch as merged. The feature branch still exists; delete it afterwards if you no longer need it. Many teams use this (or GitHub's "Squash and merge" button) so `main` gets one commit per feature.

## Commands

| Command | What it does |
|---|---|
| `git rebase -i HEAD~3` | Squash among the last 3 commits (`squash`/`fixup`) |
| `git reset --soft HEAD~3` + `git commit` | Collapse the last 3 commits into one |
| `git merge --squash branch` + `git commit` | Collapse a whole branch into one commit |
| `git log --oneline` | Inspect the chain before and after |

## Common Mistakes

- **Squashing shared commits:** if teammates already pulled those commits, squashing and force-pushing breaks their history. Squash only your own unpushed work, or your own branch before merging.
- **Squashing unrelated changes together:** one giant commit mixing a feature, a refactor, and a bug fix is the opposite of the goal. Squash to reach *atomic* commits, not to reach *one* commit.
- **Losing useful message details:** with `squash`, Git shows all messages so you can merge them thoughtfully. With `fixup`, messages are discarded — use it only for true throwaway commits.
- **Forgetting that `merge --squash` does not mark the branch merged:** Git will still consider the branch unmerged, so `git branch -d` may refuse to delete it; verify the changes landed, then use `-D` if appropriate.
- **Squashing across a merge commit with plain rebase:** interactive rebase flattens merges by default. Avoid rebasing ranges that contain merge commits unless you understand `--rebase-merges`.

## Exercise

1. In a practice repository, make three small commits with messages `wip`, `wip 2`, and `fix`.
2. Squash them into one with `git rebase -i HEAD~3`, writing a clean final message.
3. Make three more commits and squash them with the soft-reset method. Compare the experience.
4. Create a feature branch with two commits, then land it on `main` with `git merge --squash`. Check `git log --oneline --graph --all`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)
- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)
- [Git documentation: git-reset](https://git-scm.com/docs/git-reset)

---

[Previous: Changing a Commit Author or Date](72-changing-a-commit-author-or-date.md) · [Index](README.md) · [Next: Splitting a Large Commit](74-splitting-a-large-commit.md)
