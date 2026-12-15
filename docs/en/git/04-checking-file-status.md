# Lesson 4: Checking File Status — `git status`

[النسخة العربية](../../ar/git/04-checking-file-status.md)

## What it is

The `git status` command shows the current state of your repository: which branch you are on, which files are untracked or modified, and which of them are in the staging area.
It is the first command to run when you start working, and the last one to run before creating any commit.

## Why you need it

- It tells you what has changed since the last commit, so you neither forget a file nor include one by mistake.
- It tells you your current branch, so you do not edit the wrong one.
- Its messages suggest the right next command for each situation.

```mermaid
flowchart LR
    A[Untracked<br/>new file] -->|git add| B[Staging area<br/>staged]
    C[Modified<br/>changed file] -->|git add| B
    B -->|git commit| D[Committed<br/>in the history]
```

> Adding files to the staging area (`git add`) and then creating a commit (`git commit`) are the next two lessons. Here, it is enough to recognize the file states.

## Practical Example

### Step 1: Enter a repository and show its status

Use the `my-project` repository from the Creating a Repository lesson, or any repository you have:

```bash
cd my-project
git status
```

If you created `README.md` and have not committed it yet, you will see something like this:

```text
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md

nothing added to commit but untracked files present (use "git add" to track)
```

Read it line by line:

- `On branch main`: you are on a branch named `main`.
- `No commits yet`: there are no commits yet, because the repository is new.
- `Untracked files`: files Git is not tracking yet, including `README.md`.
- The last line is a summary: nothing is in the staging area, but untracked files exist.

### Step 2: Try the short status

```bash
git status --short
```

Or its shorter form:

```bash
git status -s
```

The result is one line per file:

```text
?? README.md
```

The `??` means the file is untracked: it is new, and Git is not tracking it yet.

### Step 3: Show the branch with the short status

```bash
git status -sb
```

```text
## No commits yet on main
?? README.md
```

The line starting with `##` shows the current branch.

### What do the short status symbols mean?

| Symbol | Meaning |
|---|---|
| `??` | Untracked: a new file Git is not tracking yet |
| ` M` | Modified in the working directory, not yet in the staging area |
| `M ` | Modified and in the staging area (staged) |
| `A ` | A new file added to the staging area for the first time |
| ` D` | Deleted from the working directory; the deletion is not staged yet |
| `D ` | Deleted, and the deletion is staged |

> The letter in the first column is the staging area state, and the letter in the second column is the working directory state. That is why you sometimes see two letters together, such as `MM`: one version is staged, and a newer edit sits on top of it in the working directory.

### When everything is clean

If nothing has changed since the last commit, Git says:

```text
On branch main
nothing to commit, working tree clean
```

The phrase `working tree clean` means the working directory is clean: there are no changes waiting to be committed.

## Commands

```bash
# Full status, with explanations and suggestions
git status

# Short status: one line per file
git status --short
git status -s

# Short status with the branch name
git status -sb
```

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| `fatal: not a git repository` | You are outside any repository. Enter the project folder with `cd`, or create a repository with `git init` as in Lesson 2. |
| Treating `Untracked` as an error | It is not an error; it only means the file is new and you have not added it to the staging area yet, which is the next lesson. |
| Ignoring the `On branch ...` line | You may edit and commit on a branch you did not intend. Make reading the branch name a habit before you start working. |
| Confusing ` M` with `M ` | The space matters: a letter on the left means the change is in the staging area; a letter on the right means it is only in the working directory. When in doubt, run the full `git status`. |
| Running the command once and then forgetting it | The status changes with every edit. Run it before and after committing to make sure what went in is what you intended. |

## Exercise

1. Enter the `practice-repo` repository from the Lesson 2 exercise.
2. Run `git status` and identify: what is the current branch, and which files are untracked?
3. Create a new file named `notes.txt`, then run `git status -s` and notice it appears with `??`.
4. Run `git status -sb` and find the branch line.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-status](https://git-scm.com/docs/git-status)
- [Pro Git: Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

---

[⬅ Previous: Cloning a Repository](03-cloning-a-repository.md) · [Index](README.md) · [Next: Staging Files ➡](05-staging-files.md)
