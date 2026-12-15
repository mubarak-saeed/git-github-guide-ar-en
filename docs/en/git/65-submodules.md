# Lesson 65: Submodules

[النسخة العربية](../../ar/git/65-submodules.md)

## What it is

A **submodule** is a Git repository embedded inside another Git repository at a specific path. The parent repository does not copy the submodule's files into its own history; it records two things:

1. The submodule's URL, in a `.gitmodules` file.
2. The exact commit of the submodule to use, stored as a special entry (a "gitlink") in the parent's tree.

So the parent pins the submodule to one exact commit — not to a branch.

```mermaid
flowchart LR
    A["Parent repository"] --> B[".gitmodules<br/>path + URL"]
    A --> C["vendor/lib<br/>pinned to commit a151f76"]
    C --> D["Library repository<br/>(its own history)"]
```

## Why you need it

- To include a library, theme, or shared component that lives in its own repository and has its own release cycle.
- To pin a dependency to a tested commit, and upgrade it deliberately, commit by commit.
- To keep the parent repository small: the submodule's history is cloned separately.

## Practical Example

### Step 1: Add a submodule

```bash
git submodule add https://github.com/example/lib.git vendor/lib
```

Git clones the library into `vendor/lib`, creates `.gitmodules`, and stages both. Commit them:

```bash
git status
git commit -m "feat: add lib as a submodule"
```

`.gitmodules` now contains:

```ini
[submodule "vendor/lib"]
	path = vendor/lib
	url = https://github.com/example/lib.git
```

> Note: when adding a submodule from a local path (for example `git submodule add ../lib vendor/lib`), modern Git refuses the `file` protocol by default for security. For a local practice repository you can allow it for that one command: `git -c protocol.file.allow=always submodule add ../lib vendor/lib`.

### Step 2: Clone a project that has submodules

A plain `git clone` leaves submodule folders empty. Clone with their content:

```bash
git clone --recurse-submodules https://github.com/example/project.git
```

If you already cloned without it, initialize and fetch the submodules afterwards:

```bash
git submodule update --init --recursive
```

### Step 3: Check submodule status

```bash
git submodule status
```

```text
 a151f765358e24e72d0e9422d28a7fc4a5a409f2 vendor/lib (heads/main)
```

The leading space means the checked-out commit matches the one recorded in the parent. A `+` means the submodule is checked out at a different commit than the parent records.

### Step 4: Update a submodule to a newer commit

```bash
git submodule update --remote vendor/lib
git add vendor/lib
git commit -m "chore: update lib submodule"
```

`--remote` fetches the submodule and checks out the tip of its tracked branch. The parent then records the new pinned commit — updating a submodule is always a commit in the parent.

### Step 5: Remove a submodule

```bash
git rm vendor/lib
git commit -m "chore: remove lib submodule"
```

Modern Git removes the folder, the gitlink, and the `.gitmodules` entry together.

## Commands

| Command | What it does |
|---|---|
| `git submodule add <url> <path>` | Add a submodule at a path |
| `git clone --recurse-submodules <url>` | Clone including submodule contents |
| `git submodule update --init --recursive` | Initialize and fetch all submodules |
| `git submodule status` | Show each submodule's checked-out commit |
| `git submodule update --remote` | Move submodules to their branch tips |
| `git submodule deinit vendor/lib` | Empty a submodule folder without removing it |
| `git rm vendor/lib` | Remove a submodule completely |

## Common Mistakes

- **Empty submodule folders after cloning:** you cloned without `--recurse-submodules`. Run `git submodule update --init --recursive`.
- **Committing inside the submodule but not in the parent:** changes inside `vendor/lib` belong to the library repository. Commit and push them there first, then commit the new pinned commit in the parent — otherwise teammates cannot fetch the commit you pinned.
- **Being surprised by "detached HEAD" inside a submodule:** this is normal. A submodule is checked out at a pinned commit, not on a branch. Create a branch inside it before committing new work there.
- **Editing `.gitmodules` by hand and forgetting to sync:** after changing a URL, run `git submodule sync` so the local configuration picks it up.
- **Expecting the submodule to follow its branch automatically:** it never does. The parent pins an exact commit until someone updates it deliberately (Step 4).

## Exercise

1. Create two practice repositories: `lib` with one committed file, and `main`.
2. In `main`, add `lib` as a submodule at `vendor/lib` (use the `protocol.file.allow=always` form for the local path) and commit.
3. Clone `main` into a third folder with `--recurse-submodules` and confirm `vendor/lib` contains the library file.
4. Add a new commit in `lib`, then update the submodule in `main` and commit the new pin. Verify with `git submodule status`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-submodule](https://git-scm.com/docs/git-submodule)
- [Git documentation: gitsubmodules](https://git-scm.com/docs/gitsubmodules)
- [Git documentation: gitmodules](https://git-scm.com/docs/gitmodules)

---

[Previous: Git LFS](64-git-lfs.md) · [Index](README.md) · [Next: Subtree](66-subtree.md)
