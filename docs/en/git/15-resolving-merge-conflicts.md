# Lesson 15: Resolving Merge Conflicts

[النسخة العربية](../../ar/git/15-resolving-merge-conflicts.md)

## What it is

A merge conflict happens when Git cannot combine two branches automatically — usually because both branches changed the same lines of the same file in different ways. Git pauses the merge, marks the conflicting places inside the file, and waits for you to decide the final content. A conflict is not an error in your repository; it is Git asking a human to make a decision it cannot make safely.

```mermaid
flowchart LR
    A["Both branches edit<br/>the same lines"] --> B["git merge pauses<br/>with CONFLICT"]
    B --> C["You edit the file<br/>to the final content"]
    C --> D["git add the file"]
    D --> E["git commit<br/>completes the merge"]
```

## Why you need it

- Conflicts are a normal part of team work; every developer resolves them.
- Knowing the steps removes the fear of merging and prevents losing work.
- The same resolution skill applies to rebasing, cherry-picking, and restoring stashed work in later lessons.

## Practical Example

Suppose `app.txt` contains `title: Hello` on `main`, and both branches change that line.

1. Start the merge:

   ```bash
   git switch main
   git merge feature
   ```

   Git stops and reports:

   ```text
   Auto-merging app.txt
   CONFLICT (content): Merge conflict in app.txt
   Automatic merge failed; fix conflicts and then commit the result.
   ```

2. Ask Git which files are conflicted:

   ```bash
   git status
   ```

   ```text
   On branch main
   You have unmerged paths.
     (fix conflicts and run "git commit")
     (use "git merge --abort" to abort the merge)

   Unmerged paths:
     (use "git add <file>..." to mark resolution)
           both modified:   app.txt
   ```

   To list only the conflicted file names: `git diff --name-only --diff-filter=U`.

3. Open `app.txt`. Git has marked the conflict:

   ```text
   <<<<<<< HEAD
   title: Hello from main
   =======
   title: Hello from feature
   >>>>>>> feature
   ```

   Between `<<<<<<< HEAD` and `=======` is your current branch's version ("ours"). Between `=======` and `>>>>>>> feature` is the incoming branch's version ("theirs").

4. Edit the file to the final content you want, removing all three marker lines. You may keep one side, the other side, or a combination:

   ```text
   title: Hello from main and feature
   ```

5. Mark the conflict as resolved by staging the file, then commit to complete the merge:

   ```bash
   git add app.txt
   git commit
   ```

   Git opens the editor with the prepared merge message; save and close to finish. Verify with `git status` (clean) and `git log --oneline --graph`.

6. If you would rather cancel the whole merge and return to the state before it:

   ```bash
   git merge --abort
   ```

### Taking One Side Completely

When you are sure one side is entirely correct for a file, take it without manual editing:

```bash
git checkout --ours app.txt    # keep the current branch's version
git checkout --theirs app.txt  # keep the incoming branch's version
git add app.txt
```

You can also inspect each side during a conflict with `git show :2:app.txt` (ours) and `git show :3:app.txt` (theirs).

## Commands

| Command | What it does |
|---|---|
| `git status` | Show conflicted files under "Unmerged paths" |
| `git diff --name-only --diff-filter=U` | List only the conflicted file names |
| `git diff` | Show the conflict hunks still unresolved |
| `git checkout --ours file.txt` | Resolve by keeping the current branch's version |
| `git checkout --theirs file.txt` | Resolve by keeping the incoming branch's version |
| `git show :2:file.txt` / `git show :3:file.txt` | View the ours / theirs version during a conflict |
| `git add file.txt` | Mark a conflicted file as resolved |
| `git commit` | Complete the merge after resolving everything |
| `git merge --abort` | Cancel the merge and restore the pre-merge state |
| `git mergetool` | Open a visual tool to resolve conflicts, if configured |

## Common Mistakes

- **Leaving conflict markers in the file:** if `<<<<<<<`, `=======`, or `>>>>>>>` remain, the file is broken even though Git accepts the commit. Search the file for `<<<<<<<` before committing.
- **Forgetting `git add` after editing:** editing alone does not mark the conflict resolved. Git still lists the file as unmerged until you stage it.
- **Committing before resolving every file:** run `git status` and make sure no "Unmerged paths" remain.
- **Mixing up ours and theirs:** during a merge, "ours" (`HEAD`) is the branch you are on, and "theirs" is the branch being merged in. During a rebase this feels reversed, as a later lesson explains.
- **Trying other Git operations mid-merge:** switching branches or starting another merge while a merge is unfinished leads to confusing errors. Either finish the merge or run `git merge --abort`.
- **Running `git merge --abort` when no merge is in progress:** Git replies `fatal: There is no merge to abort (MERGE_HEAD missing)`. Nothing is damaged; it simply means there was nothing to cancel.
- **Resolving by deleting the other person's work without reading it:** a conflict means both sides changed something deliberately. Read both versions, and ask the author if the intent is unclear.

## Exercise

1. In a practice repository, create `app.txt` with one line and commit it on `main`.
2. On a branch `feature`, change that line and commit. On `main`, change the same line differently and commit.
3. Merge `feature` into `main` and observe the conflict in `git status` and inside the file.
4. Resolve it by combining both versions, stage the file, and commit. Confirm a clean `git status`.
5. Repeat the setup, but this time cancel with `git merge --abort` and confirm the file is back to the `main` version.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)
- [Pro Git: Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)

---

[Previous: Merging Branches — `git merge`](14-merging-branches.md) · [Index](README.md) · [Next: Rebasing History — `git rebase`](16-rebasing-history.md)
