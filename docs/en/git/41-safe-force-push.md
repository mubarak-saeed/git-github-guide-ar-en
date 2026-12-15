# Lesson 41: Safe Force Push — `git push --force-with-lease`

[النسخة العربية](../../ar/git/41-safe-force-push.md)

## What it is

Sometimes you rewrite a commit you already pushed — amending its message, rebasing your feature branch onto a newer `main`, or squashing commits. The rewritten history no longer fast-forwards from the remote branch, so a normal push is rejected (Lesson 36).

`git push --force` would overwrite the remote branch unconditionally — including commits a teammate pushed five minutes ago that you have never seen. That is how work gets destroyed.

`git push --force-with-lease` is the safe version. It overwrites the remote branch **only if the remote branch is still exactly where you last saw it** (your `origin/<branch>` record). If someone else pushed in the meantime, the lease check fails, the push is rejected, and nothing is lost.

```mermaid
flowchart LR
    A[You rewrote your branch<br/>amend / rebase / squash] --> B{Remote branch still<br/>where you last saw it?}
    B -->|"yes"| C[Force push succeeds<br/>forced update]
    B -->|"no: teammate pushed"| D[Rejected: stale info<br/>fetch and rethink]
```

## Why you need it

- To publish an amended commit message or a cleaned-up commit series on your own feature branch.
- To update a pull-request branch after rebasing it onto the latest `main`.
- To do all of that without any risk of silently erasing a teammate's commits — the lease makes the overwrite conditional on nobody else having touched the branch.

## Practical Example

### Step 1: Rewrite a pushed commit

You pushed a commit with a typo in its message:

```bash
git commit --amend -m "fix: typo in message"
git push
```

The normal push is rejected, because your amended commit and the remote's original commit have diverged:

```text
 ! [rejected]        main -> main (non-fast-forward)
```

### Step 2: Force-push with a lease

```bash
git push --force-with-lease
```

```text
To https://github.com/username/repository.git
 + 265f82e...2257142 main -> main (forced update)
```

The `+` and `(forced update)` mark a history rewrite on the remote. It succeeded because the remote branch was still at the commit you expected — nobody else had pushed.

### Step 3: When the lease protects you

Now imagine a teammate pushed a new commit to the same branch after your last fetch, and you amend and force-push again:

```bash
git push --force-with-lease
```

```text
 ! [rejected]        main -> main (stale info)
error: failed to push some refs to 'https://github.com/username/repository.git'
```

`(stale info)` means: the remote branch is **not** where you last saw it. Your picture of the remote is out of date, so Git refuses to overwrite work you have not seen. This rejection is the feature working as designed.

The correct response is to look before deciding anything:

```bash
git fetch
git log --oneline HEAD..origin/main
```

Now you can see your teammate's commit and integrate it properly — usually by rebasing your rewritten work on top of it — instead of erasing it.

### The explicit form

You can state the exact commit you expect the remote branch to be at:

```bash
git push --force-with-lease=feature/login:<expected-commit>
```

The push then succeeds only if `feature/login` on the remote is still at `<expected-commit>`. This is the strictest form and is useful in scripts, where "where I last saw it" should be pinned down precisely.

## Commands

| Command | What it does |
|---|---|
| `git push --force-with-lease` | Overwrite the remote branch only if it has not moved since your last fetch |
| `git push --force-with-lease=feature/login:<commit>` | Overwrite only if the remote branch is exactly at `<commit>` |
| `git fetch` | Refresh your picture of the remote after a `(stale info)` rejection |
| `git log --oneline HEAD..origin/main` | See the commits that appeared on the remote |
| `git push --force` | Unconditional overwrite — avoid; it can erase teammates' work |

## Common Mistakes

- **Using `--force` out of habit:** it overwrites whatever is on the remote, seen or unseen. Make `--force-with-lease` your default; there is almost never a reason to prefer plain `--force`.
- **Fetching right before force-pushing to "fix" a stale lease:** a fresh fetch updates your expectation, so the lease passes — and you overwrite your teammate's commit anyway. After `(stale info)`, inspect the new commits and integrate them; do not just re-arm the lease.
- **Force-pushing a shared branch like `main`:** even with a lease, rewriting `main` breaks every clone that already pulled it. Force-push only your own feature branches, and only before they are merged. (The example above used a practice repository; on a real project this belongs on a feature branch.)
- **Rewriting commits others have based work on:** if a teammate branched from your pushed commits, your rewrite strands their branch. Coordinate first, or avoid rewriting once others depend on the history.
- **Expecting the lease to check content:** it checks only that the remote branch pointer is where you expect. It cannot know whether overwriting is a good idea — that judgment is still yours.

## Exercise

1. In a practice repository, push a commit, amend its message with `git commit --amend`, and confirm plain `git push` is rejected.
2. Publish the amendment with `git push --force-with-lease` and read the `(forced update)` line.
3. Using two clones, push a new commit from the second clone. In the first clone — without fetching — amend again and try `git push --force-with-lease`. Confirm it is rejected with `(stale info)`.
4. In the first clone, run `git fetch` and `git log --oneline HEAD..origin/main` to see the commit the lease protected.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Pro Git: Rebasing — The Perils of Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)

---

[Previous: Syncing a Fork](40-syncing-a-fork.md) · [Index](README.md) · [Next: Lightweight Tags](42-lightweight-tags.md)
