# Lesson 25: Soft reset — `git reset --soft`

[النسخة العربية](../../ar/git/25-soft-reset.md)

## What it is

`git reset --soft HEAD~1` moves your branch **one commit backwards**, but keeps all of that commit's changes in the **staging area**, ready to be committed again.

Nothing in your files changes, and nothing is unstaged. Only the branch pointer moves. It is the gentlest form of `git reset`, and the safest way to "un-commit".

```mermaid
flowchart LR
    A["... → C1 → C2<br/>(HEAD)"] -->|"git reset --soft HEAD~1"| B["... → C1<br/>(HEAD)"]
    B --> C["C2's changes:<br/>staged, ready to re-commit"]
```

`HEAD~1` means "one commit before the current one". `HEAD~2` goes back two commits, and so on.

## Why you need it

- You committed too early and want to add more work to the same commit.
- You want to redo the last commit with a better message or a different set of files, without losing anything.
- You made several small "work in progress" commits and want to combine them into one clean commit before sharing.

## Practical Example

1. You committed a new file, then decide the commit needs more work:

   ```bash
   git add a.txt
   git commit -m "feat: add a"
   git log --oneline
   ```

2. Undo the commit, keeping everything staged:

   ```bash
   git reset --soft HEAD~1
   git status -s
   ```

   ```text
   A  a.txt
   ```

   The commit is gone from `git log`, but `a.txt` is still staged (`A ` in the first column) and its content is untouched.

3. Make your extra changes, stage them, and commit again as one commit:

   ```bash
   git add .
   git commit -m "feat: add a with documentation"
   ```

4. To combine the last three commits into one, reset softly past all three, then commit once:

   ```bash
   git reset --soft HEAD~3
   git commit -m "feat: complete feature"
   ```

   All three commits' changes arrive in the staging area together.

> **Note:** A soft reset rewrites history — the undone commits disappear from the branch. That is fine for local, unpushed commits. Do not reset commits you have already pushed and others may have pulled; use `git revert` for those (Lesson 28). If you reset by mistake, `git reflog` can bring the commits back (Lesson 29).

## Commands

| Command | What it does |
|---|---|
| `git reset --soft HEAD~1` | Undo the last commit, keeping its changes staged |
| `git reset --soft HEAD~3` | Undo the last three commits, keeping all changes staged |
| `git status -s` | Verify the changes are staged (`A ` / `M ` in the first column) |
| `git log --oneline` | Verify the branch moved back |
| `git reflog` | Find the undone commit if you reset by mistake |

## Common Mistakes

- **Resetting pushed commits:** a soft reset rewrites history. If the commits are already shared, your next push will be rejected or need force, and teammates' branches will diverge. Reset only local work.
- **Expecting the files to change:** with `--soft`, your working directory and staging area are untouched — only the branch pointer moves. If you want the changes unstaged, that is `--mixed` (next lesson); if you want them deleted, that is `--hard` (Lesson 27).
- **Going back too far:** `HEAD~1` undoes one commit. Count carefully with `git log --oneline` before resetting several.
- **Panicking after a wrong reset:** the undone commits still exist and are listed by `git reflog`; Lesson 29 shows how to recover them.

## Exercise

1. In a practice repository, make two small commits, one file each.
2. Run `git reset --soft HEAD~1` and inspect `git log --oneline` and `git status -s`. Where did the second commit's changes go?
3. Commit again with a better message.
4. Make three tiny commits, combine them into one with `git reset --soft HEAD~3` followed by a single commit, and verify with `git log --oneline`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-reset](https://git-scm.com/docs/git-reset)
- [Pro Git: Reset Demystified](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified)

---

[Previous: Amending the last commit — `git commit --amend`](24-amending-the-last-commit.md) · [Index](README.md) · [Next: Mixed reset — `git reset --mixed`](26-mixed-reset.md)
