# Lesson 86: Hotfix branches

[النسخة العربية](../../ar/git/86-hotfix-branches.md)

## What it is

A **hotfix branch** is a short-lived branch for fixing a serious bug in the version that is already in production. It branches from `main` — the released code — not from `develop`, because `develop` may contain unfinished features that must not ship in an emergency fix.

The fix is merged into `main`, tagged as a new patch version (for example `v1.1.1`), merged back into `develop` so the bug does not return, and the branch is deleted. If a release branch is currently open, the hotfix is merged there instead of `develop`, and it reaches `develop` when that release finishes.

```mermaid
flowchart LR
    M["main (v1.1.0 in production)"] --> H["hotfix/1.1.1"]
    H --> FIX[Fix + test]
    FIX -->|merge + tag v1.1.1| M2[main]
    FIX -->|merge back| D[develop]
    M2 --> DEP[Deploy immediately]
```

## Why you need it

- Production cannot wait for the next scheduled release when users are hitting a crash or a security flaw.
- Branching from `main` guarantees the fix contains **only** the fix — no half-finished features ride along.
- Merging back into `develop` keeps the fix in every future version.

## Practical Example

Assume `v1.1.0` is live and login crashes on an empty password.

### Step 1: Branch from `main`

```bash
git switch main
git pull
git switch -c hotfix/1.1.1 main
```

### Step 2: Make the smallest fix that solves the problem

```bash
printf 'critical fix\n' >> login.txt
git commit -am "fix: prevent login crash on empty password"
```

Add or update a test for the bug when your project has tests, and resist unrelated cleanups — every extra change is extra risk in an emergency release.

### Step 3: Merge into `main` and tag the patch release

```bash
git switch main
git merge --no-ff hotfix/1.1.1
git tag -a v1.1.1 -m "Release 1.1.1"
```

Deploy this tag to production.

### Step 4: Merge back into `develop` and delete the branch

```bash
git switch develop
git merge --no-ff hotfix/1.1.1
git branch -d hotfix/1.1.1
git tag -l
git log --oneline --decorate -4
```

The tag list now includes `v1.1.1`, and `develop` contains the fix, so the next regular release will not reintroduce the crash.

## Commands

| Command | What it does |
|---|---|
| `git switch -c hotfix/1.1.1 main` | Start the emergency fix from production code |
| `git commit -am "fix: ..."` | Commit the minimal fix |
| `git switch main && git merge --no-ff hotfix/1.1.1` | Land the fix on `main` |
| `git tag -a v1.1.1 -m "Release 1.1.1"` | Mark the patch release |
| `git switch develop && git merge --no-ff hotfix/1.1.1` | Keep the fix in future versions |
| `git branch -d hotfix/1.1.1` | Delete the finished hotfix branch |
| `git push origin main develop v1.1.1` | Publish the merges and the tag |

## Common Mistakes

- **Branching the hotfix from `develop`:** unfinished features would ship with the emergency fix. Always branch from `main` (or from the release tag).
- **Sneaking in extra changes:** refactors and "while I am here" fixes increase the risk of breaking production further. Keep the hotfix minimal.
- **Forgetting to merge back into `develop`:** the next release then reintroduces the very bug you rushed to fix.
- **Forgetting the patch tag:** without `v1.1.1`, nobody can tell exactly which commit is running in production.
- **Fixing directly on `main` without a branch:** even in an emergency, the branch gives you review, CI checks, and a clean record of the fix.
- **Skipping the regression test:** a hotfix without a test invites the same bug back. Add the test with the fix when possible.

## Exercise

1. In a practice repository, tag the current `main` as `v1.0.0` and create `develop` with one extra commit, simulating unfinished work.
2. Create `hotfix/1.0.1` from `main`, commit a small fix, and confirm the `develop` commit is **not** on your branch with `git log --oneline -3`.
3. Merge the hotfix into `main`, tag it `v1.0.1`, merge it back into `develop`, and delete the branch.
4. Verify with `git tag -l` and `git log --oneline --graph --decorate --all`.

## Official References

- [A successful Git branching model: Hotfix branches (nvie.com)](https://nvie.com/posts/a-successful-git-branching-model/)
- [Pro Git: Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
- [Git documentation: git-switch](https://git-scm.com/docs/git-switch)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)

---

[Previous: Release branches](85-release-branches.md) · [Index](README.md) · [Next: Atomic commits](87-atomic-commits.md)
