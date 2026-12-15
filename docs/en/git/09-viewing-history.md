# Lesson 9: Viewing History — `git log`

[النسخة العربية](../../ar/git/09-viewing-history.md)

## What it is

`git log` shows the project history: the list of previous commits, ordered from newest to oldest, with each commit's hash, author, date, and message.

Think of the history as a chain of commits, and `git log` reads that chain from the newest commit back to the beginning:

```mermaid
flowchart LR
    C1["Commit 1<br/>feat: add app"] --> C2["Commit 2<br/>docs: add guide"] --> C3["Commit 3<br/>fix: typo<br/>(HEAD)"]
```

`HEAD` points to the commit you are currently on, and it is usually the first one shown in the log.

## Why you need it

- To know what changed in the project, when, and who changed it.
- To find the hash of a specific commit so you can view its details in the next lesson with `git show`.
- To search the history for a particular change, word, or file.
- To review your work before pushing changes or sharing them with the team.

## Practical Example

Assume you have a repository with more than one commit.

1. Show the full log:

   ```bash
   git log
   ```

   Each commit shows information like:

   ```text
   commit 26f4339d25527d96b2f150e0a9d89c78298bd17f
   Author: Your Name <you@example.com>
   Date:   Tue Dec 15 18:00:00 2026 +0300

       docs: add guide
   ```

   If the log is long, Git opens a pager you navigate with the arrow keys. Press `q` to quit it.

2. Show the log in short form, one line per commit:

   ```bash
   git log --oneline
   ```

   ```text
   26f4339 docs: add guide
   4ccde23 feat: add app
   ```

   The short part at the start is the beginning of the hash, and it is usually enough to identify a commit.

3. Show only the last 5 commits:

   ```bash
   git log --oneline -n 5
   ```

4. Show a branch graph with the log:

   ```bash
   git log --graph --oneline --all --decorate
   ```

   `--all` shows all branches, and `--decorate` shows branch names next to commits, such as `(HEAD -> main)`.

5. Show a summary of the files changed in each commit:

   ```bash
   git log --stat
   ```

6. Show the history of a single file only:

   ```bash
   git log --oneline -- app.txt
   ```

   The `--` separates the command options from the file name, so Git does not confuse the two.

## Commands

| Command | What it does |
|---|---|
| `git log` | Show the full log |
| `git log --oneline` | One line per commit |
| `git log -n 5` | Only the last 5 commits |
| `git log --graph --oneline --all --decorate` | Draw the branches with their names |
| `git log --stat` | Summary of changed files and line counts |
| `git log -p` | Show the full diff of each commit |
| `git log --name-status` | Names of changed files and their status (A/M/D) |
| `git log --author="Your Name"` | Commits by a specific author |
| `git log --grep="fix"` | Search commit messages |
| `git log --since="1 week ago"` | Commits from the last week |
| `git log --oneline -- app.txt` | History of a specific file |

## Common Mistakes

- **The log does not show your current changes:** `git log` shows commits only. Changes that are not in a commit yet are visible with `git status` and `git diff`.
- **The pager will not exit:** if the screen stays stuck inside a long log, press `q`.
- **Running the command outside a repository:** you will get a `not a git repository` error. Enter the project folder first with `cd`.
- **Always copying the full hash:** the short part from `--oneline` is enough for most commands, as long as it is not ambiguous.
- **Thinking `git log` changes something:** it is a read-only command; it changes neither the project nor the history.

## Exercise

1. Enter any repository you have with at least 3 commits.
2. Show the log with `git log --oneline` and identify the newest commit.
3. Show the last two commits with a file summary: `git log -n 2 --stat`.
4. Search the messages for a word of your choice with `git log --grep="..." --oneline`.
5. Show the history of one file in the project, and note the difference from the full log.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Pro Git: Viewing the Commit History](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)

---

[Previous: Viewing Differences (Diff) — `git diff`](08-viewing-differences.md) · [Index](README.md) · [Next: Viewing a Commit or File — `git show`](10-viewing-a-commit-or-file.md)
