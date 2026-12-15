# Lesson 39: Upstream Branches

[النسخة العربية](../../ar/git/39-upstream-branches.md)

## What it is

An **upstream branch** (also called a tracking branch relationship) is the remote branch that your local branch is linked to. It answers three questions for Git:

- Where does plain `git pull` fetch and integrate from?
- Where does plain `git push` send this branch?
- Compared to what does `git status` count "ahead" and "behind"?

You have already met upstreams twice without naming them: cloning sets `main` to track `origin/main`, and `git push -u origin feature/login` (Lesson 37) sets `feature/login` to track `origin/feature/login`. This lesson shows how to inspect that link, set it by hand, and remove it.

```mermaid
flowchart LR
    A[Local feature/profile] -->|"upstream:<br/>origin/feature/profile"| B[Remote branch]
    A -.->|"git status: ahead 1"| B
    B -.->|"git pull / git push<br/>need no arguments"| A
```

## Why you need it

- So daily `git pull` and `git push` work with no arguments and no guessing.
- So `git status` can warn you that you are ahead (unpushed commits) or behind (unpulled commits).
- To fix a branch that was pushed without `-u`, or that tracks the wrong remote branch after a rename.
- To understand messages like `[origin/feature/login: gone]` instead of being puzzled by them.

## Practical Example

### Step 1: See each branch and its upstream

```bash
git branch -vv
```

```text
  feature/login   9656198 [origin/feature/login: gone] feat: login page
* feature/profile b86cd89 [origin/feature/profile] feat: profile
  main            6152013 [origin/main] Merge branch 'main'
```

The bracketed part is the upstream. A branch with no brackets has no upstream. `: gone` means the upstream branch was deleted on the remote (Lesson 38) — your local branch is now tracking a ghost and is usually ready to delete.

`git status -sb` shows the same link for the current branch, with counts:

```text
## feature/profile...origin/feature/profile [ahead 1]
```

### Step 2: Ask Git for the upstream directly

```bash
git rev-parse --abbrev-ref --symbolic-full-name @{u}
```

```text
origin/feature/profile
```

`@{u}` (or `@{upstream}`) is Git's shorthand for "the upstream of the current branch". It works in many commands, for example `git log --oneline @{u}..HEAD` lists your unpushed commits.

### Step 3: Set an upstream by hand

If the branch already exists on the remote but the link is missing — for example, you pushed without `-u`, or you created a local branch from a remote one — link it explicitly:

```bash
git branch --set-upstream-to=origin/feature/profile
```

```text
branch 'feature/profile' set up to track 'origin/feature/profile'.
```

The short form is `git branch -u origin/feature/profile`. Note the difference from Lesson 37: `git push -u` publishes **and** links; `git branch -u` only links to a remote branch that already exists in your records (run `git fetch` first if it does not).

### Step 4: Remove an upstream

```bash
git branch --unset-upstream
```

After this, `git status -sb` shows just `## feature/profile` with no counts, and plain `git push`/`git pull` ask you to specify the destination again. The branch and its commits are untouched — only the link is gone.

### Where the link is stored

The upstream is ordinary configuration, which is why it survives restarts:

```bash
git config --get branch.feature/profile.remote   # origin
git config --get branch.feature/profile.merge    # refs/heads/feature/profile
```

You rarely edit these by hand; the commands above maintain them for you.

## Commands

| Command | What it does |
|---|---|
| `git branch -vv` | List local branches with their upstreams and ahead/behind |
| `git status -sb` | Current branch, its upstream, and ahead/behind counts |
| `git push -u origin feature/profile` | Publish a new branch and set its upstream |
| `git branch --set-upstream-to=origin/feature/profile` | Link to an existing remote branch |
| `git branch -u origin/feature/profile` | Short form of `--set-upstream-to` |
| `git branch --unset-upstream` | Remove the upstream link, keeping the branch |
| `git rev-parse --abbrev-ref --symbolic-full-name @{u}` | Print the current branch's upstream |
| `git log --oneline @{u}..HEAD` | List commits not yet pushed |

## Common Mistakes

- **Pushing a new branch without `-u`:** the branch is published but unlinked, so plain `git push` keeps failing with "no upstream branch". Fix it with `git branch -u origin/<branch>`, or push once more with `-u`.
- **Tracking the wrong branch:** linking `feature/profile` to `origin/main` makes status counts and pulls meaningless or dangerous. The upstream should almost always be the same-named branch on the remote.
- **Ignoring `[gone]`:** it means the remote branch was deleted, usually after merging. Your local branch is finished work — delete it instead of pushing it back to life by accident.
- **Expecting ahead/behind to be live:** counts compare against your last fetch. Run `git fetch` before trusting "behind".
- **Confusing upstream with the `upstream` remote:** in fork workflows (next lesson), `upstream` is also a common **remote name**. The upstream *branch* is the tracking link; the `upstream` *remote* is an address. They are related ideas but different things.

## Exercise

1. In a practice repository, create `feature/profile`, commit, and check `git branch -vv` — confirm it has no upstream and `git status -sb` shows no counts.
2. Publish it with `git push -u origin feature/profile` and check `git branch -vv` again.
3. Commit once more and confirm `git status -sb` reports `[ahead 1]`; list the unpushed commit with `git log --oneline @{u}..HEAD`.
4. Run `git branch --unset-upstream`, observe plain `git push` failing, then restore the link with `git branch -u origin/feature/profile` and push.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-branch](https://git-scm.com/docs/git-branch)
- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Pro Git: Remote Branches](https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches)

---

[Previous: Deleting a Remote Branch](38-deleting-a-remote-branch.md) · [Index](README.md) · [Next: Syncing a Fork](40-syncing-a-fork.md)
