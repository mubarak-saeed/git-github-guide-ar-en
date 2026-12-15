# Lesson 81: Git Flow

[النسخة العربية](../../ar/git/81-git-flow.md)

## What it is

**Git Flow** is a branching model, proposed by Vincent Driessen, that gives every kind of work its own type of branch:

- **`main`** (called `master` in the original article) always reflects production-ready code. Every commit on it is a release, usually marked with a version tag.
- **`develop`** is the integration branch: finished features land here first, and the next release is assembled from it.
- **`feature/*`** branches start from `develop` and merge back into `develop`.
- **`release/*`** branches start from `develop`, stabilize a version, then merge into both `main` and `develop`.
- **`hotfix/*`** branches start from `main`, fix production urgently, then merge into both `main` and `develop`.

Git Flow is a convention, not a Git feature: plain `git switch`, `git merge`, and `git tag` commands implement it. Tools such as `git flow` only automate those steps.

```mermaid
flowchart LR
    F["feature/login"] -->|merge| D[develop]
    D --> R["release/1.0"]
    R -->|merge + tag v1.0.0| M[main]
    R -->|merge back| D
    M --> H["hotfix/1.0.1"]
    H -->|merge + tag| M
    H -->|merge back| D
```

## Why you need it

- It suits software with **scheduled, versioned releases** — for example a desktop app or a library — where several versions may need support at once.
- `main` stays clean and releasable, while unfinished work accumulates safely on `develop`.
- Everyone knows where a change belongs: a feature, a release fix, or an emergency hotfix each has a defined path.
- It is **not** the right choice for every team: for continuously deployed web apps it adds ceremony, and GitHub Flow (next lesson) or trunk-based development (Lesson 83) usually fits better. Even the original author later added a note saying exactly that.

## Practical Example

Start from a repository whose `main` branch already has an initial commit.

### Step 1: Create `develop` and a feature branch

```bash
git switch -c develop
git switch -c feature/login develop
```

Do the work and commit it on the feature branch:

```bash
printf 'login form\n' > login.txt
git add login.txt
git commit -m "feat: add login form"
```

### Step 2: Merge the feature into `develop`

```bash
git switch develop
git merge --no-ff feature/login
git branch -d feature/login
```

`--no-ff` keeps a merge commit, so the history shows that these commits arrived together as one feature.

### Step 3: Cut a release branch and stabilize it

```bash
git switch -c release/1.0 develop
printf 'version = "1.0.0"\n' > app.txt
git commit -am "chore(release): bump version to 1.0.0"
```

Only bug fixes and release preparation go on this branch — no new features.

### Step 4: Merge the release into `main`, tag it, and merge back

```bash
git switch main
git merge --no-ff release/1.0
git tag -a v1.0.0 -m "Release 1.0.0"

git switch develop
git merge --no-ff release/1.0
git branch -d release/1.0
```

Merging back into `develop` is essential: without it, the version bump and any release fixes would be missing from the next release.

### Step 5: Inspect the result

```bash
git log --oneline --graph --decorate --all
```

You will see `main` carrying the `v1.0.0` tag, `develop` containing the feature and the merged-back release, and the short-lived branches already deleted.

## Commands

| Command | What it does |
|---|---|
| `git switch -c develop` | Create the integration branch (once) |
| `git switch -c feature/name develop` | Start a feature from `develop` |
| `git merge --no-ff feature/name` | Merge a finished feature into `develop`, keeping a merge commit |
| `git switch -c release/1.0 develop` | Start stabilizing version 1.0 |
| `git switch -c hotfix/1.0.1 main` | Start an urgent production fix from `main` |
| `git tag -a v1.0.0 -m "Release 1.0.0"` | Mark the release commit on `main` |
| `git branch -d feature/name` | Delete a merged short-lived branch |
| `git log --oneline --graph --decorate --all` | View the whole branching structure |

## Common Mistakes

- **Committing directly to `main` or `develop`:** in Git Flow both are integration points, not workplaces. All work happens on `feature/*`, `release/*`, or `hotfix/*` branches.
- **Branching a feature from `main`:** features start from `develop`; branching from `main` misses everything already integrated for the next release.
- **Forgetting to merge `release/*` or `hotfix/*` back into `develop`:** the fix then exists in production but not in the next release, so the bug returns.
- **Adding features to a release branch:** a release branch only stabilizes. New features wait on `develop` for the next version.
- **Adopting Git Flow for a continuously deployed website:** the extra long-lived `develop` branch slows delivery. Prefer GitHub Flow or trunk-based development there.
- **Never deleting finished branches:** merged `feature/*`, `release/*`, and `hotfix/*` branches should be deleted; the merge commit and tag preserve the history.

## Exercise

1. In a practice repository, create `develop`, then a `feature/profile` branch from it, and commit a small change.
2. Merge it into `develop` with `--no-ff` and delete the feature branch.
3. Create `release/1.0` from `develop`, bump a version number in a file, and commit.
4. Merge the release into `main`, tag it `v1.0.0`, merge it back into `develop`, and delete the release branch.
5. Run `git log --oneline --graph --decorate --all` and trace which branch each commit came from.

## Official References

- [A successful Git branching model (nvie.com)](https://nvie.com/posts/a-successful-git-branching-model/)
- [Pro Git: Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)

---

[Previous: Repository Maintenance — `git gc` and `git prune`](80-repository-maintenance.md) · [Index](README.md) · [Next: GitHub Flow](82-github-flow.md)
