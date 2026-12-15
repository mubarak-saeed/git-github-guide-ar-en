# Lesson 71: Rewriting History

[النسخة العربية](../../ar/git/71-rewriting-history.md)

## What it is

Rewriting history means replacing existing commits with new, corrected versions: fixing a message, changing an author, squashing several commits into one, or removing a file from every commit.

The key fact to understand: **a commit's hash is computed from its content** — its tree, message, author, dates, and parent. Change any of these and you get a *different* commit with a *different* hash. And because each commit points to its parent, rewriting one commit forces Git to recreate **every commit after it** as well, even if their content did not change.

```mermaid
flowchart LR
    A["A"] --> B["B (typo in message)"] --> C["C"]
    A --> B2["B' (fixed message)"] --> C2["C' (same content,<br/>new hash)"]
```

The old commits are not deleted immediately; they become unreachable and stay recoverable through the reflog for a while. But your branch now points at the new chain.

## Why you need it

- To clean up your own work before sharing it: fix message typos, squash "wip" commits, split a messy commit.
- To correct metadata, such as a wrong author name or email.
- In an emergency, to remove a sensitive file from all history (Lesson 75).

## The Golden Rule

> **Never rewrite commits that other people have already based work on.**

Once you push commits and teammates pull them, rewriting creates a parallel history. Their next pull produces confusing merges, duplicated commits, or conflicts. Rewriting is safe mainly for:

- Commits that exist only on your machine (not pushed yet).
- Your own feature branch that nobody else uses — and even then, tell your team before force-pushing.

If a published commit is wrong, prefer `git revert` (Lesson 28), which adds a new commit instead of changing history.

## Practical Example

### 1. Make a backup first

Before any rewrite, point a branch at the current state so you can return:

```bash
git branch backup-before-rewrite
```

### 2. Rewrite the last commit

```bash
git commit --amend -m "feat: add login form"
```

`--amend` replaces the last commit with a new one (Lesson 24). Its hash changes.

### 3. Rewrite older commits with interactive rebase

To fix the message of the second-to-last commit:

```bash
git rebase -i HEAD~3
```

In the editor, change `pick` to `reword` on that commit's line, save, and Git will reopen the editor so you can fix the message. Interactive rebase (Lesson 17) is the main rewriting tool: `reword`, `edit`, `squash`, `fixup`, and `drop` all rewrite history.

Afterwards, compare hashes:

```bash
git log --oneline
```

You will see that the edited commit **and every commit after it** have new hashes, while earlier commits keep theirs.

### 4. If you already pushed

Updating the remote now requires a force push, because the histories have diverged:

```bash
git push --force-with-lease
```

`--force-with-lease` (Lesson 41) refuses to overwrite if someone else pushed in the meantime. Only do this on branches that are yours alone, and warn anyone who might have pulled them — they will need to reset their local copy to the new history.

### 5. Undoing a rewrite

If the rewrite went wrong, the reflog remembers where your branch was:

```bash
git reflog
git reset --hard HEAD@{1}   # or the entry from before the rebase
```

Or simply reset to your backup branch from step 1.

## Commands

| Command | What it does |
|---|---|
| `git branch backup-before-rewrite` | Safety pointer before rewriting |
| `git commit --amend` | Replace the last commit |
| `git rebase -i HEAD~3` | Rewrite the last 3 commits interactively |
| `git push --force-with-lease` | Publish rewritten history safely |
| `git reflog` | Find where the branch pointed before the rewrite |
| `git reset --hard <old-hash>` | Abandon the rewrite and go back |

## Common Mistakes

- **Rewriting shared history:** rebasing or amending commits on a branch your team uses, then force-pushing. This is the fastest way to break everyone's clone.
- **Forgetting that descendants change too:** a pull request, tag, or deployment referencing an old hash now points at a commit that is no longer on the branch.
- **Using `--force` instead of `--force-with-lease`:** plain `--force` can silently erase a teammate's push.
- **Rewriting without a backup:** the reflog usually saves you, but a backup branch is simpler and survives longer.
- **Thinking rewriting erases data instantly:** old commits remain in the repository (and in other clones) until garbage collection. For secrets, see Lesson 75 — and rotate the secret regardless.

## Exercise

1. In a practice repository, create three commits, the middle one with a typo in its message.
2. Create a backup branch, then fix the typo with `git rebase -i HEAD~3` and `reword`.
3. Run `git log --oneline` and note which hashes changed and which did not.
4. Undo the rewrite using the reflog, confirm the typo is back, then redo the fix.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)
- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Pro Git: Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History)

---

[Previous: Bare Repositories](70-bare-repositories.md) · [Index](README.md) · [Next: Changing a Commit Author or Date](72-changing-a-commit-author-or-date.md)
