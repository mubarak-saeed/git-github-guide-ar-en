# Lesson 24: Amending the last commit — `git commit --amend`

[النسخة العربية](../../ar/git/24-amending-the-last-commit.md)

## What it is

`git commit --amend` replaces your **most recent commit** with a new, corrected one. You can use it to fix the commit message, add a file you forgot, or include a small fix — without creating an extra "oops" commit.

Technically, Git does not edit the old commit: it creates a brand-new commit (with a new hash) and moves the branch to it. The old commit is abandoned.

```mermaid
flowchart LR
    A["... → C1 → C2<br/>(last commit)"] -->|"git commit --amend"| B["... → C1 → C2'<br/>(corrected, new hash)"]
```

## Why you need it

- You committed, then immediately noticed a typo in the commit message.
- You forgot to stage one file that belongs in the same commit.
- You spotted a small mistake in the code you just committed and want one clean commit instead of two.

## Practical Example

1. You committed a feature, then realize a line is missing:

   ```bash
   git add feature.txt
   git commit -m "feat: add feature"
   ```

2. Add the missing line, stage it, and amend — keeping the same message:

   ```bash
   git add feature.txt
   git commit --amend --no-edit
   ```

   `--no-edit` means "keep the existing message". `git log --oneline` still shows one feature commit, now containing both parts.

3. To fix only the message, amend with a new one:

   ```bash
   git commit --amend -m "feat: add complete feature"
   ```

   Without `-m` and without `--no-edit`, Git opens your editor with the current message so you can edit it.

4. If the commit has the wrong author (for example, you committed before configuring your name and email), fix it while amending:

   ```bash
   git commit --amend --reset-author --no-edit
   ```

> ⚠️ **Warning — never amend a published commit.** If you already pushed the commit and others may have pulled it, amending rewrites history: your branch and theirs will diverge, and pushing will require a force push. Amend only commits that exist solely on your machine. For a published commit, use `git revert` (Lesson 28).

## Commands

| Command | What it does |
|---|---|
| `git commit --amend` | Amend the last commit, editing its message in the editor |
| `git commit --amend --no-edit` | Amend the last commit, keeping its message |
| `git commit --amend -m "new message"` | Amend the last commit with a new message |
| `git commit --amend --reset-author --no-edit` | Amend and reset the author to your configured identity |
| `git log --oneline` | Verify there is still exactly one, corrected commit |

## Common Mistakes

- **Amending a commit you already pushed:** this rewrites published history and forces everyone else to reconcile divergent branches. Only amend local, unpushed commits.
- **Forgetting to stage the fix first:** `--amend` includes only what is staged, just like a normal commit. Stage the forgotten file with `git add` before amending.
- **Trying to amend an older commit:** `--amend` only ever touches the **last** commit. Changing older commits needs interactive rebase (Lesson 17).
- **Thinking the old commit is edited in place:** it is replaced by a new commit with a new hash. If you amended by mistake, the old commit can usually be found again with `git reflog` (Lesson 29).

## Exercise

1. In a practice repository, create `feature.txt`, stage it, and commit it with a deliberately vague message such as `"update"`.
2. Add another line to the file, stage it, and run `git commit --amend --no-edit`. Check `git log --oneline` — how many commits are there?
3. Fix the message with `git commit --amend -m "feat: add feature"` and verify with `git log -1`.
4. Note the commit hash before and after an amend. What changed, and why?

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Pro Git: Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

---

[Previous: Discarding file changes — `git restore`](23-discarding-file-changes.md) · [Index](README.md) · [Next: Soft reset — `git reset --soft`](25-soft-reset.md)
