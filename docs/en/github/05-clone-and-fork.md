# Lesson 5: Clone & Fork

[النسخة العربية](../../ar/github/05-clone-and-fork.md)

## What it is

**Cloning** downloads a full copy of a repository — files and history — to your computer, linked back to the original as a remote named `origin`. **Forking** creates your own copy of someone else's repository under your GitHub account, so you can change it freely and later propose your changes back with a pull request. Clone is about getting code locally; fork is about owning a copy on GitHub when you do not have write access to the original.

## Why you need it

- Cloning is how you start working on any project locally.
- Forking is the standard path for contributing to open-source projects you do not own.
- Together they enable the fork → branch → pull request workflow used across GitHub.

## Practical Example

1. Open a repository you want to contribute to and click **Fork** in the top-right; confirm creating the fork under your account.
2. On your fork's page, click the green **Code** button and copy the HTTPS or SSH clone URL.
3. Clone your fork locally and add the original repository as a second remote named `upstream`.
4. Create a branch, commit your change, and push it to your fork (`origin`).
5. Open a pull request from your fork's branch to the original repository.
6. Later, keep your fork current by fetching `upstream` and merging or rebasing its `main`.

## Commands / UI Steps

```bash
# Clone over HTTPS (or use the SSH URL git@github.com:OWNER/REPO.git)
git clone https://github.com/YOUR-USERNAME/REPO.git
cd REPO

# Track the original repository as "upstream"
git remote add upstream https://github.com/OWNER/REPO.git
git remote -v

# Sync your fork with the original
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

| Situation | Use |
|---|---|
| You own the repository or have write access | Clone it directly, branch, and push |
| You have no write access (typical open source) | Fork first, clone your fork, propose via pull request |
| You only want to read or run the code | Clone it; no fork needed |

## Try it on GitHub

Fork this guide's repository to your own account, then clone your fork: [Fork mubarak-saeed/git-github-guide-ar-en](https://github.com/mubarak-saeed/git-github-guide-ar-en/fork).

## Common Mistakes

- **Cloning the original when you meant to contribute without write access:** you will be unable to push; fork first, then clone the fork.
- **Working on your fork's `main`:** always branch, so syncing with upstream stays conflict-free.
- **Forgetting the `upstream` remote:** without it your fork slowly falls behind the original project.
- **Confusing fork with branch:** a fork is a separate repository under your account; a branch lives inside one repository.
- **Forking your own repository:** unnecessary — clone it and use branches instead.

## Exercise

1. Fork a small public repository (this guide works) and clone your fork.
2. Add the original as `upstream` and verify both remotes with `git remote -v`.
3. Create a branch, make a tiny documentation improvement, push it to your fork, and open — but do not necessarily submit — the pull request form to see how it is structured.

## Official References

- [GitHub Docs: Cloning a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
- [GitHub Docs: Fork a repo](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo)
- [GitHub Docs: Syncing a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork)

---

[Previous: Merge & Rebase](04-merge-and-rebase.md) · [Index](README.md) · [Next: Pull Requests](06-pull-requests.md)
