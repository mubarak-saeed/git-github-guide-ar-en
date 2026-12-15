# Lesson 70: Bare Repositories

[النسخة العربية](../../ar/git/70-bare-repositories.md)

## What it is

A **bare repository** is a Git repository with no working tree: it contains only the Git data itself — `HEAD`, `config`, `objects/`, `refs/`, `hooks/` — and no checked-out files you can edit. By convention its directory name ends in `.git`, for example `project.git`.

Bare repositories are how Git servers store projects: GitHub, GitLab, and a simple server you set up yourself all keep bare repositories that developers clone from and push to.

```mermaid
flowchart LR
    A["Your clone<br/>(working tree + .git)"] -->|"git push"| B["Bare repository<br/>project.git (server)"]
    B -->|"git clone / git pull"| C["Teammate's clone"]
```

## Why you need it

- To host a shared central repository on your own server or a shared drive, without any hosting service.
- To understand what you push to: every remote repository is bare.
- For backups and mirrors of a repository (`--mirror`).

## Practical Example

### Step 1: Create a bare repository

From scratch:

```bash
git init --bare project.git
ls project.git
```

```text
HEAD  branches  config  description  hooks  info  objects  refs
```

Notice there is no `.git` folder inside — this directory **is** the Git data, and there are no project files.

Or turn an existing repository into a bare copy:

```bash
git clone --bare ./project project.git
```

### Step 2: Push to it and clone from it

In your normal working repository:

```bash
git remote add origin /path/to/project.git
git push -u origin main
```

Anyone can now clone the bare repository and get a normal working copy:

```bash
git clone /path/to/project.git
```

The same works over SSH for a real server: `git clone user@server:/srv/git/project.git`.

### Step 3: Inspect a bare repository

You cannot edit files in a bare repository, but you can read its history by pointing Git at it:

```bash
git -C project.git log --oneline
git -C project.git rev-parse --is-bare-repository
```

```text
true
```

### Step 4: Mirror a repository (backup / migration)

```bash
git clone --mirror https://github.com/example/project.git
```

`--mirror` implies `--bare` and copies **all** refs exactly as they are — every branch and tag — and keeps them updated as a mirror on fetch. A plain `--bare` clone copies branches but maps them like a normal clone. Use `--mirror` for backups and for moving a repository between hosts; be careful with `git push --mirror`, which force-updates every ref on the destination.

## Commands

| Command | What it does |
|---|---|
| `git init --bare project.git` | Create an empty bare repository |
| `git clone --bare <repo> project.git` | Create a bare copy of an existing repository |
| `git clone --mirror <url>` | Mirror all refs exactly (backup/migration) |
| `git -C project.git log --oneline` | Read history inside a bare repository |
| `git -C project.git rev-parse --is-bare-repository` | Print `true` if bare |

## Common Mistakes

- **Trying to edit or commit inside a bare repository:** there is no working tree, so there is nothing to edit. Clone it, work in the clone, and push back.
- **Pushing to a non-bare repository's checked-out branch:** Git refuses by default (`receive.denyCurrentBranch`), because updating the branch would desynchronize the files on disk. This refusal is exactly why servers use bare repositories.
- **Forgetting the `.git` suffix convention:** not required, but `project.git` signals "bare" to everyone. Follow it.
- **Confusing `--bare` with `--mirror`:** `--bare` is for hosting; `--mirror` copies every ref verbatim for backup/migration, and `push --mirror` can overwrite refs on the destination. Use it deliberately.
- **Expecting `git status` to work there:** with no working tree, status is meaningless. Use `git log`, `git branch`, and `git show` to inspect instead.

## Exercise

1. Create a bare repository with `git init --bare practice.git` and list its contents.
2. In an existing practice repository, add it as `origin` and push `main`.
3. Clone `practice.git` into a new folder and confirm you get a normal working tree with your files.
4. Run `git -C practice.git log --oneline` and `git -C practice.git rev-parse --is-bare-repository`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-init](https://git-scm.com/docs/git-init)
- [Git documentation: git-clone](https://git-scm.com/docs/git-clone)

---

[Previous: Shallow Clone](69-shallow-clone.md) · [Index](README.md) · [Next: Rewriting History](71-rewriting-history.md)
