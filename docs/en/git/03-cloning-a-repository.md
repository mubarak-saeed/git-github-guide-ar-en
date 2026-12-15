# Lesson 3: Cloning a Repository — `git clone`

[النسخة العربية](../../ar/git/03-cloning-a-repository.md)

## What it is

Cloning copies an existing repository — usually one on GitHub — to your computer, together with its full history, not just its current files.
The command is `git clone`, followed by the repository URL.

The difference from the previous lesson: `git init` starts a new, empty repository, while `git clone` brings down an existing repository along with its history.

## Why you need it

- To start working on an existing project: your team's project, an open-source project, or your own project from another computer.
- The local repository is complete: you can work and browse the history even without an internet connection, then sync later.
- Git automatically links your local repository to the remote repository under the name `origin`, so you do not have to set up that link yourself.

```mermaid
flowchart LR
    A[Remote repository<br/>on GitHub] -->|git clone| B[Complete local repository<br/>files + history]
    B -.->|linked as origin| A
```

## Practical Example

### Step 1: Copy the repository URL

On the repository page on GitHub, click the green **Code** button and copy the HTTPS URL. It looks like this:

```text
https://github.com/username/repository.git
```

### Step 2: Clone it

```bash
git clone https://github.com/username/repository.git
```

Replace the URL with the real repository you want. Git creates a folder named after the repository and downloads everything into it.

### Step 3: Enter the new folder

```bash
cd repository
```

### Step 4: Verify the link to the remote

```bash
git remote -v
```

You will see two lines pointing to the same URL — one for fetching and one for pushing — both named `origin`.

### Useful options

Clone into a folder name of your choice:

```bash
git clone https://github.com/username/repository.git my-folder
```

Clone a specific branch instead of the default branch:

```bash
git clone -b branch-name https://github.com/username/repository.git
```

Clone a repository from a folder on your own computer (useful for practice):

```bash
git clone ./my-project my-project-copy
```

## Commands

```bash
# Basic clone
git clone https://github.com/username/repository.git

# With a folder name of your choice
git clone https://github.com/username/repository.git my-folder

# A specific branch
git clone -b branch-name https://github.com/username/repository.git

# Show the linked remote after cloning
git remote -v
```

> Note: An HTTPS URL works straight away for public repositories. Private repositories require signing in or an SSH key, which is covered in a later lesson in this path.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| `fatal: repository ... not found` | The URL is wrong, or the repository is private and you are not signed in. Copy the URL from the **Code** button exactly as it is, without editing it. |
| `already exists and is not an empty directory` | A folder with the same name already exists and contains files. Delete or rename it, or clone into a different folder name as shown above. |
| Cloning inside another repository | Run the command from an ordinary folder (such as your projects folder), not from inside an existing Git project, so repositories do not end up nested inside each other. |
| Forgetting to enter the new folder | After cloning, you are still where you were. Use `cd` to enter the repository folder before running any other Git command. |
| Downloading a ZIP instead of cloning | A ZIP file gives you the files only — no history and no link to the remote. For real work, always use `git clone`. |

## Exercise

1. Choose any public repository on GitHub and copy its HTTPS URL from the **Code** button.
2. Clone it to your computer.
3. Enter its folder, run `git remote -v`, and confirm that `origin` points to the correct URL.
4. Clone it a second time under a different folder name, then delete the second copy.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-clone](https://git-scm.com/docs/git-clone)
- [Pro Git: Getting a Git Repository](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository)

---

[⬅ Previous: Creating a Repository](02-creating-a-repository.md) · [Index](README.md) · [Next: Checking File Status ➡](04-checking-file-status.md)
