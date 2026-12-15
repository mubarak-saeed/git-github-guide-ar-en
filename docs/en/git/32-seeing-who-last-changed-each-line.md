# Lesson 32: Seeing who last changed each line — `git blame`

[النسخة العربية](../../ar/git/32-seeing-who-last-changed-each-line.md)

## What it is

`git blame <file>` annotates every line of a file with the **commit that last changed it**: the commit hash, its author, and its date. Despite the name, the purpose is not blame — it is context: understanding *why* a line exists and *when* it arrived.

```mermaid
flowchart LR
    A["git blame app.txt"] --> B["Each line:<br/>hash + author + date"]
    B --> C["git show <hash><br/>full commit and message"]
    C --> D["Understand why the line exists"]
```

## Why you need it

- You found a confusing line and want the commit message that explains why it was written that way.
- A bug points at a specific line, and you need to know which commit introduced it (and what else that commit changed).
- You want to know who knows this part of the code best, so you can ask the right person.

## Practical Example

1. Annotate a file:

   ```bash
   git blame app.txt
   ```

   ```text
   ^<hash> (Author Name 2026-12-15 17:17:51 +0000 1) line1
   <hash>  (Author Name 2026-12-15 17:17:51 +0000 2) v2
   ```

   Each line shows: the hash of the commit that last touched it, the author, the date, the line number, and the line itself. A `^` before the hash means the line comes from the repository's first (boundary) commit for that file.

2. Focus on a few lines instead of the whole file:

   ```bash
   git blame -L 1,2 app.txt
   ```

   `-L 1,2` shows lines 1 to 2. This is the form you will use most: blame exactly the lines you are investigating.

3. Read the full story behind a line by showing its commit:

   ```bash
   git show <hash>
   ```

   The commit message and the rest of the change usually explain the line's purpose.

4. Useful variations:

   ```bash
   git blame --date=short app.txt
   git blame -e app.txt
   git blame -w app.txt
   ```

   `--date=short` shows only the date, `-e` shows the author's email instead of the name, and `-w` ignores whitespace-only changes, so reformatting does not hide the commit that really wrote the line.

5. If lines were **moved** from another file, `-C` asks Git to detect the move and credit the original commit:

   ```bash
   git blame -C app.txt
   ```

> **Note:** Blame shows the *last* commit to touch each line, which might be a formatting pass rather than the commit that introduced the logic. When that happens, use `-w`, or blame the file as it was before that commit: `git blame <commit>^ -- app.txt`.

## Commands

| Command | What it does |
|---|---|
| `git blame file.txt` | Annotate every line with its last-changing commit |
| `git blame -L 10,20 file.txt` | Annotate only lines 10 to 20 |
| `git blame --date=short file.txt` | Show short dates |
| `git blame -e file.txt` | Show author emails instead of names |
| `git blame -w file.txt` | Ignore whitespace-only changes |
| `git blame -C file.txt` | Detect lines moved or copied from other files |
| `git blame <commit>^ -- file.txt` | Blame the file as it was before a commit |
| `git show <commit-hash>` | Read the full commit behind a line |

## Common Mistakes

- **Using blame to assign fault:** the author of a line is the person who can explain it, not necessarily the person who caused a bug. Use blame for context and questions, not accusations.
- **Trusting the last touch blindly:** a reformat or rename commit can claim every line. Combine blame with `-w` and `git show` to find the meaningful change.
- **Blaming the whole large file:** output becomes unreadable. Narrow it with `-L` to the lines you actually care about.
- **Forgetting uncommitted lines:** lines you edited but have not committed appear as `Not Committed Yet`. Commit first if you want them attributed.

## Exercise

1. In a practice repository, create a file with a few lines and commit it. Then edit one line and add another, and commit again.
2. Run `git blame <file>` and identify which commit owns each line.
3. Use `git blame -L` to show only the lines from the second commit.
4. Take one hash from the output and run `git show <hash>`. Does the commit message explain the line?
5. Reformat the file's whitespace only, commit, and compare `git blame` with `git blame -w`. What difference does `-w` make?

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-blame](https://git-scm.com/docs/git-blame)
- [Pro Git: Debugging with Git](https://git-scm.com/book/en/v2/Git-Tools-Debugging-with-Git)

---

[Previous: Finding the commit that introduced a bug — `git bisect`](31-finding-the-commit-that-introduced-a-bug.md) · [Index](README.md) · [Next: Connecting a remote — `git remote`](33-connecting-a-remote.md)
