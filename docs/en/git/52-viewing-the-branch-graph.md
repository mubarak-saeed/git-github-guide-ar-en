# Lesson 52: Viewing the Branch Graph

[النسخة العربية](../../ar/git/52-viewing-the-branch-graph.md)

## What it is

`git log --graph` draws the history as an ASCII graph: each commit is a `*`, and lines connect commits to their parents, so branches splitting and merging become visible. Combined with `--oneline`, `--all`, and `--decorate`, it is the standard one-command picture of a repository.

- `--graph` draws the lines.
- `--oneline` keeps one line per commit.
- `--all` includes every branch, not just the current one.
- `--decorate` labels commits with branch and tag names, such as `(HEAD -> main)`.

```mermaid
flowchart LR
    A["git log --graph --oneline<br/>--all --decorate"] --> B["ASCII graph:<br/>* commits, | and / lines,<br/>(branch) labels"]
```

## Why you need it

- To see how branches split, diverged, and merged, before merging or rebasing.
- To confirm where `HEAD`, each branch, and each tag currently point.
- To understand why a range like `main..feature` (previous lesson) contains the commits it does.

## Practical Example

Assume `feature` and `main` each have one commit after splitting, as in the previous lesson.

1. Draw the whole graph:

   ```bash
   git log --graph --oneline --all --decorate
   ```

   ```text
   * 1c2dedc (feature) feat: add feature line
   | * 341c725 (HEAD -> main) docs: update manual on main
   |/
   * 3a63a77 docs: clarify TODO wording
   * 9a3b8c7 docs: rename guide to manual
   * f718860 refactor: rename login to signin
   * 1aa91f9 feat: add app and guide
   ```

   Read it top to bottom, newest first. The `|` column is the `feature` line continuing down while `main`'s commit is shown in the second column; `|/` is where the two lines join back at the split point, `3a63a77`.

2. After merging `feature` into `main` with a merge commit, the graph shows the diamond shape:

   ```bash
   git log --graph --oneline --all --decorate
   ```

   ```text
   *   10624c8 (HEAD -> main) merge: feature into main
   |\
   | * 1c2dedc (feature) feat: add feature line
   * | 341c725 docs: update manual on main
   |/
   * 3a63a77 docs: clarify TODO wording
   ```

   `|\` shows the merge commit having two parents: `main`'s previous commit below it, and the `feature` commit in the second column.

3. Limit the graph to named branches instead of everything:

   ```bash
   git log --graph --oneline --decorate main feature
   ```

4. Show only the first-parent line of `main` — the path merges were brought into, skipping the side branches' inner commits:

   ```bash
   git log --graph --oneline --first-parent main
   ```

   ```text
   * 341c725 docs: update manual on main
   * 3a63a77 docs: clarify TODO wording
   * 9a3b8c7 docs: rename guide to manual
   * f718860 refactor: rename login to signin
   * 1aa91f9 feat: add app and guide
   ```

5. Show only the commits that carry a branch or tag label, to see the landmarks:

   ```bash
   git log --graph --oneline --all --decorate --simplify-by-decoration
   ```

6. Limit a long graph to the newest commits:

   ```bash
   git log --graph --oneline --all --decorate -n 10
   ```

## Commands

| Command | What it does |
|---|---|
| `git log --graph --oneline --all --decorate` | Full branch graph with labels |
| `git log --graph --oneline --decorate main feature` | Graph of two named branches |
| `git log --graph --oneline --first-parent main` | Only the first-parent line of `main` |
| `git log --graph --oneline --all --decorate -n 10` | Newest 10 commits of the graph |
| `git log --graph --oneline --all --decorate --simplify-by-decoration` | Only labeled commits (branches/tags) |
| `git log --graph --all --decorate` | Graph with full commit details |

## Common Mistakes

- **Forgetting `--all`:** without it, the graph only shows history reachable from `HEAD`, so other branches seem to vanish.
- **Forgetting `--decorate`:** without labels you see the shape but not which commit each branch points to.
- **Reading the graph bottom-up:** it is newest first, like every `git log`. The split point is *below* the branch commits.
- **Expecting a straight line after merging:** a merge commit creates the `|\` … `|/` diamond. A straight line means the merge was a fast-forward or the history was rebased.
- **Using the graph on a huge history without a limit:** add `-n` or a branch name to keep it readable; press `q` to leave the pager.

## Exercise

1. In a repository with at least two branches, run `git log --graph --oneline --all --decorate` and find where the branches split.
2. Merge one branch into the other with `--no-ff`, then draw the graph again and find the merge diamond.
3. Compare with `--first-parent` on `main` and note which commits disappeared.
4. Run the graph without `--all` and explain what is missing.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Pro Git: Viewing the Commit History](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)

---

[Previous: Comparing Branches or Commits](51-comparing-branches-or-commits.md) · [Index](README.md) · [Next: Change Statistics — `git diff --stat`](53-change-statistics.md)
