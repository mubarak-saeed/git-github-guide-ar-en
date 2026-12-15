# Lesson 51: Comparing Branches or Commits

[النسخة العربية](../../ar/git/51-comparing-branches-or-commits.md)

## What it is

`git diff` compares two points in history, and `git log` with a range lists the commits between them. The key is the range notation:

- `A..B` (two dots): for `git log`, commits in `B` that are not in `A`. For `git diff`, the direct difference between the two snapshots.
- `A...B` (three dots): for `git diff`, the difference between the merge base (the common ancestor) and `B` — in other words, only what `B` itself changed since the branches split.

```mermaid
flowchart LR
    Base["merge base<br/>3a63a77"] --> Main["main<br/>docs: update manual"]
    Base --> Feature["feature<br/>feat: add feature line"]
    Main -. "git diff main..feature<br/>direct snapshot difference" .-> Feature
    Base -. "git diff main...feature<br/>only feature's own changes" .-> Feature
```

## Why you need it

- To review what a branch will bring in before merging it.
- To see which commits you have that another branch does not, and the reverse.
- To check how far ahead or behind your branch is.

## Practical Example

Assume `main` and `feature` split from a common commit. On `feature`, `src/app.txt` gained a line and `src/feature.txt` was added. On `main`, `docs/manual.md` gained a line.

1. List the commits `feature` has that `main` does not:

   ```bash
   git log --oneline main..feature
   ```

   ```text
   1c2dedc feat: add feature line
   ```

   And the reverse — what `main` has that `feature` does not:

   ```bash
   git log --oneline feature..main
   ```

   ```text
   341c725 docs: update manual on main
   ```

2. Compare the two snapshots directly (two dots):

   ```bash
   git diff --stat main..feature
   ```

   ```text
    docs/manual.md  | 1 -
    src/app.txt     | 1 +
    src/feature.txt | 1 +
    3 files changed, 2 insertions(+), 1 deletion(-)
   ```

   Note `docs/manual.md | 1 -`: going from `main` to `feature`, the line added on `main` appears as a deletion, because `feature` does not have it. This is the direct difference, not "what feature did".

3. Compare only what `feature` changed since the split (three dots):

   ```bash
   git diff --stat main...feature
   ```

   ```text
    src/app.txt     | 1 +
    src/feature.txt | 1 +
    2 files changed, 2 insertions(+)
   ```

   This is the view you usually want before merging or opening a pull request. The common ancestor it compares from is the merge base:

   ```bash
   git merge-base main feature
   git log --oneline -1 $(git merge-base main feature)
   ```

4. Compare any two commits the same way, for example the last two:

   ```bash
   git diff HEAD~1 HEAD
   ```

   ```text
   diff --git a/docs/manual.md b/docs/manual.md
   index 293c08b..c1899ab 100644
   --- a/docs/manual.md
   +++ b/docs/manual.md
   @@ -3,3 +3,4 @@ welcome
    common line one
    common line two
    common line three
   +main update
   ```

5. Count how far apart the branches are:

   ```bash
   git rev-list --left-right --count main...feature
   ```

   ```text
   1	1
   ```

   `main` is 1 commit ahead of the split point, and `feature` is 1 commit ahead — neither contains the other.

6. List the changed files with their status letters:

   ```bash
   git diff --name-status main..feature
   ```

   ```text
   M	docs/manual.md
   M	src/app.txt
   A	src/feature.txt
   ```

## Commands

| Command | What it does |
|---|---|
| `git log --oneline main..feature` | Commits in `feature` but not in `main` |
| `git log --oneline feature..main` | Commits in `main` but not in `feature` |
| `git diff main..feature` | Direct difference between the two snapshots |
| `git diff main...feature` | What `feature` changed since the merge base |
| `git diff --stat main...feature` | Same, as a file summary |
| `git diff HEAD~1 HEAD` | Difference between the last two commits |
| `git diff --name-status main..feature` | Changed files with status (A/M/D) |
| `git merge-base main feature` | The common ancestor commit |
| `git rev-list --left-right --count main...feature` | How many commits each side is ahead |

## Common Mistakes

- **Reading `main..feature` diff as "what feature did":** the two-dot diff also shows `main`'s own changes in reverse, like the `docs/manual.md | 1 -` line above. Use three dots for a branch review.
- **Swapping the order:** `git diff feature..main` is the exact reverse of `git diff main..feature` — additions become deletions. The first name is the "from" side.
- **Confusing `log` ranges with `diff` ranges:** `git log main..feature` and `git log main...feature` are different sets of commits (the three-dot log shows both sides). For `git diff`, three dots means "from the merge base".
- **Comparing against a stale branch:** if `main` moved on the remote, fetch first, or you will compare against an old snapshot.
- **Thinking comparing changes anything:** `git diff`, `git log`, and `git merge-base` are all read-only.

## Exercise

1. Create a branch, commit a change on it, then commit a different change on `main`.
2. List each side's commits with `git log --oneline main..feature` and `git log --oneline feature..main`.
3. Compare `git diff --stat main..feature` with `git diff --stat main...feature` and explain the difference.
4. Run `git rev-list --left-right --count main...feature` and check the numbers against the logs.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-diff](https://git-scm.com/docs/git-diff)
- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Git documentation: git-merge-base](https://git-scm.com/docs/git-merge-base)
- [Git documentation: git-rev-list](https://git-scm.com/docs/git-rev-list)

---

[Previous: History of a Specific File](50-history-of-a-specific-file.md) · [Index](README.md) · [Next: Viewing the Branch Graph](52-viewing-the-branch-graph.md)
