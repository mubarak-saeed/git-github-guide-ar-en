# Lesson 79: Archiving a Project Snapshot — `git archive`

[النسخة العربية](../../ar/git/79-archiving-a-project-snapshot.md)

## What it is

`git archive` exports the files of a single commit, tag, or tree as a `.zip` or `.tar` file — a clean snapshot of the project at that point, **without** the `.git` directory and without any history.

```mermaid
flowchart LR
    A["Tag v1.0.0"] -->|"git archive<br/>--format=zip"| B["myapp-v1.0.0.zip<br/>(files only,<br/>no .git, no history)"]
```

This is exactly what GitHub offers as the "Source code (zip)" download on a release page.

## Why you need it

- Publishing a release snapshot for users who do not use Git.
- Sending a client or reviewer the project files at a specific version.
- Feeding a clean source tree into a build or deployment process.

For transferring *history*, use `git bundle` (previous lesson) instead.

## Practical Example

1. Archive a tag as a zip, with a top-level folder inside:

   ```bash
   git archive --format=zip --prefix=myapp-v1.0.0/ -o myapp-v1.0.0.zip v1.0.0
   ```

   `--prefix` puts every file under `myapp-v1.0.0/` inside the archive, so unzipping does not scatter files into the current folder. Note the trailing slash.

2. Or create a compressed tarball of the current branch tip:

   ```bash
   git archive --format=tar.gz --prefix=myapp/ -o myapp.tar.gz HEAD
   ```

   Without `-o`, the archive is written to standard output, so you can pipe it: `git archive HEAD | tar -t` lists its contents.

3. Archive only part of the tree by naming paths:

   ```bash
   git archive -o docs.zip HEAD docs/
   ```

### Controlling what goes in: `.gitattributes`

Two attributes (Lesson 55) affect archives:

- `export-ignore` — keep a tracked file out of archives, for example test fixtures or CI configuration:

  ```text
  tests/ export-ignore
  .github/ export-ignore
  ```

- `export-subst` — expand placeholders such as `$Format:%H$` in a file with commit information when archiving, useful for a `version.txt` that records exactly which commit a snapshot came from:

  ```text
  version.txt export-subst
  ```

Both only apply to `git archive` (and GitHub's source downloads); normal clones and commits are unaffected.

## Commands

| Command | What it does |
|---|---|
| `git archive --format=zip -o out.zip v1.0.0` | Zip snapshot of a tag |
| `git archive --format=tar.gz -o out.tar.gz HEAD` | Gzipped tarball of the current tip |
| `git archive --prefix=myapp/ HEAD` | Put files under a top-level folder |
| `git archive -o docs.zip HEAD docs/` | Archive only a subfolder |
| `git archive HEAD \| tar -t` | List archive contents without extracting |

## Common Mistakes

- **Expecting history or `.git` inside:** an archive is files only. The receiver cannot commit back or see past versions — that is a bundle's job.
- **Archiving uncommitted changes:** `git archive HEAD` uses the commit, not your working directory. Uncommitted edits and untracked files are not included; commit first if they belong in the snapshot.
- **Forgetting `--prefix`:** without it, unzipping drops loose files into whatever folder the user is in.
- **Assuming `.gitignore` controls archives:** ignored-but-tracked files still appear. Use `export-ignore` in `.gitattributes` to exclude tracked files.
- **Archiving a branch name that moves:** for a release, archive the tag, so the snapshot always matches the released version.

## Exercise

1. In a practice repository, tag a commit `v1.0.0` and create a zip archive of it with a `--prefix`.
2. Unzip it elsewhere and confirm there is no `.git` folder.
3. Add a `tests/` folder, mark it `export-ignore` in `.gitattributes`, commit, and archive again. Confirm `tests/` is absent from the archive but present in the repository.
4. Modify a file without committing, archive `HEAD`, and check that your modification is not in the snapshot.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-archive](https://git-scm.com/docs/git-archive)
- [Git documentation: gitattributes](https://git-scm.com/docs/gitattributes)

---

[Previous: Bundling and Transferring a Repository — `git bundle`](78-bundling-and-transferring-a-repository.md) · [Index](README.md) · [Next: Repository Maintenance — `git gc` and `git prune`](80-repository-maintenance.md)
