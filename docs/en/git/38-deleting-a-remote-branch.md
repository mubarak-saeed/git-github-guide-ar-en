# Lesson 38: Deleting a Remote Branch

[النسخة العربية](../../ar/git/38-deleting-a-remote-branch.md)

## What it is

When a feature branch has been merged — typically through a pull request — the branch on the remote has done its job. Deleting it keeps the repository's branch list clean and prevents anyone from accidentally building on stale work.

Deleting a remote branch is done with `git push`, because it is a change you publish to the remote:

```bash
git push origin --delete feature/login
```

This deletes only the branch **on the remote**. Your local branch of the same name is a separate thing and stays until you delete it yourself.

```mermaid
flowchart LR
    A[feature/login<br/>merged via pull request] -->|"git push origin --delete feature/login"| B[Remote branch deleted]
    B -.->|"local branch still exists<br/>delete separately"| C[git branch -d feature/login]
    B -.->|"teammates clean stale records"| D[git fetch --prune]
```

## Why you need it

- To keep the branch list readable: dozens of merged branches hide the few that are still active.
- To signal clearly that the work is finished and merged, so nobody pushes new commits onto it.
- To clean up after a branch was published by mistake or under the wrong name.

## Practical Example

### Step 1: Confirm the branch is merged

Before deleting, make sure the work is safely in `main` — for example, the pull request shows as merged on GitHub. Deleting an unmerged remote branch can strand commits that exist nowhere else.

### Step 2: Delete the remote branch

```bash
git push origin --delete feature/login
```

```text
To https://github.com/username/repository.git
 - [deleted]         feature/login
```

Verify what the remote actually has now:

```bash
git ls-remote --heads origin
```

`feature/login` no longer appears in the list. (GitHub also offers a **Delete branch** button on the merged pull request, which does the same thing.)

### Step 3: Delete your local branch

Switch away from the branch first — Git will not delete the branch you are standing on:

```bash
git switch main
git branch -d feature/login
```

The lowercase `-d` is the safe delete: it refuses if the branch contains commits not merged into your current branch. If it refuses and you are certain the work is merged on the remote (your local `main` may simply be behind — `git pull` first), the force form is `git branch -D feature/login`.

### Step 4: Teammates clean their stale records

Other clones still list `origin/feature/login` in `git branch -r`, because that list is only a record from their last fetch. They clean it with:

```bash
git fetch --prune
```

```text
 - [deleted]         (none)     -> origin/feature/login
```

After pruning, a local branch that tracked the deleted branch shows `[origin/feature/login: gone]` in `git branch -vv` — the signal to delete that local branch too.

### The older syntax

You may still see this form in older guides; it does exactly the same thing:

```bash
git push origin :feature/login
```

The empty part before the colon means "push nothing to `feature/login`", which deletes it. Prefer the explicit `--delete` form in new work.

## Commands

| Command | What it does |
|---|---|
| `git push origin --delete feature/login` | Delete the branch on the remote |
| `git push origin :feature/login` | Older syntax for the same deletion |
| `git ls-remote --heads origin` | Verify which branches the remote really has |
| `git switch main` | Leave the branch before deleting it locally |
| `git branch -d feature/login` | Delete the local branch if it is fully merged |
| `git branch -D feature/login` | Force-delete the local branch, merged or not |
| `git fetch --prune` | Remove stale remote-tracking records in your clone |
| `git branch -vv` | Spot branches whose upstream is `[gone]` |

## Common Mistakes

- **Deleting before merging:** if the branch was never merged and nobody has a local copy, its commits can be lost. Confirm the merge first; when in doubt, keep the branch.
- **Thinking the local branch was deleted too:** `git push origin --delete` touches only the remote. Delete the local branch separately with `git branch -d`.
- **Trying to delete the branch you are on:** switch to another branch (usually `main`) first.
- **Deleting `main` or another protected branch:** GitHub branch protection normally rejects this, and for good reason. The default branch is never deleted as cleanup.
- **Being confused by the branch still showing in `git branch -r`:** that is a stale local record, not the real remote. Run `git fetch --prune`, and verify with `git ls-remote --heads origin`.
- **Using `-D` to silence the "not fully merged" refusal without checking:** pull `main` first — often your local `main` is just behind the merge. Force only when you know the commits exist elsewhere.

## Exercise

1. In a practice repository, create `feature/cleanup`, commit, and publish it with `git push -u origin feature/cleanup`.
2. Merge it into `main` locally and push `main`.
3. Delete the remote branch with `git push origin --delete feature/cleanup` and verify with `git ls-remote --heads origin`.
4. Delete the local branch with `git branch -d feature/cleanup`.
5. In a second clone that had fetched the branch, run `git branch -r`, then `git fetch --prune`, and run `git branch -r` again to see the record disappear.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Git documentation: git-branch](https://git-scm.com/docs/git-branch)
- [Pro Git: Remote Branches](https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches)

---

[Previous: Pushing a New Branch — `git push -u origin branch`](37-pushing-a-new-branch.md) · [Index](README.md) · [Next: Upstream Branches](39-upstream-branches.md)
