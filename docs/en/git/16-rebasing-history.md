# Lesson 16: Rebasing History — `git rebase`

[النسخة العربية](../../ar/git/16-rebasing-history.md)

## What it is

`git rebase` moves your branch's commits so they start from a newer point. If `main` advanced while you worked on `feature`, rebasing replays your feature commits one by one on top of the latest `main`, as if you had started the branch from there today.

Because the commits are replayed onto a different parent, they become new commits with new hashes, even though their changes and messages stay the same. The result is a straight, linear history without a merge commit.

```mermaid
flowchart LR
    A["base"] --> B["main work"]
    A --> C["feature work<br/>(old hash)"]
    B --> D["feature work replayed<br/>(new hash)"]
```

## Why you need it

- To update a feature branch with the latest `main` before merging, keeping history linear and easy to read.
- To test your work against the newest code early, instead of discovering integration problems at merge time.
- To prepare a clean branch for review: reviewers see only your commits, in order, on top of current `main`.

## Practical Example

1. Suppose `main` and `feature` both have new commits:

   ```bash
   git log --oneline --graph --all
   ```

   ```text
   * da4db59 feat: feature work
   | * 22da248 feat: main work
   |/
   * 22186d9 feat: base
   ```

2. Switch to the branch you want to move, and rebase it onto `main`:

   ```bash
   git switch feature
   git rebase main
   ```

   ```text
   Successfully rebased and updated refs/heads/feature.
   ```

3. The history is now linear, and the feature commit has a new hash:

   ```text
   * 953e870 feat: feature work
   * 22da248 feat: main work
   * 22186d9 feat: base
   ```

4. Merging into `main` is now a simple fast-forward:

   ```bash
   git switch main
   git merge feature
   ```

5. If a replayed commit conflicts with the new base, the rebase pauses with the same conflict markers you learned in the previous lesson. Resolve the file, stage it, and continue:

   ```bash
   git add app.txt
   git rebase --continue
   ```

   Or give up and return to the state before the rebase:

   ```bash
   git rebase --abort
   ```

   One warning about direction: during a rebase conflict, `HEAD` (the "ours" side above the `=======` line) is the branch you are rebasing *onto* (`main`), and the incoming side is your own commit being replayed. This feels reversed compared with a merge, so read the labels carefully.

## Commands

| Command | What it does |
|---|---|
| `git rebase main` | Replay the current branch's commits on top of `main` |
| `git rebase --continue` | Continue after resolving a conflict |
| `git rebase --skip` | Skip the commit that is currently conflicting |
| `git rebase --abort` | Cancel the rebase and restore the branch as it was |
| `git rebase --onto newbase oldbase` | Replay only the commits after `oldbase` onto `newbase` |
| `git log --oneline --graph --all` | Inspect the history before and after rebasing |

## Common Mistakes

- **Rebasing commits that others already have:** this is the golden rule of rebasing — do not rebase commits that exist outside your repository and that other people may have based work on. Because hashes change, teammates end up with duplicated, divergent copies of the same changes. Rebase your own unpublished work freely; merge shared work instead.
- **Rebasing in the wrong direction:** `git rebase main` while on `feature` moves `feature`. Running it while on `main` would rewrite `main` instead. Check `git branch --show-current` first.
- **Being surprised that hashes changed:** that is exactly what rebase does. If you already pushed the branch, pushing the rebased version requires a force push (covered in a later lesson on safe force pushing), which is another reason to rebase only your own branches.
- **Committing during a conflict instead of continuing:** after resolving and staging, run `git rebase --continue`, not `git commit`. Git reminds you of this in `git status`.
- **Using `--skip` without understanding it:** skipping drops that commit's changes from the branch. Use it only when the change is already present in the new base.
- **Rebasing with uncommitted changes:** Git refuses until you commit or stash them, to protect your work.

## Exercise

1. In a practice repository, commit on `main`, create a branch `feature`, and commit a new file there.
2. Return to `main`, commit a different file, then switch to `feature` and run `git rebase main`.
3. Compare `git log --oneline --graph --all` before and after, and note the changed hash of the feature commit.
4. Merge `feature` into `main` and confirm it is a fast-forward.
5. Repeat with both branches editing the same line, resolve the rebase conflict, and finish with `git rebase --continue`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)
- [Pro Git: Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)

---

[Previous: Resolving Merge Conflicts](15-resolving-merge-conflicts.md) · [Index](README.md) · [Next: Interactive Rebase](17-interactive-rebase.md)
