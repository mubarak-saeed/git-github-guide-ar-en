# Lesson 8: Viewing Differences (Diff) — `git diff`

[النسخة العربية](../../ar/git/08-viewing-differences.md)

## What it is

`git diff` shows, **line by line**, what changed in your files before you commit it. Added lines start with `+`, removed lines start with `-`, and surrounding lines are shown for context.

```mermaid
flowchart LR
    A["Last commit"] -->|"git diff --staged"| B["Staging Area"]
    B -->|"git diff"| C["Working Directory"]
    A -->|"git diff HEAD"| C
```

In other words, each form of the command compares two different places, and choosing the right form is the key to understanding it.

## Why you need it

- To review your work before committing and make sure you left no experiment code, secrets, or unintended changes behind.
- To write an accurate commit message that describes what actually changed.
- To understand exactly what you added to the staging area before it becomes part of the history.

## Practical Example

1. Edit a file you have already committed — for example, add a line to `a.txt`.
2. Show the diff:

```bash
git diff
```

You will see output like:

```diff
diff --git a/a.txt b/a.txt
index ce01362..97531f3 100644
--- a/a.txt
+++ b/a.txt
@@ -1 +1,2 @@
 hello
+hello2
```

How to read it:

- `--- a/a.txt` and `+++ b/a.txt`: the old and new versions of the file.
- `@@ -1 +1,2 @@`: the position of the change — it started at line 1 with a length of one line, and now has a length of two lines.
- A line starting with a space (` hello`): unchanged context.
- A line starting with `+`: an added line. A deleted line would start with `-`.

3. Now stage the file and try the diff again:

```bash
git add a.txt
git diff
```

Nothing appears! Plain `git diff` compares the working directory with the staging area, and after staging the two are identical.

4. To show what you staged, compared with the last commit:

```bash
git diff --staged
```

(`git diff --cached` is another name for the same command.)

## Commands

```bash
# Unstaged changes: working directory vs. staging area
git diff

# Staged changes: staging area vs. last commit
git diff --staged

# All changes at once: working directory vs. last commit
git diff HEAD

# Diff for a single file only
git diff file.txt
git diff --staged file.txt

# A statistical summary instead of full lines
git diff --stat

# Names of changed files only
git diff --name-only

# Compare two commits (using the short hashes from git log --oneline)
git diff abc1234 def5678
```

## Common Mistakes

- **`git diff` shows nothing despite changes existing**: usually because the changes are already staged — use `git diff --staged`. Or because the file is new and untracked; new files do not appear in `git diff` until you stage them for the first time.
- **Committing without reviewing the diff**: a bad habit that leaks temporary debugging code (`console.log`, for example) into the history. Make `git diff` and `git diff --staged` a fixed step before every commit.
- **Mixing up the directions**: `git diff` is for unstaged changes, `--staged` for staged ones, and `HEAD` for everything. If in doubt, start with `git diff HEAD` to see the full picture.
- **Reading every line in huge files**: use `--stat` or `--name-only` first to identify the files, then inspect each file on its own.

## Exercise

1. In a practice repository with a committed file, edit an existing line, add a new line, and delete a third line.
2. Run `git diff` and identify in the output: the added lines, the removed lines, and the `@@` position line.
3. Stage the file, then compare the output of `git diff`, `git diff --staged`, and `git diff HEAD`. Explain to yourself why they differ.
4. Edit the file again without staging it, run the three commands once more, and note where the new change appears in each.
5. Commit everything, then run `git diff --stat HEAD~1 HEAD` to see a summary of the last commit.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-diff](https://git-scm.com/docs/git-diff)

---

[Previous: Commit Messages and Conventional Commits](07-commit-messages.md) · [Index](README.md) · [Next: Viewing History](09-viewing-history.md)
