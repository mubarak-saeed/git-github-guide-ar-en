# Lesson 53: Change Statistics — `git diff --stat`

[النسخة العربية](../../ar/git/53-change-statistics.md)

## What it is

`git diff --stat` summarizes a change instead of showing every line: one row per file with a small bar of `+` and `-` signs, then a total of files changed, insertions, and deletions. The same `--stat` option works with `git log` and `git show`, so you can summarize a single commit or a whole range.

Related forms give the same information in other shapes: `--shortstat` prints only the total line, and `--numstat` prints exact added/deleted line counts in a machine-readable form.

```mermaid
flowchart LR
    A["git diff<br/>every changed line"] --> B["git diff --stat<br/>one row per file + total"]
    B --> C["git diff --shortstat<br/>total only"]
    B --> D["git diff --numstat<br/>exact counts per file"]
```

## Why you need it

- To see the size and shape of a change before reading the full diff.
- To review a commit or branch quickly: which files, how much churn.
- To spot unexpectedly large changes, such as a generated file entering a commit.

## Practical Example

Assume you edited `src/app.txt` (one line added, not yet staged) and staged a new binary file `data.bin`.

1. Summarize your unstaged changes:

   ```bash
   git diff --stat
   ```

   ```text
    src/app.txt | 1 +
    1 file changed, 1 insertion(+)
   ```

   The bar after `|` is scaled to the change size: `+` for added lines, `-` for removed lines, with the total count before it.

2. Summarize the staged changes instead:

   ```bash
   git diff --cached --stat
   ```

   ```text
    data.bin | Bin 0 -> 9 bytes
    1 file changed, 0 insertions(+), 0 deletions(-)
   ```

   Binary files show `Bin` with the size before and after, because lines cannot be counted.

3. Summarize staged and unstaged changes together, against the last commit:

   ```bash
   git diff HEAD --stat
   ```

   ```text
    data.bin    | Bin 0 -> 9 bytes
    src/app.txt |   1 +
    2 files changed, 1 insertion(+)
   ```

4. Print only the total line with `--shortstat`, or exact counts with `--numstat`:

   ```bash
   git diff --shortstat
   git diff --numstat
   git diff --cached --numstat
   ```

   ```text
    1 file changed, 1 insertion(+)
   1	0	src/app.txt
   -	-	data.bin
   ```

   `--numstat` prints `added`, `deleted`, and the file name, tab-separated. Binary files show `-` `-` instead of numbers.

5. After committing, summarize that commit:

   ```bash
   git show --stat --oneline HEAD
   git log --stat -n 1 --oneline
   ```

   ```text
   946f591 feat: add main extra and binary
    data.bin    | Bin 0 -> 9 bytes
    src/app.txt |   1 +
    2 files changed, 1 insertion(+)
   ```

6. Summarize a range, for example the last two commits or a whole branch (previous lessons):

   ```bash
   git diff --stat HEAD~2 HEAD
   git diff --stat main...feature
   ```

7. Add `--summary` to also see file creations, deletions, and mode changes:

   ```bash
   git diff --summary HEAD~1 HEAD
   ```

   ```text
    create mode 100644 data.bin
   ```

## Commands

| Command | What it does |
|---|---|
| `git diff --stat` | Summary of unstaged changes |
| `git diff --cached --stat` | Summary of staged changes |
| `git diff HEAD --stat` | Staged and unstaged changes together |
| `git diff --shortstat` | Only the total line |
| `git diff --numstat` | Exact added/deleted counts per file |
| `git show --stat HEAD` | Summary of one commit |
| `git log --stat -n 3` | Summaries for the last 3 commits |
| `git diff --stat main...feature` | Summary of a branch's changes |
| `git diff --summary HEAD~1 HEAD` | File creations/deletions and mode changes |
| `git diff --stat=40 HEAD~1 HEAD` | Limit the summary width to 40 columns |

## Common Mistakes

- **Reading the bar as an exact count:** the `+`/`-` bar is scaled to fit the terminal; the number before it is the line count. Use `--numstat` for exact per-file numbers.
- **Forgetting which diff you are summarizing:** plain `git diff --stat` shows unstaged changes only. Staged changes need `--cached`, and both together need `HEAD`.
- **Expecting line counts for binary files:** they show `Bin 0 -> 9 bytes` in `--stat` and `-` `-` in `--numstat`.
- **Thinking a big stat means a big logical change:** reformatting or line-ending changes can touch every line of a file. Check the full diff when a stat looks surprising.
- **Confusing `--stat` with `--name-status`:** `--stat` shows sizes; `--name-status` shows only file names with A/M/D letters.

## Exercise

1. Edit a file without staging it and run `git diff --stat`, then stage it and compare with `git diff --cached --stat`.
2. Run `--shortstat` and `--numstat` on the same change and compare the three forms.
3. Summarize your last commit with `git show --stat HEAD`.
4. Summarize a branch with `git diff --stat main...feature` before merging it.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-diff](https://git-scm.com/docs/git-diff)
- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Git documentation: git-show](https://git-scm.com/docs/git-show)

---

[Previous: Viewing the Branch Graph](52-viewing-the-branch-graph.md) · [Index](README.md) · [Next: Checking Repository Integrity — `git fsck`](54-checking-repository-integrity.md)
