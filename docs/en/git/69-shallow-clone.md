# Lesson 69: Shallow Clone

[النسخة العربية](../../ar/git/69-shallow-clone.md)

## What it is

A shallow clone downloads only the most recent commits of a branch instead of the full history. `git clone --depth 1` fetches exactly one commit: the current tip, with its full file contents, but none of its ancestors.

Git records the boundary in `.git/shallow`: those commits exist locally, but their parents were never downloaded.

```mermaid
flowchart LR
    A["Full history<br/>C1 → C2 → C3 → C4 → C5"] --> B["--depth 1"]
    B --> C["Local copy<br/>C5 only (shallow boundary)"]
```

## Why you need it

- CI pipelines: a build usually needs only the latest code, so `--depth 1` makes checkouts fast and small.
- Trying out a project: download the current state without years of history.
- Anywhere bandwidth or disk is limited and history is irrelevant.

## Practical Example

### Step 1: Clone with limited depth

```bash
git clone --depth 1 https://github.com/example/project.git
cd project
git log --oneline
```

`git log` shows a single commit — the tip. The files are complete; only history is missing.

For a few more commits, and only one branch:

```bash
git clone --depth 10 --single-branch --branch main https://github.com/example/project.git
```

You can also limit by date instead of count: `--shallow-since=2026-01-01`.

> Note: when cloning from a local path, Git may ignore `--depth` because it copies/hardlinks objects directly. Use a `file://` URL to force the real transport: `git clone --depth 1 file:///path/to/project`.

### Step 2: Check whether a repository is shallow

```bash
git rev-parse --is-shallow-repository
```

```text
true
```

### Step 3: Deepen the history later

Fetch more commits without starting over:

```bash
git fetch --deepen=50
```

Or fetch the complete history and stop being shallow:

```bash
git fetch --unshallow
git rev-parse --is-shallow-repository
```

```text
false
```

After `--unshallow`, `git log` shows the full history.

## Commands

| Command | What it does |
|---|---|
| `git clone --depth 1 <url>` | Clone only the latest commit |
| `git clone --depth 10 --single-branch --branch main <url>` | Last 10 commits of one branch |
| `git clone --shallow-since=<date> <url>` | History since a date |
| `git rev-parse --is-shallow-repository` | Print `true` if the clone is shallow |
| `git fetch --deepen=<n>` | Fetch `n` more commits of history |
| `git fetch --unshallow` | Fetch the full history |

## Common Mistakes

- **Expecting full `git log` / `git blame`:** history before the shallow boundary simply is not there. Deepen or unshallow first.
- **Merging or rebasing against old history:** operations that need a common ancestor older than the boundary fail or behave unexpectedly until you fetch more history.
- **Pushing from a shallow clone:** Git restricts pushes from shallow repositories in some cases; unshallow before doing serious work.
- **Using `--depth` with a local path and seeing full history:** use a `file://` URL so Git uses the transport instead of copying objects.
- **Choosing shallow when you need history but not all files:** that is partial clone (`--filter=blob:none`, previous lesson), which keeps every commit.

## Exercise

1. Clone a practice repository with several commits using `--depth 1` (via a `file://` URL if it is local).
2. Run `git log --oneline` and `git rev-parse --is-shallow-repository` and note the results.
3. Run `git fetch --deepen=2` and check `git log --oneline` again.
4. Run `git fetch --unshallow`, confirm the full history is present and `--is-shallow-repository` now prints `false`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-clone](https://git-scm.com/docs/git-clone)
- [Git documentation: git-fetch](https://git-scm.com/docs/git-fetch)

---

[Previous: Partial Clone](68-partial-clone.md) · [Index](README.md) · [Next: Bare Repositories](70-bare-repositories.md)
