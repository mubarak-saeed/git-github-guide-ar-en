# Lesson 87: Atomic commits

[النسخة العربية](../../ar/git/87-atomic-commits.md)

## What it is

An **atomic commit** contains exactly one logical change, complete on its own: the project still builds and its tests still pass after that commit, and the commit message can describe it in one clear sentence.

Atomic does not mean tiny for its own sake. It means **one purpose per commit**:

- A refactor that prepares for a feature is one commit; the feature itself is another.
- A bug fix is separate from the formatting cleanup you noticed nearby.
- Documentation for a change can travel with it, or stand alone — but not hide inside an unrelated change.

```mermaid
flowchart LR
    W[Working directory:<br/>refactor + feature + docs mixed] --> S1[Stage refactor only]
    S1 --> C1["commit: refactor"]
    C1 --> S2[Stage feature only]
    S2 --> C2["commit: feat"]
    C2 --> S3[Stage docs only]
    S3 --> C3["commit: docs"]
```

## Why you need it

- **Review:** a reviewer can understand and approve one idea at a time.
- **Revert:** undoing one change with `git revert` does not drag unrelated changes with it.
- **Bisect:** `git bisect` can pinpoint the exact commit that introduced a bug only if each commit is one change and leaves the project working.
- **History as documentation:** `git log --oneline` reads like a changelog of decisions, not a pile of "updates".

## Practical Example

Suppose your working directory contains three unrelated changes. Commit them separately by staging selectively.

### Step 1: Commit the refactor alone

```bash
printf 'rename helper\n' > helper.txt
git add helper.txt
git commit -m "refactor: extract greeting helper"
```

### Step 2: Commit the feature alone

```bash
printf 'greeting feature\n' > greeting.txt
git add greeting.txt
git commit -m "feat: add greeting"
```

### Step 3: Commit the documentation alone

```bash
printf 'docs line\n' >> README.md
git commit -am "docs: document greeting"
```

### Step 4: Verify each commit is one idea

```bash
git log --oneline -3
git show --stat --oneline HEAD
```

The log shows three commits with three purposes, and `git show --stat` confirms the last one touched only `README.md`.

When a single file contains two logical changes, stage only part of it with `git add -p`, which walks you through each hunk and asks whether to stage it. Then commit, and repeat for the rest.

## Commands

| Command | What it does |
|---|---|
| `git status` | See everything that changed before deciding how to split it |
| `git add path` | Stage one logical change by file |
| `git add -p` | Stage selected hunks within a file, interactively |
| `git diff` | Review what is not yet staged |
| `git diff --staged` | Review exactly what the next commit will contain |
| `git commit -m "type: one clear purpose"` | Commit that single change |
| `git show --stat HEAD` | Verify the last commit touched only what it should |
| `git log --oneline -5` | Read the history as a list of single-purpose changes |

## Common Mistakes

- **The "everything" commit:** feature, fix, formatting, and renamed files in one commit. It cannot be reviewed, reverted, or bisected cleanly.
- **Committing broken intermediate states:** a commit that does not build poisons `git bisect` and blocks teammates. Each commit should leave the project working.
- **Splitting one change across commits that do not work alone:** the opposite error — half a feature in one commit and the other half in the next, neither complete.
- **Mixing formatting with logic:** reformatting a whole file inside a bug-fix commit hides the real change. Format in its own commit.
- **Using `git add .` blindly:** it stages everything, including files you never meant to commit. Stage deliberately, then check `git diff --staged`.
- **Waiting until the end of the day:** the longer you work without committing, the more purposes pile up. Commit each finished logical step.

## Exercise

1. In a practice repository, make three unrelated changes: edit a code file, add a new file, and update `README.md`.
2. Commit each one separately, staging by path, with a message that states its single purpose.
3. Edit one file in two places for two different reasons, then use `git add -p` to commit them as two commits.
4. Run `git log --oneline -5` and check that every line describes exactly one change.

## Official References

- [Pro Git: Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)
- [Git documentation: git-add](https://git-scm.com/docs/git-add)
- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Git documentation: git-revert](https://git-scm.com/docs/git-revert)

---

[Previous: Hotfix branches](86-hotfix-branches.md) · [Index](README.md) · [Next: Conventional Commits](88-conventional-commits.md)
