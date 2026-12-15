# Lesson 66: Subtree

[النسخة العربية](../../ar/git/66-subtree.md)

## What it is

`git subtree` copies the contents of another repository into a subdirectory of your repository, as ordinary files in your own history. Unlike a submodule (previous lesson), there is no `.gitmodules`, no pinned commit, and no separate clone: anyone who clones your repository gets everything.

The trade-off: the copied code becomes part of your history, so your repository grows, and syncing updates is a deliberate merge operation.

```mermaid
flowchart LR
    A["Library repository"] -->|"git subtree add --prefix=vendor/lib"| B["Your repository<br/>vendor/lib/ as normal files"]
    B -->|"git subtree pull"| B
    B -->|"git subtree push"| A
```

## Why you need it

- To vendor a dependency so that contributors need no extra commands — a plain clone just works.
- To include code from a repository your users may not have access to.
- To split a subdirectory out into its own repository later with `git subtree split`.

## Practical Example

### Step 1: Add a subtree

Your working tree must be clean, and the prefix directory must not exist yet:

```bash
git subtree add --prefix=vendor/lib https://github.com/example/lib.git main --squash
```

- `--prefix=vendor/lib` — where the code lands in your repository.
- `main` — the branch of the library to import.
- `--squash` — import the library's history as a single squashed commit instead of merging its full history. This keeps your log readable and is the common choice.

Git creates two commits: the squashed import and a merge commit that joins it into your branch. Afterwards, `vendor/lib` contains the library's files, tracked like any other files.

> Note: with a local path as the source, allow the `file` protocol for that command, as with submodules: `git -c protocol.file.allow=always subtree add --prefix=vendor/lib ../lib main --squash`.

### Step 2: Pull updates from the library

When the library publishes new commits:

```bash
git subtree pull --prefix=vendor/lib https://github.com/example/lib.git main --squash
```

Use the same `--squash` choice as when you added it, so each update arrives as one squashed commit plus a merge.

### Step 3: Push your local changes back (optional)

If you fixed a bug inside `vendor/lib` and want to send it upstream:

```bash
git subtree push --prefix=vendor/lib https://github.com/example/lib.git fix-branch
```

Git extracts the commits that touched `vendor/lib` (via `git subtree split`) and pushes them as a branch in the library repository.

### Step 4: Split a directory into its own repository

To turn an existing subdirectory into a standalone history:

```bash
git subtree split --prefix=vendor/lib -b lib-history
```

This creates a branch `lib-history` containing only the commits that touched `vendor/lib`, rewritten as if that directory had always been the root.

## Commands

| Command | What it does |
|---|---|
| `git subtree add --prefix=<dir> <repo> <branch> --squash` | Import another repository into a subdirectory |
| `git subtree pull --prefix=<dir> <repo> <branch> --squash` | Merge upstream updates into the subdirectory |
| `git subtree push --prefix=<dir> <repo> <branch>` | Push local subdirectory changes upstream |
| `git subtree split --prefix=<dir> -b <branch>` | Extract a subdirectory's history into a branch |

> Tip: add the library as a named remote (`git remote add lib https://github.com/example/lib.git`) and then use `lib` instead of the full URL in every subtree command.

## Common Mistakes

- **Adding into an existing directory:** `git subtree add` requires the prefix to not exist. Remove or rename the folder first, or use `pull` if the subtree already exists.
- **Dirty working tree:** subtree refuses to run with uncommitted changes. Commit or stash first.
- **Mixing `--squash` and non-squash updates:** pick one style at `add` time and keep using it for every `pull`, or the history becomes confusing.
- **Expecting automatic updates:** nothing syncs by itself. Upstream changes arrive only when you run `git subtree pull`.
- **Choosing subtree when you need an exact pinned version:** that is what submodules do. Subtree is for "copy the code in and own it"; submodule is for "reference that repository at this commit".

## Exercise

1. Create a practice library repository `lib` with a committed file, and a `main` repository.
2. In `main`, run `git subtree add --prefix=vendor/lib ../lib main --squash` (with the `protocol.file.allow=always` form) and inspect `git log --oneline` to see the squashed and merge commits.
3. Clone `main` normally and confirm `vendor/lib` is present with no extra commands.
4. Add a commit in `lib`, then pull it into `main` with `git subtree pull` and verify the new content.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-subtree](https://git-scm.com/docs/git-subtree)

---

[Previous: Submodules](65-submodules.md) · [Index](README.md) · [Next: Sparse Checkout](67-sparse-checkout.md)
