# Lesson 74: Splitting a Large Commit

[النسخة العربية](../../ar/git/74-splitting-a-large-commit.md)

## What it is

Splitting is the opposite of squashing (Lesson 73): one commit that mixes several unrelated changes is taken apart and recommitted as a series of smaller, atomic commits — one per logical change.

```mermaid
flowchart LR
    A["One big commit<br/>feature + refactor + fix"] -->|"reset, then stage<br/>in pieces"| B["feat: ..."]
    B --> C["refactor: ..."]
    C --> D["fix: ..."]
```

The total content stays the same; only how it is grouped into commits changes. Like all rewriting, the new commits get new hashes.

## Why you need it

- Reviewers can understand, approve, or request changes per topic instead of facing one huge diff.
- A bug fix buried inside a feature commit can be cherry-picked or reverted on its own.
- `git bisect` (Lesson 31) and `git blame` (Lesson 32) become far more precise.

## Practical Example

### Splitting the last commit

Suppose the last commit touched `x.txt` (a feature) and `y.txt` (an unrelated fix):

```bash
git reset HEAD~1
git status
```

A plain (mixed) reset undoes the commit but keeps all changes in your working directory, unstaged. Now commit them in pieces:

```bash
git add x.txt
git commit -m "feat: add x"
git add y.txt
git commit -m "fix: correct y"
```

### Splitting changes inside one file

When a single file contains two unrelated changes, stage them hunk by hunk with `git add -p` (patch mode):

```bash
git add -p app.txt
```

Git shows each hunk and asks `Stage this hunk [y,n,q,a,d,s,e,?]?`:

- `y` — stage this hunk
- `n` — leave it for a later commit
- `s` — split the hunk into smaller pieces (when changes are close together)
- `e` — edit the hunk manually for full control

Stage the first topic, commit it, then stage the rest:

```bash
git add -p app.txt      # answer y only for the feature hunks
git diff --cached       # verify exactly what is staged
git commit -m "feat: ..."
git add app.txt
git commit -m "refactor: ..."
```

Always check `git diff --cached` before committing a partial staging — it shows precisely what will enter the commit.

### Splitting an older commit

Use interactive rebase and stop at the commit with `edit`:

```bash
git rebase -i HEAD~3
# change "pick" to "edit" on the large commit
git reset HEAD^          # uncommit it, keeping its changes
git add <first part>
git commit -m "feat: first part"
git add <second part>
git commit -m "fix: second part"
git rebase --continue
```

Git then replays the following commits on top of your split pieces. If a later commit touched the same lines, you may need to resolve a conflict.

### Verifying nothing was lost

The final tree should match the original. Compare against your backup branch (Lesson 71) or the original hash from the reflog:

```bash
git diff <original-hash> HEAD
```

An empty diff means the split changed only the grouping, not the content.

## Commands

| Command | What it does |
|---|---|
| `git reset HEAD~1` | Undo the last commit, keep changes unstaged |
| `git add -p file.txt` | Stage selected hunks of a file |
| `git diff --cached` | Verify what is staged before committing |
| `git rebase -i HEAD~3` + `edit` | Stop at an older commit to split it |
| `git reset HEAD^` (during rebase) | Uncommit the stopped-at commit |
| `git diff <original> HEAD` | Confirm the split preserved the content |

## Common Mistakes

- **Splitting published commits:** the same golden rule applies — only split history that others have not based work on, or coordinate a force push with `--force-with-lease`.
- **Committing without checking the staged diff:** with `git add -p` it is easy to stage one hunk too many. `git diff --cached` is your safety check.
- **Leaving the working tree dirty mid-split:** forgetting a leftover hunk means the final content differs from the original. End with a clean `git status` and the empty-diff check above.
- **Splitting into pieces that do not stand alone:** ideally each resulting commit still builds and passes tests, so bisect stays useful. Order the pieces so dependencies come first.
- **Using `git reset --hard` by accident:** that discards the changes instead of unstaging them. For splitting you want the default mixed reset.

## Exercise

1. In a practice repository, create one commit that adds two unrelated files.
2. Split it into two commits using `git reset HEAD~1` and selective `git add`.
3. Edit one file in two distant places, commit both changes together, then split them with `git add -p`.
4. Verify with `git diff <original-hash> HEAD` that nothing changed overall.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-add](https://git-scm.com/docs/git-add)
- [Git documentation: git-reset](https://git-scm.com/docs/git-reset)
- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)

---

[Previous: Squashing Commits](73-squashing-commits.md) · [Index](README.md) · [Next: Removing a Sensitive File from All History — `git filter-repo`](75-removing-a-sensitive-file-from-all-history.md)
