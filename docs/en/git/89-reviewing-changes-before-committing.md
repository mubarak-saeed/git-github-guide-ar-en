# Lesson 89: Reviewing changes before committing

[النسخة العربية](../../ar/git/89-reviewing-changes-before-committing.md)

## What it is

Reviewing changes before committing means reading your own diff — exactly what is about to enter history — before you run `git commit`. Three views cover it:

- `git status` shows **which** files changed and whether each change is staged.
- `git diff` shows the **unstaged** changes, line by line.
- `git diff --staged` shows the **staged** changes: precisely what the next commit will contain.

Add `git diff --check` to catch whitespace errors such as trailing spaces and leftover conflict markers. This self-review is the last cheap moment to catch debug code, accidental edits, and secrets before they become permanent history.

```mermaid
flowchart LR
    W[Working directory] --> ST["git status: which files?"]
    ST --> D1["git diff: unstaged lines"]
    D1 --> ADD[Stage deliberately]
    ADD --> D2["git diff --staged: exact commit content"]
    D2 --> CHK["git diff --staged --check"]
    CHK -->|clean| C[git commit]
    CHK -->|problem found| FIX[Fix, re-stage, review again]
    FIX --> D2
```

## Why you need it

- It catches **accidents**: debug prints, commented-out code, editor reformatting, and files you never meant to touch.
- It enforces **atomic commits** (Lesson 87): if the staged diff shows two purposes, split it before committing.
- It is a **secret filter**: a key pasted into a config file is visible in the diff now, and painful to remove from history later (next lesson).
- Reviewers get a cleaner pull request, and you answer fewer "what is this change?" comments.

## Practical Example

### Step 1: Create one staged and one unstaged change

```bash
printf 'staged change\n' > review.txt
git add review.txt
printf 'unstaged change\n' >> README.md
git status --short
```

Output:

```text
 M README.md
A  review.txt
```

The first column is the staged state, the second is the working-directory state: `review.txt` is added and staged, `README.md` is modified but not staged.

### Step 2: Read both diffs

```bash
git diff
git diff --staged
```

`git diff` shows the new `unstaged change` line in `README.md`; `git diff --staged` shows the new `review.txt` file. Only the staged part will be committed — confirm that is what you intend.

### Step 3: Check for whitespace errors

```bash
git diff --check
git diff --staged --check
```

No output means clean. If a staged line ends with trailing spaces, the check reports it and fails:

```text
review.txt:2: trailing whitespace.
```

Fix the line, re-stage with `git add review.txt`, and run the check again.

### Step 4: Commit only after the review passes

```bash
git commit -m "feat: add review notes"
git status
```

If the review shows something that does not belong, unstage it with `git restore --staged <file>` or stage only part of a file with `git add -p`, then review the staged diff once more.

## Commands

| Command | What it does |
|---|---|
| `git status` / `git status --short` | Which files changed, staged or not |
| `git diff` | Unstaged changes, line by line |
| `git diff --staged` | Exactly what the next commit will contain |
| `git diff --stat` / `git diff --staged --stat` | Summary of changed files and line counts |
| `git diff --check` | Flag whitespace errors and conflict markers |
| `git add -p` | Stage selected hunks after reviewing them |
| `git restore --staged <file>` | Unstage a file that does not belong in this commit |
| `git show HEAD` | Re-read the commit you just made, as a final check |

## Common Mistakes

- **Committing with `git add .` and no review:** everything in the folder goes in, including temporary files, local configuration, and secrets.
- **Reading `git diff` but not `git diff --staged`:** the commit contains the staged version, which may differ from what you just read if you edited after staging.
- **Editing after staging and forgetting to re-stage:** the commit then contains the older version, and your fix stays uncommitted.
- **Ignoring `git diff --check` failures:** trailing whitespace and conflict markers create noisy diffs and broken files for the next person.
- **Reviewing only file names:** `git status` cannot show a pasted API key or a debug line; only the diff can.
- **Skipping the review because "it is a small change":** small commits are exactly where an accidental extra file hides unnoticed.

## Exercise

1. In a practice repository, modify one tracked file and create one new file; stage only the new file.
2. Run `git status --short` and explain both columns for each line.
3. Read `git diff` and `git diff --staged`, and state which change a commit would contain right now.
4. Add trailing spaces to a staged line, run `git diff --staged --check`, fix the problem, and re-stage.
5. Commit, then verify your work with `git show HEAD`.

## Official References

- [Git documentation: git-diff](https://git-scm.com/docs/git-diff)
- [Git documentation: git-status](https://git-scm.com/docs/git-status)
- [Pro Git: Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)
- [GitHub Docs: Reviewing proposed changes in a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request)

---

[Previous: Conventional Commits](88-conventional-commits.md) · [Index](README.md) · [Next: Never committing secrets](90-never-committing-secrets.md)
