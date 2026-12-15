# Lesson 37: Pushing a New Branch — `git push -u origin branch`

[النسخة العربية](../../ar/git/37-pushing-a-new-branch.md)

## What it is

A branch you create locally exists only on your machine. To publish it — for a pull request, for a teammate to try, or as a backup — you push it to the remote, which creates a branch with the same name there.

The first push of a branch uses the `-u` flag (short for `--set-upstream`):

```bash
git push -u origin feature/login
```

This does two things at once: it creates `feature/login` on `origin`, and it records `origin/feature/login` as the **upstream** of your local branch. From then on, plain `git push` and `git pull` on that branch know where to go (Lesson 39).

```mermaid
flowchart LR
    A[Local feature/login<br/>only on your machine] -->|"git push -u origin feature/login"| B[origin/feature/login<br/>published + upstream set]
    B -.->|"later: plain git push / git pull"| A
```

## Why you need it

- To open a pull request: GitHub can only review a branch that exists on the remote.
- To share work in progress with a teammate or get feedback before merging.
- To back up a branch you have invested days in, instead of keeping the only copy locally.

## Practical Example

### Step 1: Create the branch and commit on it

```bash
git switch -c feature/login
git add login.txt
git commit -m "feat: login page"
```

### Step 2: Try plain push — and read the hint

```bash
git push
```

```text
fatal: The current branch feature/login has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin feature/login
```

Git refuses because it does not yet know which remote branch this local branch belongs to — and it prints the exact command that fixes it.

### Step 3: Push with `-u`

```bash
git push -u origin feature/login
```

```text
To https://github.com/username/repository.git
 * [new branch]      feature/login -> feature/login
branch 'feature/login' set up to track 'origin/feature/login'.
```

`[new branch]` confirms the branch was created on the remote, and the last line confirms the upstream link. On GitHub, this push also makes the branch appear with a **Compare & pull request** prompt.

### Step 4: Verify, then use plain push

```bash
git branch -vv
```

```text
* feature/login 9656198 [origin/feature/login] feat: login page
  main          6152013 [origin/main] Merge branch 'main'
```

The `[origin/feature/login]` part is the upstream. Commit more work and publish it with plain `git push` — no remote or branch name needed:

```bash
git commit -am "fix: login validation"
git push
```

### Listing what is on the remote

```bash
git ls-remote --heads origin
git branch -r
```

`git ls-remote` asks the remote directly which branches it has; `git branch -r` shows your local records of them, refreshed by `git fetch`.

## Commands

| Command | What it does |
|---|---|
| `git switch -c feature/login` | Create and switch to a new local branch |
| `git push -u origin feature/login` | Publish the branch and set its upstream |
| `git push --set-upstream origin feature/login` | The same, written out in full |
| `git push` | Later pushes of the same branch, once upstream is set |
| `git branch -vv` | Show each local branch and its upstream |
| `git branch -r` | List remote-tracking branches from the last fetch |
| `git ls-remote --heads origin` | Ask the remote which branches it actually has |

## Common Mistakes

- **Forgetting `-u` on the first push:** `git push origin feature/login` publishes the branch but sets no upstream, so plain `git push` and `git pull` keep failing until you add it. Prefer `git push -u origin <branch>` the first time.
- **Pushing `main` by accident:** if you forgot to switch to your feature branch, your commits land on `main`. Check `git status -sb` — its first line names the current branch — before pushing.
- **Expecting teammates to see the branch immediately in their clone:** they see it after `git fetch`, as `origin/feature/login`.
- **Renaming the local branch after publishing:** the remote branch keeps the old name. Push the new name with `-u`, then delete the old remote branch (next lesson).
- **Assuming pushing the branch merges it:** publishing only makes the branch available. Merging still happens through a merge or a pull request.

## Exercise

1. In a practice repository, create `feature/profile`, commit a file on it, and run plain `git push`. Read the hint Git prints.
2. Publish it with `git push -u origin feature/profile` and verify with `git branch -vv` and `git ls-remote --heads origin`.
3. Add another commit and publish it with plain `git push`.
4. In a second clone, run `git fetch` and confirm `origin/feature/profile` appears in `git branch -r`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Pro Git: Remote Branches](https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches)

---

[Previous: Pushing Changes — `git push`](36-pushing-changes.md) · [Index](README.md) · [Next: Deleting a Remote Branch](38-deleting-a-remote-branch.md)
