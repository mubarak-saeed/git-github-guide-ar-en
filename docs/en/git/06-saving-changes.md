# Lesson 6: Creating a Commit — `git commit`

[النسخة العربية](../../ar/git/06-saving-changes.md)

## What it is

`git commit` takes everything you added to the staging area and saves it as a **permanent snapshot** — a commit — in the project's history, together with a commit message describing the change. Every commit has a unique hash, such as `a7189ed`, and you can return to it at any time.

```mermaid
flowchart LR
    A["Working directory"] -->|"git add"| B["Staging area"]
    B -->|"git commit"| C["Commit 1"]
    C --> D["Commit 2"]
    D --> E["Commit 3"]
```

Each commit points to the one before it, forming a complete history of your project.

## Why you need it

- To save your work at safe restore points: if something breaks later, you can go back to any earlier commit.
- To document how the project evolved: what changed, when, and why (through the commit message).
- The commit is the unit you share with your team: what you later push to GitHub is your commits.

## Practical Example

1. Edit a file or create a new one, such as `index.html`.
2. Add it to the staging area:

```bash
git add index.html
```

3. Create a commit with a clear message:

```bash
git commit -m "feat: add home page"
```

4. You will see output like this:

```text
[main fde2ec8] feat: add home page
 1 file changed, 10 insertions(+)
 create mode 100644 index.html
```

- `main`: the name of the current branch.
- `fde2ec8`: the beginning of the commit's hash.
- The second line: a summary of what changed.

5. Confirm the working directory is clean:

```bash
git status
```

You will see: `nothing to commit, working tree clean`.

## Commands

```bash
# Commit what is staged, with a message
git commit -m "describe the change"

# Stage all modified tracked files and commit in one step
# Note: this does not include new, untracked files
git commit -am "describe the change"

# Open your text editor to write a longer commit message (title + explanation)
git commit

# Show recent commits briefly, to verify
git log --oneline
```

## Common Mistakes

- **Committing without staging anything**: if you forgot `git add`, you will see `no changes added to commit`. Stage the changes first, then commit.
- **Assuming `git commit -am` includes everything**: the `-a` option stages only files that are **already tracked**. A new, untracked file needs an explicit `git add` the first time.
- **Huge commits that mix everything together**: a bug fix, a new feature, and reformatting in a single commit make review and rollback hard. Keep each commit to one purpose (an atomic commit).
- **Vague commit messages** such as `update` or `fix`: a month later, you will not know what happened. Writing good messages is the next lesson.
- **Assuming a commit uploads your work to GitHub**: a commit is local to your computer only. Uploading is done with `git push`, in a later lesson.

## Exercise

1. In a practice repository, create a `notes.txt` file and write one line in it.
2. Stage it and commit it with a clear message.
3. Add a second line and commit it with `git commit -am` and a suitable message.
4. Create a new file, `todo.txt`, and try to commit it directly with `git commit -am`. What happened, and why?
5. Stage `todo.txt` and commit it, then run `git log --oneline` and look at the chain of three commits.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Pro Git: Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

---

[⬅ Previous: Staging Files](05-staging-files.md) · [Index](README.md) · [Next: Commit Messages and Conventional Commits ➡](07-commit-messages.md)
