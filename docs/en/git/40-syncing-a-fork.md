# Lesson 40: Syncing a Fork

[النسخة العربية](../../ar/git/40-syncing-a-fork.md)

## What it is

A **fork** is your own copy of someone else's repository on GitHub. You push your changes to your fork and propose them to the original project with a pull request.

The original project keeps moving while you work, so your fork gradually falls behind. **Syncing a fork** means bringing your fork's branch (usually `main`) up to date with the original repository's branch.

Two remotes are involved, and keeping them straight is the whole lesson:

- `origin` — **your fork**. You can push to it.
- `upstream` — **the original project**. You can only fetch from it.

```mermaid
flowchart LR
    A[Original project<br/>upstream] -->|"git fetch upstream"| B[Your local clone]
    B -->|"git merge upstream/main"| B
    B -->|"git push origin main"| C[Your fork<br/>origin]
    C -.->|"pull request"| A
```

## Why you need it

- To base new work on the project's latest code instead of an outdated snapshot.
- To keep your pull requests mergeable: the further your branch drifts from the original `main`, the more conflicts you will face.
- To pick up fixes and features the project merged since you forked.

## Practical Example

### Step 1: Clone your fork

On GitHub, fork the project, then clone **your fork** (not the original):

```bash
git clone https://github.com/your-username/repository.git
cd repository
git remote -v
```

`origin` points at your fork, as usual.

### Step 2: Add the original project as `upstream`

Copy the original repository's URL from its **Code** button, then:

```bash
git remote add upstream https://github.com/original-owner/repository.git
git remote -v
```

You should now see four lines: `origin` (your fork) and `upstream` (the original), each with fetch and push URLs. You will never push to `upstream` — you do not have permission — but Git lists the URL anyway.

### Step 3: Fetch the original project's latest work

```bash
git fetch upstream
```

This downloads the original's branches as `upstream/main`, `upstream/<branch>`, and so on, without touching your files (Lesson 34). See what is new:

```bash
git log --oneline main..upstream/main
```

### Step 4: Merge `upstream/main` into your `main`

```bash
git switch main
git merge upstream/main
```

If you have not committed anything of your own on `main` — the recommended habit — this is a clean fast-forward. If you did commit on `main`, you get a merge (and possibly conflicts to resolve), which is exactly why feature work belongs on its own branch, not on your fork's `main`.

### Step 5: Push the synced `main` to your fork

```bash
git push origin main
```

Your fork on GitHub is now up to date with the original project. The full rhythm, once `upstream` is configured, is just three commands:

```bash
git fetch upstream
git merge upstream/main   # while on main
git push origin main
```

### The GitHub shortcut

GitHub can sync your fork's default branch from the web interface: open your fork, and if it is behind, click **Sync fork**, then **Update branch**. This updates the fork on GitHub; you still run `git pull` locally to bring the result into your clone. The command-line method above works for any branch and shows you exactly what is coming in, so it is worth knowing first.

## Commands

| Command | What it does |
|---|---|
| `git clone https://github.com/your-username/repository.git` | Clone your fork; `origin` points at it |
| `git remote add upstream https://github.com/original-owner/repository.git` | Connect the original project as `upstream` |
| `git remote -v` | Verify `origin` is your fork and `upstream` is the original |
| `git fetch upstream` | Download the original project's latest branches |
| `git log --oneline main..upstream/main` | Preview what the original has that you lack |
| `git switch main` | Stand on the branch you are about to sync |
| `git merge upstream/main` | Integrate the original's `main` into yours |
| `git push origin main` | Publish the synced branch to your fork |

## Common Mistakes

- **Cloning the original instead of your fork:** then `origin` points at a repository you cannot push to, and every push fails with a permission error. Check `git remote -v`; fix the URL with `git remote set-url` if needed.
- **Trying to push to `upstream`:** you have no write access to the original project — that is what pull requests are for. Push only to `origin`.
- **Committing your own work on your fork's `main`:** syncing then requires merges and risks conflicts. Keep `main` as a clean mirror of `upstream/main` and do your work on feature branches.
- **Syncing the fork on GitHub but not locally (or the reverse):** the **Sync fork** button updates GitHub only; `git pull` updates your clone. Both copies need the update.
- **Forgetting to sync before starting new work:** a feature branched from a month-old `main` inherits a month of drift. Fetch and sync first, then branch.

## Exercise

1. Fork a small public repository on GitHub (or simulate one locally: two bare repositories, one acting as the original and one as the fork, plus a clone of the fork).
2. Clone your fork and add the original as `upstream`. Verify both remotes with `git remote -v`.
3. Make a new commit in the original project (in the simulation, push one from a second clone of the original).
4. In your fork's clone, run `git fetch upstream`, preview with `git log --oneline main..upstream/main`, merge `upstream/main` into `main`, and push to `origin`.
5. Confirm your fork's `main` now matches the original, for example with `git log --oneline -3` in both.

## Official References

This lesson follows the official Git and GitHub documentation:

- [GitHub Docs: Syncing a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork)
- [GitHub Docs: Configuring a remote repository for a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/configuring-a-remote-repository-for-a-fork)
- [Git documentation: git-remote](https://git-scm.com/docs/git-remote)
- [Git documentation: git-fetch](https://git-scm.com/docs/git-fetch)

---

[Previous: Upstream Branches](39-upstream-branches.md) · [Index](README.md) · [Next: Safe Force Push — `git push --force-with-lease`](41-safe-force-push.md)
