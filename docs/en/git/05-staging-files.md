# Lesson 5: Staging Files in the Staging Area — `git add`

[النسخة العربية](../../ar/git/05-staging-files.md)

## What it is

`git add` moves a file's changes from the **working directory** into the **staging area**. The staging area is the "waiting list" where you choose exactly what will go into your next commit.

Note: `git add` does not create a commit. It only adds the changes to the staging area (that is, it stages them). Creating the commit itself is done with `git commit`, in the next lesson.

```mermaid
flowchart LR
    A["Working directory<br/>your edited files"] -->|"git add"| B["Staging area"]
    B -->|"git commit"| C["History<br/>new commit"]
```

## Why you need it

- To choose specific files for the next commit and leave the rest for later.
- To split your work into small, logical commits — for example, one commit for a bug fix and a separate one for a new feature — even if you edited the files at the same time.
- A new file is not tracked by Git at all until you run `git add` on it for the first time.

## Practical Example

Suppose you edited two files: `login.html` (a finished fix) and `style.css` (an experiment that is not done yet).

1. Check the file status first:

```bash
git status
```

You will see both files under "Changes not staged for commit".

2. Add only the fix to the staging area:

```bash
git add login.html
```

3. Verify the result:

```bash
git status
```

Now `login.html` appears under "Changes to be committed" (staged and ready), while `style.css` remains unstaged. That is exactly what we want.

4. Commit what you staged (covered in detail in the next lesson):

```bash
git commit -m "fix: correct login button alignment"
```

## Commands

```bash
# Stage a single file
git add file.txt

# Stage several files at once
git add file1.txt file2.txt

# Stage all changes in the current folder and its subfolders
git add .

# Stage all changes in the whole project, from anywhere
git add -A

# Stage only parts of a file (Git shows each part and asks: yes or no?)
git add -p file.txt

# Show the status in short form
git status -s
```

In `git status -s`, two columns appear before the file name: the first is the staging area state, and the second is the working directory state. For example:

```text
M  login.html
 M style.css
?? notes.txt
```

- `M ` in the first column: the change is staged and ready to commit.
- ` M` in the second column: the change is in the working directory but not staged.
- `??`: a new, untracked file that Git is not tracking yet.

## Common Mistakes

- **Thinking `git add` creates a commit**: it does not; it only adds changes to the staging area. Without `git commit`, there is no new commit in the history.
- **Running `git add .` without checking first**: it may stage files you do not want — temporary files, secrets, or huge files. Always review `git status` first, and use `.gitignore` (a later lesson) to exclude what does not belong.
- **Editing a file after staging it, then committing**: the staged version is what existed at the moment you ran `git add`. Any later edit stays unstaged and will not be included in the commit unless you run `git add` again.
- **Forgetting to stage a new file**: new (untracked) files never enter a commit automatically; you must add them explicitly the first time.

## Exercise

1. Create a new folder and turn it into a repository with `git init`.
2. Create two files, `a.txt` and `b.txt`, and write one line in each.
3. Stage only `a.txt`, then run `git status` and notice the difference between the two files.
4. Edit `a.txt` by adding a new line, then run `git status -s`. Why does `a.txt` show two states at once?
5. Stage `a.txt` again and watch how its status changes.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-add](https://git-scm.com/docs/git-add)
- [Pro Git: Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

---

[⬅ Previous: Checking File Status](04-checking-file-status.md) · [Index](README.md) · [Next: Creating a Commit ➡](06-saving-changes.md)
