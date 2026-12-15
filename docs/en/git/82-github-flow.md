# Lesson 82: GitHub Flow

[النسخة العربية](../../ar/git/82-github-flow.md)

## What it is

**GitHub Flow** is a lightweight workflow built around one long-lived branch, `main`, and short-lived branches for everything else:

1. Create a branch from `main` with a descriptive name.
2. Make commits on that branch.
3. Open a **pull request** so the team can review and discuss the change.
4. Address review comments with more commits on the same branch.
5. Merge the pull request into `main` once it is approved and checks pass.
6. Delete the branch, and deploy `main`.

There is no `develop` branch and no release branch: `main` is always deployable, and merging is what makes a change ready to ship.

```mermaid
flowchart LR
    M[main] --> B["feature/profile-page"]
    B --> C[Commits]
    C --> PR[Pull request + review]
    PR -->|approved, checks pass| M2["Merge into main"]
    M2 --> DEP[Deploy main]
    M2 --> DEL[Delete branch]
```

## Why you need it

- It fits **continuous deployment**: web apps and services that ship many times a day.
- One integration branch means fewer long-lived branches drifting apart and fewer painful merges.
- The pull request is the quality gate: review, discussion, and automated checks happen before anything reaches `main`.
- It is simpler to teach and to follow than Git Flow, while still keeping `main` protected and releasable.

## Practical Example

### Step 1: Branch from an up-to-date `main`

```bash
git switch main
git pull
git switch -c feature/profile-page
```

### Step 2: Commit the work in small steps

```bash
printf 'profile page\n' > profile.txt
git add profile.txt
git commit -m "feat: add profile page"
```

### Step 3: Push the branch and open a pull request

```bash
git push -u origin feature/profile-page
```

Then open a pull request on GitHub from `feature/profile-page` into `main`, describe what changed and how to test it, and request a review. Push further commits to the same branch to answer comments — the pull request updates automatically.

### Step 4: Merge and clean up

After approval and green checks, merge the pull request on GitHub. Locally, sync and delete your copy of the branch:

```bash
git switch main
git pull
git branch -d feature/profile-page
```

If you merge locally instead (for example in a practice repository without a remote), the equivalent is:

```bash
git switch main
git merge --no-ff feature/profile-page -m "Merge pull request #12 from feature/profile-page"
git branch -d feature/profile-page
git log --oneline -3
```

The merge commit records that the feature arrived through a reviewed pull request, and `main` now contains the profile page, ready to deploy.

## Commands

| Command | What it does |
|---|---|
| `git switch main && git pull` | Start from the latest `main` |
| `git switch -c feature/name` | Create a short-lived branch |
| `git push -u origin feature/name` | Publish the branch so a pull request can be opened |
| `git push` | Push review fixes to the same pull request |
| `git switch main && git pull` | Sync `main` after the merge |
| `git branch -d feature/name` | Delete the merged branch locally |
| `git log --oneline -3` | Confirm the merge landed on `main` |

## Common Mistakes

- **Committing directly to `main`:** every change, however small, goes through a branch and a pull request, so it gets reviewed and checked.
- **Long-lived branches:** a branch that lives for weeks diverges from `main` and merges painfully. Keep branches small and merge within days.
- **Branching from an old `main`:** pull first; starting from stale code creates avoidable conflicts.
- **Merging with failing checks or unresolved comments:** the pull request gate only works if red checks actually block the merge. Branch protection rules on GitHub can enforce this.
- **Keeping merged branches:** delete them on GitHub and locally; the pull request and merge commit preserve the record.
- **Using GitHub Flow when you must support several released versions:** if old versions need maintenance branches, Git Flow or explicit release branches fit better.

## Exercise

1. In a practice repository, create `feature/about-page` from `main` and commit a small change.
2. Push it if you have a remote, open a pull request, and write a description with testing steps. Without a remote, simulate the merge locally with `--no-ff` as shown above.
3. Add a second commit answering an imaginary review comment before merging.
4. Merge into `main`, delete the branch, and confirm with `git log --oneline -3` that `main` contains both commits.

## Official References

- [GitHub Docs: GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [GitHub Docs: About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
- [Pro Git: Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
- [Git documentation: git-push](https://git-scm.com/docs/git-push)

---

[Previous: Git Flow](81-git-flow.md) · [Index](README.md) · [Next: Trunk-based development](83-trunk-based-development.md)
