# Lesson 28: Reverting a published commit — `git revert`

[النسخة العربية](../../ar/git/28-reverting-a-published-commit.md)

## What it is

`git revert <commit>` undoes a commit's changes by creating a **new commit** that does the exact opposite. The original commit stays in history; the revert commit cancels its effect.

Because history is only *added to* — never rewritten — revert is the safe way to undo a commit that has already been **published** (pushed and possibly pulled by others).

```mermaid
flowchart LR
    A["C1 → C2 (broken, published)"] -->|"git revert C2"| B["C1 → C2 → C3<br/>C3 = Revert C2, effect cancelled"]
```

## Why you need it

- A pushed commit broke something in production and must be undone immediately, without rewriting shared history.
- A merged feature turned out to be wrong and needs to come out cleanly, leaving a clear record of what happened and why.
- You need to undo an older commit, not just the last one — reset can only move the branch tip backwards, but revert can target any commit in history.

## Practical Example

1. The last commit introduced a broken change and is already published. Revert it:

   ```bash
   git revert HEAD
   ```

   Git opens your editor with a prepared message like `Revert "feat: broken change"`. Save and close to create the revert commit. To accept the prepared message without the editor:

   ```bash
   git revert --no-edit HEAD
   ```

2. Verify the result:

   ```bash
   git log --oneline
   ```

   ```text
   <hash> Revert "feat: broken change"
   <hash> feat: broken change
   ```

   Both commits are in history, and the files no longer contain the broken change.

3. To revert an **older** commit, name it by its hash from `git log --oneline`:

   ```bash
   git revert <commit-hash>
   ```

4. If you want to review or adjust the undo before committing it, use `--no-commit`: Git applies the reverse changes to the staging area and working directory, and you commit them yourself when ready:

   ```bash
   git revert --no-commit HEAD
   git status
   git commit -m "revert: remove broken change"
   ```

   If you change your mind midway, `git revert --abort` cancels the operation and restores the previous state.

> **Note:** If later commits changed the same lines, reverting can produce a **merge conflict**. Resolve it like any conflict (Lesson 15), then continue with `git revert --continue`. Reverting a *merge* commit is a special case that requires the `-m` option to say which parent to keep; avoid it unless you understand the consequences, because re-merging the same branch later becomes difficult.

## Commands

| Command | What it does |
|---|---|
| `git revert HEAD` | Undo the last commit with a new revert commit |
| `git revert --no-edit HEAD` | Revert, accepting the prepared message |
| `git revert <commit-hash>` | Revert a specific older commit |
| `git revert --no-commit HEAD` | Stage the reverse changes without committing yet |
| `git revert --abort` | Cancel a revert in progress |
| `git revert --continue` | Continue after resolving a conflict |
| `git log --oneline` | Verify the revert commit sits on top of history |

## Common Mistakes

- **Using reset on published commits instead of revert:** reset rewrites history and breaks everyone who pulled. Once a commit is shared, revert is the correct tool.
- **Thinking revert deletes the original commit:** it does not. Both the original and the revert remain visible in `git log` — that transparency is the point.
- **Expecting revert to be conflict-free:** if the same lines changed since, Git may need your help. Resolve the conflict, stage the files, and run `git revert --continue`.
- **Reverting a revert carelessly:** reverting a revert re-applies the original change. That is sometimes exactly what you want (bringing a feature back), but make sure it is intentional.

## Exercise

1. In a practice repository, make a commit that adds a line to a file, and pretend it is published.
2. Undo it with `git revert --no-edit HEAD` and inspect `git log --oneline`. How many commits are there now, and what does the file contain?
3. Make two more commits, then revert the older of the two by its hash.
4. Try `git revert --no-commit HEAD`, inspect `git status`, then cancel with `git revert --abort` (or reset the staged changes) and confirm the repository is back to normal.
5. Explain in your own words: when do you use `git reset`, and when `git revert`?

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-revert](https://git-scm.com/docs/git-revert)
- [Pro Git: Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

---

[Previous: Hard reset — `git reset --hard`](27-hard-reset.md) · [Index](README.md) · [Next: Recovering lost commits — `git reflog`](29-recovering-lost-commits.md)
