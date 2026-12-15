# Lesson 50: History of a Specific File

[النسخة العربية](../../ar/git/50-history-of-a-specific-file.md)

## What it is

Adding a file path after `--` to `git log` limits the history to commits that touched that file. With `--follow`, Git also continues past renames, so you see the file's history under its old names too.

```mermaid
flowchart LR
    A["docs/guide.md<br/>added"] --> B["renamed to<br/>docs/manual.md"]
    B --> C["git log -- docs/manual.md<br/>sees only the rename commit"]
    B --> D["git log --follow -- docs/manual.md<br/>sees the rename and the addition"]
```

## Why you need it

- To see who changed a file, when, and why, before editing it.
- To find the commit that created a file.
- To trace a file that was renamed or moved, instead of thinking it is new.

## Practical Example

Assume `src/app.txt` was added, then changed twice, and `docs/guide.md` was later renamed to `docs/manual.md` with `git mv`.

1. Show the history of one file:

   ```bash
   git log --oneline -- src/app.txt
   ```

   ```text
   3a63a77 docs: clarify TODO wording
   f718860 refactor: rename login to signin
   1aa91f9 feat: add app and guide
   ```

   Only commits that touched `src/app.txt` appear; commits that changed other files are skipped. The `--` separates options from the path.

2. Show the history of the renamed file, without `--follow`:

   ```bash
   git log --oneline -- docs/manual.md
   ```

   ```text
   9a3b8c7 docs: rename guide to manual
   ```

   The history appears to start at the rename, because before that the file had a different name.

3. Add `--follow` to continue past the rename:

   ```bash
   git log --oneline --follow -- docs/manual.md
   ```

   ```text
   9a3b8c7 docs: rename guide to manual
   1aa91f9 feat: add app and guide
   ```

4. Add `--name-status` to see the rename itself, with its similarity score:

   ```bash
   git log --follow --name-status --oneline -- docs/manual.md
   ```

   ```text
   9a3b8c7 docs: rename guide to manual
   R086	docs/guide.md	docs/manual.md
   1aa91f9 feat: add app and guide
   A	docs/guide.md
   ```

   `R086` means Git detected a rename with 86% content similarity; `A` means the file was added.

5. Find only the commit that created a file with `--diff-filter=A`:

   ```bash
   git log --oneline --diff-filter=A -- src/app.txt
   ```

   ```text
   1aa91f9 feat: add app and guide
   ```

6. Show the diffs for the file's changes with `-p`:

   ```bash
   git log -p --oneline -n 1 -- src/app.txt
   ```

   ```text
   3a63a77 docs: clarify TODO wording
   diff --git a/src/app.txt b/src/app.txt
   index 5d9477b..a23f6fc 100644
   --- a/src/app.txt
   +++ b/src/app.txt
   @@ -1,4 +1,4 @@
    hello world
    signin feature
   -TODO: add tests
   +TODO: add unit tests
    TODO: add docs
   ```

7. To see who last changed each line of the file, use `git blame` (covered in the undoing and fixing section):

   ```bash
   git blame src/app.txt
   ```

## Commands

| Command | What it does |
|---|---|
| `git log --oneline -- src/app.txt` | Commits that touched the file |
| `git log --oneline --follow -- docs/manual.md` | Same, continuing past renames |
| `git log --follow --name-status --oneline -- file` | Show renames (`R`) and additions (`A`) |
| `git log -p -- src/app.txt` | File history with diffs |
| `git log --stat -- src/app.txt` | File history with change summaries |
| `git log --oneline --diff-filter=A -- src/app.txt` | Only the commit that added the file |
| `git log --oneline --all -- src/app.txt` | File history across all branches |
| `git blame src/app.txt` | Who last changed each line |

## Common Mistakes

- **Forgetting `--follow` after a rename:** without it, the history stops at the rename and the file looks brand new.
- **Expecting `--follow` to work for several files:** it works for a single file path only.
- **Omitting `--` before the path:** if a file name looks like a branch or option, Git may complain or misread it. `git log -- file` is always unambiguous.
- **Thinking a missing commit means no change:** history simplification can hide commits whose change to the file was later undone by a merge. Add `--full-history` when a commit seems missing.
- **Confusing file history with line history:** `git log -- file` lists commits; `git blame` shows which commit last touched each line.

## Exercise

1. Pick a file in your project and show its history with `git log --oneline -- <file>`.
2. Rename a file with `git mv`, commit, and compare the history with and without `--follow`.
3. Use `--name-status` to see the rename score, then `--diff-filter=A` to find the file's first commit.
4. Show the file's latest change with `git log -p -n 1 -- <file>`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Git documentation: git-blame](https://git-scm.com/docs/git-blame)
- [Pro Git: Viewing the Commit History](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)

---

[Previous: Searching History — `git log -S` and `git log -G`](49-searching-history.md) · [Index](README.md) · [Next: Comparing Branches or Commits](51-comparing-branches-or-commits.md)
