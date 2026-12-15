# Lesson 13: Creating and Switching Branches — `git branch` and `git switch`

[النسخة العربية](../../ar/git/13-creating-and-switching-branches.md)

## What it is

A branch is a movable pointer to a commit. Creating a branch does not copy your files; it only adds a new name pointing at the current commit. When you commit while on a branch, that branch pointer moves forward, and the other branches stay where they were.

- `git branch` lists, creates, renames, and deletes branches.
- `git switch` moves you from one branch to another, updating the files in your folder to match that branch.

```mermaid
flowchart LR
    C1["Commit 1"] --> C2["Commit 2"]
    C2 --> M["main"]
    C2 --> F["feature/login"]
    F --> C3["Commit 3<br/>(only on feature/login)"]
```

## Why you need it

- To build a new feature or fix a bug without touching the stable code on `main`.
- To work on several tasks in parallel and switch between them.
- To experiment safely: if the idea fails, delete the branch and nothing on `main` changed.

## Practical Example

Assume you have a repository with at least one commit on `main`.

1. List the existing branches. The `*` marks the branch you are on:

   ```bash
   git branch
   ```

   ```text
   * main
   ```

2. Create a branch and switch to it in one step:

   ```bash
   git switch -c feature/login
   ```

   ```text
   Switched to a new branch 'feature/login'
   ```

   The `-c` option means "create". Without it, `git switch feature/login` only switches to a branch that already exists. You can also create a branch without switching to it with `git branch feature/login`.

3. Work and commit as usual. The new commits belong to `feature/login` only:

   ```bash
   echo "login page" > login.txt
   git add login.txt
   git commit -m "feat: add login page"
   ```

4. Switch back to `main`. Notice that `login.txt` disappears from your folder, because it does not exist on `main` yet:

   ```bash
   git switch main
   ```

   To jump back to the branch you were on before, use a dash:

   ```bash
   git switch -
   ```

5. See branches with their latest commit:

   ```bash
   git branch -vv
   ```

6. Rename a branch:

   ```bash
   git branch -m feature/login feature/sign-in
   ```

7. Delete a branch whose work is already merged. Git refuses to delete a branch with unmerged commits, which protects you from losing work:

   ```bash
   git branch -d feature/sign-in
   ```

   If you are certain the work is not needed, force the deletion with `git branch -D feature/sign-in`.

## Commands

| Command | What it does |
|---|---|
| `git branch` | List local branches; `*` is the current one |
| `git branch -a` | List local and remote-tracking branches |
| `git branch -vv` | List branches with their latest commit |
| `git branch feature/login` | Create a branch without switching to it |
| `git switch feature/login` | Switch to an existing branch |
| `git switch -c feature/login` | Create a branch and switch to it |
| `git switch -` | Switch back to the previous branch |
| `git branch --show-current` | Print the current branch name |
| `git branch -m old new` | Rename a branch |
| `git branch -d feature/login` | Delete a merged branch |
| `git branch -D feature/login` | Force-delete a branch, even if unmerged |
| `git branch --merged` | Branches already merged into the current one |
| `git branch --no-merged` | Branches not yet merged into the current one |

## Common Mistakes

- **Switching to a branch that does not exist:** `git switch nope` fails with `fatal: invalid reference: nope`. Create it first with `git switch -c nope`. Note that `git switch -c` with an existing name also fails: `fatal: a branch named 'main' already exists`.
- **Committing on the wrong branch:** check where you are with `git branch --show-current` (or `git status`) before committing, especially before starting new work.
- **Uncommitted changes blocking the switch:** if your local changes would be overwritten by switching, Git refuses with `error: Your local changes to the following files would be overwritten by checkout` and asks you to commit or stash them first. Changes that do not conflict simply travel with you to the other branch.
- **Deleting the branch you are on:** Git refuses with `error: cannot delete branch 'main' used by worktree`. Switch to another branch first.
- **Using `-D` carelessly:** `-d` is safe because it only deletes merged branches. `-D` deletes even unmerged work; the commits may still be recoverable for a while through the reflog (a later lesson), but do not rely on that.
- **Confusing `git switch` with the older `git checkout`:** `git checkout` still works and does several jobs (switching branches and restoring files). `git switch` was added to do only the branch job, which makes it clearer and safer.

## Exercise

1. In a practice repository, create and switch to a branch named `feature/profile` with `git switch -c`.
2. Add a file, commit it, then switch back to `main` and confirm the file is gone from your folder.
3. Switch back with `git switch -`, then list branches with `git branch -vv`.
4. Rename the branch with `git branch -m`, then try deleting it with `git branch -d` while on `main` and read Git's refusal message.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-branch](https://git-scm.com/docs/git-branch)
- [Git documentation: git-switch](https://git-scm.com/docs/git-switch)
- [Pro Git: Branches in a Nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)

---

[Previous: Removing and Moving Files — `git rm` and `git mv`](12-removing-and-moving-files.md) · [Index](README.md) · [Next: Merging Branches — `git merge`](14-merging-branches.md)
