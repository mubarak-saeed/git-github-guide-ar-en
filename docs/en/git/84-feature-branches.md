# Lesson 84: Feature branches

[النسخة العربية](../../ar/git/84-feature-branches.md)

## What it is

A **feature branch** is a short-lived branch created for one piece of work — a feature, a fix, or a refactor — so that `main` (or `develop`, in Git Flow) stays stable while the work is in progress. When the work is finished and reviewed, the branch is merged back and deleted.

Good feature branches are:

- **Focused:** one branch, one purpose. Unrelated fixes go on their own branch.
- **Short-lived:** days, not weeks, so they do not drift far from the branch they came from.
- **Clearly named:** `feature/search`, `fix/login-crash`, `docs/readme` — the prefix says the kind of work, the rest says what it is.

```mermaid
flowchart LR
    M[main] --> B["feature/search"]
    B --> C1[Commit: search box]
    C1 --> C2[Commit: search results]
    M --> U[main moves on]
    U -.->|merge main in, resolve early| C2
    C2 -->|review + merge| M2[main with search]
    M2 --> D[Delete branch]
```

## Why you need it

- Several people can work in parallel without stepping on each other's unfinished code.
- `main` always stays deployable; half-finished work lives only on its branch.
- Review happens on the whole feature at once, through a pull request, before it lands.
- If a feature is abandoned, deleting its branch removes it cleanly — nothing was ever merged.

## Practical Example

### Step 1: Create the branch from an up-to-date `main`

```bash
git switch main
git pull
git switch -c feature/search
```

### Step 2: Commit the work in small steps

```bash
printf 'search box\n' > search.txt
git add search.txt
git commit -m "feat: add search box"
```

### Step 3: Keep the branch current while `main` moves

Suppose a teammate merged a documentation change into `main` meanwhile. Bring it into your branch early, while conflicts are still small:

```bash
git switch main
printf 'main moved\n' >> README.md
git commit -am "docs: update readme"

git switch feature/search
git merge main
```

Alternatively, `git rebase main` replays your commits on top of the latest `main` for a linear history — but only rebase a branch that nobody else is using, and never rebase commits that are already shared in a way your team forbids.

### Step 4: Merge back and delete the branch

After review (usually through a pull request on GitHub):

```bash
git switch main
git merge --no-ff feature/search
git branch -d feature/search
git log --oneline --graph -6
```

The graph shows the feature commits, the point where `main` was merged in, and the final merge into `main`.

## Commands

| Command | What it does |
|---|---|
| `git switch -c feature/name` | Create and switch to a feature branch |
| `git push -u origin feature/name` | Publish it for a pull request and backup |
| `git merge main` | Bring the latest `main` into your branch |
| `git rebase main` | Replay your commits on top of the latest `main` |
| `git merge --no-ff feature/name` | Merge the finished feature, keeping a merge commit |
| `git branch -d feature/name` | Delete the merged branch locally |
| `git push origin --delete feature/name` | Delete the merged branch on the remote |
| `git branch` | List local branches; merged ones should not linger |

## Common Mistakes

- **One giant branch for many features:** review becomes impossible and merging risky. Split the work into separate branches.
- **Letting the branch grow old:** the longer it lives, the more `main` changes underneath it. Merge `main` in regularly, or finish and merge sooner.
- **Branching from another unfinished feature branch:** you inherit its unreviewed commits. Branch from `main` (or `develop` in Git Flow) unless you truly depend on that work.
- **Vague names** such as `test`, `new`, or `fix2`: nobody can tell what the branch contains. Use `feature/`, `fix/`, `docs/` plus a short description.
- **Rebasing a shared branch:** rewriting commits that teammates have already pulled forces them into painful recovery. Merge instead.
- **Forgetting to delete merged branches:** stale branches clutter the repository and confuse everyone about what is still active.

## Exercise

1. Create `feature/notes` from `main` and commit a new file on it.
2. Switch to `main`, make an unrelated small commit, then switch back and merge `main` into your feature branch.
3. Add one more commit on the feature branch.
4. Merge the feature into `main` with `--no-ff`, delete the branch, and inspect the result with `git log --oneline --graph -6`.

## Official References

- [Pro Git: Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)
- [GitHub Docs: GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [Git documentation: git-branch](https://git-scm.com/docs/git-branch)
- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)

---

[Previous: Trunk-based development](83-trunk-based-development.md) · [Index](README.md) · [Next: Release branches](85-release-branches.md)
