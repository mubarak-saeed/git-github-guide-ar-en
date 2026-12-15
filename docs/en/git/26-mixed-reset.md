# Lesson 26: Mixed reset — `git reset --mixed`

[النسخة العربية](../../ar/git/26-mixed-reset.md)

## What it is

`git reset --mixed HEAD~1` moves your branch **one commit backwards** and **unstages** that commit's changes, but keeps them in your **working directory**. Your files keep their content; the changes simply become ordinary unstaged edits again, as if you had just typed them.

`--mixed` is the **default** mode of `git reset`: `git reset HEAD~1` and `git reset --mixed HEAD~1` are the same command.

```mermaid
flowchart LR
    A["... → C1 → C2<br/>(HEAD)"] -->|"git reset --mixed HEAD~1"| B["... → C1<br/>(HEAD)"]
    B --> C["C2's changes:<br/>in working directory, unstaged"]
```

## Why you need it

- You committed a mix of unrelated changes and want to split them into separate, logical commits.
- You committed the wrong files and want to choose again what goes into the commit.
- You want to undo a commit and re-stage its changes selectively, file by file or hunk by hunk.

## Practical Example

1. You committed a new file, then realize it should be split or reworked:

   ```bash
   git add a.txt
   git commit -m "feat: add a"
   ```

2. Undo the commit, keeping the changes unstaged:

   ```bash
   git reset --mixed HEAD~1
   git status -s
   ```

   ```text
   ?? a.txt
   ```

   The commit is gone, and because `a.txt` was created in that commit, it is now simply an untracked file again. Its content is untouched. (If the commit had *modified* an existing file instead, you would see ` M` — an unstaged modification.)

3. Stage only what belongs together, and commit in logical pieces:

   ```bash
   git add a.txt
   git commit -m "feat: add a"
   ```

4. Since `--mixed` is the default, this shorter form does exactly the same thing:

   ```bash
   git reset HEAD~1
   ```

5. A mixed reset also unstages everything without moving the branch, when you point it at the current commit:

   ```bash
   git reset HEAD
   ```

   This is the older equivalent of `git restore --staged .` (Lesson 22).

> **Note:** Like the soft reset, a mixed reset rewrites history — the undone commits leave the branch. Use it on local, unpushed commits only. For published commits, use `git revert` (Lesson 28). A mistaken reset can be recovered with `git reflog` (Lesson 29).

## Commands

| Command | What it does |
|---|---|
| `git reset --mixed HEAD~1` | Undo the last commit, keeping its changes unstaged |
| `git reset HEAD~1` | Same as above — `--mixed` is the default |
| `git reset --mixed HEAD~3` | Undo the last three commits, keeping all changes unstaged |
| `git reset HEAD` | Unstage everything without moving the branch |
| `git status -s` | Verify the changes are unstaged (` M` or `??`) |
| `git reflog` | Find the undone commit if you reset by mistake |

## Common Mistakes

- **Confusing the three resets:** `--soft` keeps changes **staged**, `--mixed` keeps them **unstaged**, and `--hard` **deletes** them (next lesson). When you type plain `git reset`, you get `--mixed`.
- **Resetting pushed commits:** this rewrites history and will diverge from everyone who already pulled. Reset only local work; revert published work.
- **Thinking a mixed reset deletes files:** it never touches file contents. A file created in the undone commit becomes untracked (`??`), not deleted.
- **Losing track of what was in the undone commit:** after the reset, `git status` and `git diff` show exactly what came back. Review before re-committing.

## Exercise

1. In a practice repository, commit two unrelated files in a single commit.
2. Undo it with `git reset --mixed HEAD~1` and inspect `git status -s`. How are the two files shown?
3. Stage and commit them separately, in two logical commits.
4. Stage some changes, then unstage everything with `git reset HEAD`. Compare with `git restore --staged .` from Lesson 22.
5. Explain in your own words: what is the difference between `--soft` and `--mixed`?

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-reset](https://git-scm.com/docs/git-reset)
- [Pro Git: Reset Demystified](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified)

---

[Previous: Soft reset — `git reset --soft`](25-soft-reset.md) · [Index](README.md) · [Next: Hard reset — `git reset --hard`](27-hard-reset.md)
