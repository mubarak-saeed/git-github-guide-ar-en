# Lesson 67: Sparse Checkout

[النسخة العربية](../../ar/git/67-sparse-checkout.md)

## What it is

Sparse checkout limits your **working tree** to a subset of the repository's directories. The repository still knows about every file, but only the directories you choose are written to disk; the rest are hidden.

It is the tool for monorepos: one huge repository, but you only work on `src/` (or one service out of fifty).

```mermaid
flowchart LR
    A["Repository<br/>src/ docs/ assets/ services/"] --> B["Sparse checkout: set src"]
    B --> C["Working tree<br/>README.md + src/ only"]
```

## Why you need it

- To keep a monorepo checkout small and fast on your machine.
- To reduce noise: editors, search, and builds only see the part you work on.
- Combined with partial clone (next lesson), to avoid even downloading the parts you do not need.

## Practical Example

Suppose a repository contains `src/`, `docs/`, and `assets/`, and you only need `src/`.

### Step 1: Clone without checking out, then set the sparse pattern

```bash
git clone --no-checkout https://github.com/example/monorepo.git
cd monorepo
git sparse-checkout init --cone
git sparse-checkout set src
git checkout main
```

`--cone` is the recommended mode: you name directories, and Git includes those directories, their contents, and the files at the repository root. Your working tree now contains only:

```text
README.md
src/
```

`docs/` and `assets/` are not on disk — but they still exist in the repository and in every commit.

### Step 2: See and change the selection

```bash
git sparse-checkout list
```

```text
src
```

Add another directory, or replace the selection:

```bash
git sparse-checkout add docs
git sparse-checkout set src assets
```

Each change immediately updates the working tree: newly included directories appear, removed ones disappear from disk (their content remains safely in the repository).

### Step 3: Clone directly into a sparse checkout

For a large repository, combine sparse checkout with a partial clone so unneeded files are not even downloaded:

```bash
git clone --filter=blob:none --sparse https://github.com/example/monorepo.git
cd monorepo
git sparse-checkout set src
```

`--sparse` starts with only the root files checked out; `set` then adds your directories.

### Step 4: Turn sparse checkout off

```bash
git sparse-checkout disable
```

The full working tree is restored.

## Commands

| Command | What it does |
|---|---|
| `git sparse-checkout init --cone` | Enable sparse checkout in cone (directory) mode |
| `git sparse-checkout set <dir>...` | Replace the included directories |
| `git sparse-checkout add <dir>` | Add a directory to the selection |
| `git sparse-checkout list` | Show the current selection |
| `git sparse-checkout disable` | Restore the full working tree |
| `git clone --filter=blob:none --sparse <url>` | Clone sparsely, downloading files on demand |

## Common Mistakes

- **Thinking hidden files were deleted:** they were not. They are in the repository; only your working tree is filtered. `git sparse-checkout disable` brings everything back.
- **Committing a deletion you did not make:** you cannot accidentally delete hidden files by committing — Git knows they are intentionally absent from your working tree.
- **Using non-cone patterns without need:** the older pattern mode (`.git/info/sparse-checkout` with `.gitignore`-style patterns) still exists, but cone mode is faster and simpler. Prefer `--cone`.
- **Expecting sparse checkout alone to save download size:** by itself it only filters the working tree; the clone still downloaded everything. Pair it with `--filter=blob:none` (partial clone) to save bandwidth too.
- **Editing a file outside the selection:** if a file is not on disk, add its directory first with `git sparse-checkout add`.

## Exercise

1. In a practice repository, create `src/`, `docs/`, and `assets/` with a file in each, plus a root `README.md`, and commit.
2. Clone it with `--no-checkout`, enable cone mode, `set src`, and check out `main`. Confirm only `README.md` and `src/` are on disk.
3. Run `git sparse-checkout add docs` and confirm `docs/` appears.
4. Run `git sparse-checkout disable` and confirm the full tree is back.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-sparse-checkout](https://git-scm.com/docs/git-sparse-checkout)
- [Git documentation: git-clone](https://git-scm.com/docs/git-clone)

---

[Previous: Subtree](66-subtree.md) · [Index](README.md) · [Next: Partial Clone](68-partial-clone.md)
