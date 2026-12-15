# Lesson 10: Viewing a Commit or File — `git show`

[النسخة العربية](../../ar/git/10-viewing-a-commit-or-file.md)

## What it is

`git show` displays the details of a single commit: its message, author, date, and the diff it introduced. It can also display the contents of a file as it was in an old commit, without changing your current files.

The difference, simply put:

- `git log` = the whole history list.
- `git show` = opening one item from the list and reading its details.

```mermaid
flowchart LR
    A["git log --oneline<br/>find a commit hash"] --> B["git show 26f4339<br/>show its details"]
    B --> C["git show 26f4339:app.txt<br/>show a file as it was then"]
```

## Why you need it

- To review exactly what a given commit changed before building on it or reverting it.
- To read an old version of a file without rolling the whole project back.
- To understand a teammate's work: what they added and what they removed in their last commit.

## Practical Example

1. Show the details of the last commit:

   ```bash
   git show
   ```

   With no hash, `git show` displays the current commit (`HEAD`) with its full diff.

2. Show a specific commit using the short hash from the previous lesson:

   ```bash
   git log --oneline
   git show 26f4339
   ```

3. Show only a summary of the files, without the diff:

   ```bash
   git show --stat HEAD
   ```

   And `HEAD~1` means the commit before last:

   ```bash
   git show --stat HEAD~1
   ```

4. Show only the names of the files a commit changed:

   ```bash
   git show --name-only --format= HEAD
   ```

5. Show the contents of a file as it was in an old commit:

   ```bash
   git show HEAD~1:app.txt
   ```

   The format is the commit hash, then `:`, then the file path. The output is printed to the screen only; your current file does not change.

6. If you want to save the old version into a new file for comparison:

   ```bash
   git show HEAD~1:app.txt > app-old.txt
   ```

   Careful: `>` overwrites the target file if it already exists, so choose a new name.

## Commands

| Command | What it does |
|---|---|
| `git show` | Details and diff of the last commit |
| `git show <hash>` | Details of a specific commit by hash |
| `git show --stat HEAD` | File summary of the last commit |
| `git show HEAD~1` | The commit before last |
| `git show --name-only --format= HEAD` | Names of changed files only |
| `git show HEAD:app.txt` | Contents of `app.txt` in the last commit |
| `git show <hash>:docs/guide.md` | Contents of a file in an old commit |
| `git show <hash>:app.txt > app-old.txt` | Save the old version to a new file |

## Common Mistakes

- **The file path is written from the repository root:** in `git show HEAD:docs/guide.md`, the path is relative to the repository root, not your current folder.
- **The file did not exist in that commit:** you will get an error like `path 'app.txt' does not exist in 'HEAD~1'`, meaning the file was created or renamed after that commit.
- **Forgetting the colon `:`:** `git show HEAD app.txt` shows that commit's diff for this file, while `git show HEAD:app.txt` shows the file's contents themselves. The difference is small, but the result is different.
- **Thinking viewing restores the file:** `git show` is read-only. Restoring an old version over your current file is the subject of a later restore lesson (`git restore`).
- **Using a wrong or too-short hash:** copy the short hash from `git log --oneline` exactly as shown.

## Exercise

1. Show the last commit with `git show` and read the diff: what was added and what was removed?
2. Show only its summary with `git show --stat HEAD` and compare the two results.
3. Pick a recently changed file and show its version before the last change with `git show HEAD~1:<path>`.
4. Save the old version to a new file with a different name, and compare it with the current version.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-show](https://git-scm.com/docs/git-show)

---

[Previous: Viewing History — `git log`](09-viewing-history.md) · [Index](README.md) · [Next: Ignoring Files — `.gitignore`](11-ignoring-files.md)
