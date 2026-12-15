# Lesson 30: Cleaning untracked files — `git clean`

[النسخة العربية](../../ar/git/30-cleaning-untracked-files.md)

## What it is

`git clean` deletes **untracked** files — files in your working directory that Git is not tracking (shown as `??` in `git status`). Tracked files are never touched.

> ⚠️ **Warning — deleted untracked files are gone forever.** They were never committed, so Git has no copy and `git reflog` cannot help. Always preview with `-n` (dry run) before deleting anything.

```mermaid
flowchart LR
    A["git clean -n<br/>(dry run: preview)"] --> B["Read the list carefully"]
    B --> C["git clean -f<br/>(actually delete)"]
```

## Why you need it

- Your folder accumulated scratch files, test outputs, and downloads that were never meant to be committed.
- Build artifacts and generated folders clutter `git status` and hide the changes you care about.
- You want a pristine working directory, exactly matching the tracked files of the current commit.

## Practical Example

Suppose `git status -s` shows untracked clutter, and a committed `.gitignore` already ignores `*.log`:

```text
?? build/
?? scratch.txt
```

(`ignored.log` exists on disk too, but it is ignored, so it does not appear.)

1. **Preview first — always:**

   ```bash
   git clean -n
   ```

   ```text
   Would remove scratch.txt
   ```

   Note that the `build/` folder is not listed: by default, `git clean` does not delete directories. Add `-d` to include them:

   ```bash
   git clean -nd
   ```

   ```text
   Would remove build/
   Would remove scratch.txt
   ```

2. When the preview list is exactly what you want gone, delete for real with `-f` (force — Git refuses to clean without it, as a safety measure):

   ```bash
   git clean -f
   ```

   This removes `scratch.txt` but leaves `build/` and the ignored `ignored.log`.

3. Remove untracked directories as well:

   ```bash
   git clean -fd
   ```

4. To also remove **ignored** files (such as `ignored.log`, and typically build outputs and dependency folders), add `-x`:

   ```bash
   git clean -fdx -n
   git clean -fdx
   ```

   > ⚠️ **Warning:** `-x` ignores your `.gitignore` protections. It can delete local configuration, downloaded dependencies, and environment files such as `.env` if they are ignored. Preview with `-n` and read every line before running it for real.

5. To protect a specific file from cleaning, exclude it with `-e`:

   ```bash
   git clean -f -e keep.tmp
   ```

## Commands

| Command | What it does |
|---|---|
| `git clean -n` | Dry run: list untracked files that would be removed |
| `git clean -nd` | Dry run including untracked directories |
| `git clean -f` | Delete untracked files (force is required) |
| `git clean -fd` | Delete untracked files and directories |
| `git clean -fdx -n` | Preview deleting untracked **and ignored** files |
| `git clean -fdx` | Delete untracked and ignored files — use with great care |
| `git clean -f -e keep.tmp` | Delete untracked files except `keep.tmp` |
| `git clean -i` | Interactive mode: choose what to delete from a menu |

## Common Mistakes

- **Skipping the dry run:** `git clean -fd` deletes immediately, with no trash bin and no undo. The `-n` preview takes two seconds and prevents losing a file you still needed.
- **Forgetting `-d`:** without it, untracked directories survive, and `git status` still shows them. If a folder remains after cleaning, that is why.
- **Using `-x` casually:** ignored files are often ignored *because they matter locally* — `.env`, credentials, local databases. `-fdx` deletes them all.
- **Expecting `git clean` to undo edits:** it only removes untracked files. Modified tracked files are untouched; discarding those edits is `git restore` (Lesson 23).
- **Cleaning in the wrong folder:** `git clean` works from the current directory down. Run it from the repository root if you mean the whole project, and check the preview paths.

## Exercise

1. In a practice repository, create `scratch.txt`, a `build/` folder with a file inside, and an `ignored.log` covered by a committed `.gitignore`.
2. Run `git clean -n` and `git clean -nd`. What is the difference in the lists?
3. Delete only the files with `git clean -f`, verify what remains, then remove the folder with `git clean -fd`.
4. Preview `git clean -fdx -n` — why does `ignored.log` appear now? Delete it with `git clean -fdx`.
5. Create `keep.tmp` and `drop.tmp`, then clean while protecting one: `git clean -f -e keep.tmp`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-clean](https://git-scm.com/docs/git-clean)
- [Git documentation: gitignore](https://git-scm.com/docs/gitignore)

---

[Previous: Recovering lost commits — `git reflog`](29-recovering-lost-commits.md) · [Index](README.md) · [Next: Finding the commit that introduced a bug — `git bisect`](31-finding-the-commit-that-introduced-a-bug.md)
