# Lesson 2: Creating a Repository — `git init`

[النسخة العربية](../../ar/git/02-creating-a-repository.md)

## What it is

A repository is your project folder once Git starts tracking its changes.
The `git init` command turns any ordinary folder into a repository by creating a hidden `.git` folder inside it, where Git stores the history of your changes.

## Why you need it

- It is the starting point for any new project whose changes you want to track.
- Without it, other Git commands do not work inside the folder, and you will see an error such as `fatal: not a git repository`.
- The entire history lives in the `.git` folder; your own files are not changed.

```mermaid
flowchart LR
    A[Ordinary folder<br/>my-project] -->|git init| B[Repository]
    B --> C[Your files, unchanged]
    B --> D[Hidden .git folder<br/>stores the history]
```

## Practical Example

### Step 1: Create the project folder and enter it

```bash
mkdir my-project
cd my-project
```

### Step 2: Turn it into a repository

```bash
git init
```

You will see a message like this:

```text
Initialized empty Git repository in /path/to/my-project/.git/
```

The word `empty` means the repository is new and has no commits yet. That is expected.

### Step 3: Confirm the `.git` folder exists

On Linux and macOS:

```bash
ls -a
```

On Windows PowerShell:

```powershell
Get-ChildItem -Force
```

You should see `.git` in the list. Never edit its contents by hand.

### Step 4: Create your first file

```bash
echo "# My Project" > README.md
```

This file is not in the history yet — creating a commit is covered in a later lesson. For now, it is enough to know that the repository is ready.

> Already have an existing project? Enter its folder and run `git init` there directly, without creating a new folder. Git will not touch your existing files.

## Commands

```bash
# A new project from scratch
mkdir my-project
cd my-project
git init

# Or: create the folder and the repository in one command
git init my-project
cd my-project

# Create a repository with main as the first branch, explicitly
git init -b main
```

> Note: The `-b main` option sets the name of the first branch. If you set `init.defaultBranch` in the previous lesson, you do not need it every time.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Running `git init` in the wrong folder (such as your home folder) | Everything under it becomes one huge repository. Check where you are with `pwd` before running it, and run it only inside the project folder. |
| Creating a repository inside another repository | Running `git init` in a folder inside another project confuses tracking. One repository per project is usually enough. |
| Deleting the `.git` folder by accident | Deleting `.git` deletes the project's entire history; only the files remain. Delete it only if you deliberately want to stop tracking the project for good. |
| The branch is named `master` instead of `main` | You did not set the default branch. Run `git config --global init.defaultBranch main` and create the repository again, or use `git init -b main`. |
| Running `git init` again out of caution | No harm done: running it again inside an existing repository is safe and does not erase history. You will see `Reinitialized existing Git repository`. |

## Exercise

1. Create a folder named `practice-repo` and enter it.
2. Run `git init` and read the message it prints.
3. List the hidden files and confirm that `.git` exists.
4. Create a `README.md` file with one line about your project.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-init](https://git-scm.com/docs/git-init)
- [Pro Git: Getting a Git Repository](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository)

---

[⬅ Previous: Installation and Configuration](01-installation-and-configuration.md) · [Index](README.md) · [Next: Cloning a Repository ➡](03-cloning-a-repository.md)
