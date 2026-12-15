# Lesson 83: Trunk-based development

[النسخة العربية](../../ar/git/83-trunk-based-development.md)

## What it is

**Trunk-based development** is a workflow where everyone integrates small changes into a single branch — the **trunk**, usually `main` — very frequently, at least once a day. Long-lived feature branches do not exist:

- Developers commit directly to the trunk, or use branches that live for hours, not weeks, and merge back the same day.
- Unfinished features are hidden behind **feature flags** (runtime switches) instead of being kept on a branch.
- Automated tests and continuous integration guard the trunk: every commit is built and tested, and a broken trunk is fixed immediately.
- Releases are cut from the trunk when needed; a short-lived release branch may exist only to stabilize a version.

```mermaid
flowchart LR
    A[Small change] --> T[main / trunk]
    B[Small change + feature flag off] --> T
    C[Short-lived branch, merged same day] --> T
    T --> CI[CI: build + tests on every commit]
    CI --> REL[Release from trunk]
```

## Why you need it

- **Integration problems surface immediately:** merging tiny changes daily avoids the "merge hell" of long-lived branches.
- The trunk is always close to releasable, which enables continuous delivery.
- Feature flags decouple **deploying** code from **releasing** a feature: code can ship dark and be switched on later.
- It demands discipline in return: strong automated tests, small commits, and a team habit of fixing a broken trunk before anything else.

## Practical Example

### Step 1: Commit a small, complete change directly to `main`

```bash
git switch main
printf 'flag_new_checkout = false\n' > flags.txt
git add flags.txt
git commit -m "feat: add checkout behind a feature flag"
```

The new checkout code can now be deployed safely: the flag is off, so users still see the old flow.

### Step 2: Keep integrating in small steps

```bash
printf 'small fix on trunk\n' >> README.md
git commit -am "fix: correct readme wording"
git log --oneline -3
git branch --show-current
```

Each commit is small, tested, and complete on its own — nobody waits days to integrate.

### Step 3: If you branch, keep it short-lived

```bash
git switch -c fix/login-typo
# make the fix, commit, push, get a quick review
git switch main
git merge --no-ff fix/login-typo
git branch -d fix/login-typo
```

The branch exists only long enough for a review; it is merged and deleted the same day.

### Step 4: Turn the feature on

When the checkout is ready, flip the flag in a tiny commit (or in your flag service) instead of merging a giant branch:

```bash
printf 'flag_new_checkout = true\n' > flags.txt
git commit -am "feat: enable new checkout"
```

## Commands

| Command | What it does |
|---|---|
| `git switch main` | Work on the trunk |
| `git commit -m "feat: ..."` | Integrate a small, complete change |
| `git pull --rebase` | Sync with the trunk before pushing, keeping history linear |
| `git switch -c fix/name` | Optional short-lived branch for review |
| `git merge --no-ff fix/name` | Merge it back the same day |
| `git branch -d fix/name` | Delete it immediately after merging |
| `git log --oneline -5` | See the steady stream of small trunk commits |

## Common Mistakes

- **Letting a "short-lived" branch live for weeks:** that is a feature branch workflow again, with the same merge pain. Merge or split the work.
- **Committing unfinished, unflagged code to the trunk:** incomplete work must be hidden behind a feature flag or kept out until it is safe.
- **Weak or slow automated tests:** without fast CI, nobody knows whether the trunk works, and trust in the workflow collapses.
- **Big-bang commits:** a 2,000-line commit cannot be reviewed or reverted safely. Split it into small, complete steps.
- **Ignoring a broken trunk:** when CI fails on `main`, fixing it is the team's first job; new work waits.
- **Leaving dead feature flags forever:** remove a flag and its old code path once the feature is fully rolled out.

## Exercise

1. In a practice repository on `main`, add a `flags.txt` file with a flag set to `false` and commit it.
2. Make two more small, independent commits directly on `main` and view them with `git log --oneline -3`.
3. Create a branch for a tiny fix, merge it back the same session, and delete it.
4. Flip the flag to `true` in its own commit, as if releasing the feature.

## Official References

- [Trunk Based Development](https://trunkbaseddevelopment.com/)
- [Trunk Based Development: Feature Flags](https://trunkbaseddevelopment.com/feature-flags/)
- [Pro Git: Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
- [Git documentation: git-switch](https://git-scm.com/docs/git-switch)

---

[Previous: GitHub Flow](82-github-flow.md) · [Index](README.md) · [Next: Feature branches](84-feature-branches.md)
