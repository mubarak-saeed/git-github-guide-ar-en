# Lesson 78: Bundling and Transferring a Repository — `git bundle`

[النسخة العربية](../../ar/git/78-bundling-and-transferring-a-repository.md)

## What it is

`git bundle` packs a repository — or part of its history — into a **single file**. That file acts like a remote: you can clone from it, fetch from it, and inspect it, with no server and no network. Send it by email, USB stick, or any file transfer, and the receiver gets real Git history, not just a snapshot of files.

```mermaid
flowchart LR
    A["Repository"] -->|"git bundle create<br/>repo.bundle --all"| B["repo.bundle<br/>(one file)"]
    B -->|"git clone repo.bundle"| C["New repository<br/>with full history"]
```

## Why you need it

- Transferring a repository where there is no network access to a Git server (offline machines, restricted environments).
- Sending history to someone as a single attachment.
- Archiving or backing up a repository, including all branches and tags, as one file.
- Incremental updates: bundle only the new commits since a known point and apply them elsewhere.

## Practical Example

### Creating and cloning from a full bundle

1. Bundle all branches and tags:

   ```bash
   git bundle create repo.bundle --all
   ```

2. Inspect and verify the bundle:

   ```bash
   git bundle list-heads repo.bundle
   git bundle verify repo.bundle
   ```

   `verify` checks that the bundle is valid and that you have any prerequisite commits it depends on. A full bundle records a complete history and needs nothing else.

3. Clone from it exactly as from a URL:

   ```bash
   git clone repo.bundle my-project
   cd my-project
   git log --oneline
   ```

   The clone's `origin` points at the bundle file. If the real remote is elsewhere, update it with `git remote set-url origin <url>`.

### Incremental bundles

To send only new work to someone who already has the repository up to a known commit:

```bash
git bundle create update.bundle <base-commit>..main
```

The receiver fetches from the bundle like from a remote:

```bash
git fetch update.bundle main:refs/remotes/bundle/main
git log --oneline bundle/main
```

Then they merge or fast-forward as usual. If the receiver does not have `<base-commit>`, `git bundle verify` fails and tells them which prerequisite is missing — the bundle cannot be applied without it.

## Commands

| Command | What it does |
|---|---|
| `git bundle create repo.bundle --all` | Bundle all branches and tags |
| `git bundle create update.bundle base..main` | Bundle only new commits since `base` |
| `git bundle list-heads repo.bundle` | List the refs inside a bundle |
| `git bundle verify repo.bundle` | Check validity and prerequisites |
| `git clone repo.bundle folder` | Clone from a bundle file |
| `git fetch repo.bundle main:refs/remotes/bundle/main` | Fetch from a bundle into an existing repo |

## Common Mistakes

- **Bundling only `HEAD` by accident:** `git bundle create repo.bundle HEAD` includes just the current commit's history, not other branches or tags. Use `--all` for a complete transfer.
- **Forgetting prerequisites in incremental bundles:** the receiver must already have the base commit. Agree on the base, or send a full bundle.
- **Treating a bundle as a file snapshot:** unlike `git archive` (next lesson), a bundle contains history — including anything sensitive ever committed. Protect bundle files of private repositories accordingly; never email one containing secrets.
- **Expecting the clone's remote to be the real server:** `origin` points at the bundle file path, which will not exist later. Reset it with `git remote set-url`.
- **Bundling uncommitted work:** bundles contain commits only. Commit (or stash and commit on a branch) anything you want to transfer.

## Exercise

1. In a practice repository with two branches and a tag, create a full bundle with `--all`.
2. Run `git bundle list-heads` and `git bundle verify` on it.
3. Clone from the bundle into a new folder and confirm branches, tag, and history arrived.
4. Back in the original, add a commit and create an incremental bundle from the previous tip. Fetch it into the clone and update its branch.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-bundle](https://git-scm.com/docs/git-bundle)
- [Pro Git: Bundling](https://git-scm.com/book/en/v2/Git-Tools-Bundling)

---

[Previous: Commit Notes — `git notes`](77-commit-notes.md) · [Index](README.md) · [Next: Archiving a Project Snapshot — `git archive`](79-archiving-a-project-snapshot.md)
