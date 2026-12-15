# Lesson 85: Release branches

[النسخة العربية](../../ar/git/85-release-branches.md)

## What it is

A **release branch** is a short-lived branch used to stabilize one version before it ships. It is created when the feature set for the version is complete, and from that moment only release work goes on it:

- Bug fixes found during testing.
- Version number bumps, changelog, and release notes.
- Documentation and metadata updates.

New features do **not** go on a release branch; they continue on `develop` (Git Flow) or `main` for the next version. When the version is ready, the release branch is merged into `main`, tagged with the version, merged back into the development branch, and deleted.

```mermaid
flowchart LR
    D[develop / main] --> R["release/1.1"]
    R --> F1[Bug fix only]
    F1 --> F2[Version bump + changelog]
    F2 -->|merge + tag v1.1.0| M[main]
    F2 -->|merge back| D
    D --> N[Next features continue]
```

## Why you need it

- It **freezes the feature set**: testers verify exactly what will ship, while development of the next version continues in parallel.
- It gives a safe place for last-minute fixes without pulling unfinished features into the release.
- The tag on `main` marks precisely the commit that was released, so any shipped version can be checked out again later.

## Practical Example

This example follows the Git Flow shape; in a `main`-only workflow, branch from `main` and merge back into `main`.

### Step 1: Cut the release branch

```bash
git switch -c release/1.1 main
```

(In Git Flow, you would branch from `develop` instead: `git switch -c release/1.1 develop`.)

### Step 2: Bump the version and fix release bugs only

```bash
printf 'version = "1.1.0"\n' > app.txt
git commit -am "chore(release): bump version to 1.1.0"

printf 'release fix\n' >> login.txt
git commit -am "fix: polish login error message"
```

### Step 3: Merge into `main` and tag the release

```bash
git switch main
git merge --no-ff release/1.1
git tag -a v1.1.0 -m "Release 1.1.0"
```

### Step 4: Merge back into the development branch and delete

```bash
git switch develop
git merge --no-ff release/1.1
git branch -d release/1.1
git tag -l
```

`git tag -l` now lists `v1.1.0` alongside earlier releases, and `develop` contains the version bump and the release fix, so the next version starts from the correct state.

## Commands

| Command | What it does |
|---|---|
| `git switch -c release/1.1 develop` | Cut the release branch (Git Flow) |
| `git switch -c release/1.1 main` | Cut it in a `main`-only workflow |
| `git commit -am "chore(release): bump version to 1.1.0"` | Record the version bump |
| `git switch main && git merge --no-ff release/1.1` | Land the release on `main` |
| `git tag -a v1.1.0 -m "Release 1.1.0"` | Mark the released commit |
| `git switch develop && git merge --no-ff release/1.1` | Bring release fixes back into development |
| `git branch -d release/1.1` | Delete the finished release branch |
| `git push origin main develop v1.1.0` | Publish the merges and the tag |

## Common Mistakes

- **Adding features to the release branch:** every new feature restarts stabilization and testing. Features wait for the next version.
- **Forgetting the merge back:** release fixes that never return to `develop` reappear as bugs in the next version.
- **Forgetting the tag, or tagging the wrong commit:** tag the merge commit on `main`, so the tag points at exactly what shipped.
- **Keeping the release branch alive after shipping:** once merged and tagged, delete it. Long-term support for an old version is a deliberate, separate decision.
- **Bumping the version on `develop` instead:** the version belongs to the release; set it on the release branch so the merge carries it everywhere.
- **Cutting the release branch too early:** if features are still landing daily, stabilization never converges. Cut it when the feature set is genuinely complete.

## Exercise

1. In a practice repository with `main` and `develop`, create `release/2.0` from `develop`.
2. Bump a version number in a file and commit it; then make one small "bug fix" commit.
3. Merge the release into `main`, tag it `v2.0.0`, merge it back into `develop`, and delete the branch.
4. Verify with `git tag -l` and `git log --oneline --graph --decorate --all` that both branches contain the release commits.

## Official References

- [A successful Git branching model: Release branches (nvie.com)](https://nvie.com/posts/a-successful-git-branching-model/)
- [Pro Git: Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)
- [Git documentation: git-merge](https://git-scm.com/docs/git-merge)

---

[Previous: Feature branches](84-feature-branches.md) · [Index](README.md) · [Next: Hotfix branches](86-hotfix-branches.md)
