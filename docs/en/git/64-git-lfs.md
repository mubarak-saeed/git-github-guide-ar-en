# Lesson 64: Git LFS

[النسخة العربية](../../ar/git/64-git-lfs.md)

## What it is

Git LFS (Large File Storage) is an extension to Git for versioning large files — images, videos, audio, design files, datasets, and binaries. Instead of storing the large file itself inside the Git repository, Git stores a small **pointer file** (a few lines of text), and the real content is uploaded to an LFS server and downloaded on demand.

Git LFS is a separate program (`git-lfs`) that you install alongside Git; it is not built into Git itself.

```mermaid
flowchart LR
    A["Large file<br/>video.mp4 (500 MB)"] --> B["Git repository stores<br/>a small pointer file"]
    A --> C["LFS server stores<br/>the real content"]
    B --> D["git push / git clone"]
    C --> D
```

## Why you need it

- Git is designed for text. Committing a 500 MB video makes every clone download that video forever, even after you delete it from the latest commit.
- With LFS, clones stay fast: you download the large files only for the commit you actually check out.
- Designers and media teams can version PSD, Figma exports, audio, and video in the same repository as the code.

## Practical Example

### Step 1: Install Git LFS

Download it from [git-lfs.com](https://git-lfs.com/) or install it with your package manager, then enable it once for your user account:

```bash
git lfs install
git lfs version
```

`git lfs install` sets up the Git hooks and filters that LFS needs. Run it once per machine.

### Step 2: Tell LFS which files to track

Inside your repository, track a file pattern. Quote the pattern so your shell does not expand it:

```bash
git lfs track "*.psd"
git lfs track "*.mp4"
```

Each command adds a line to `.gitattributes`, for example:

```text
*.psd filter=lfs diff=lfs merge=lfs -text
```

Commit `.gitattributes` — it is how your teammates' Git knows those files belong to LFS:

```bash
git add .gitattributes
git commit -m "chore: track design and video files with Git LFS"
```

### Step 3: Add and commit a large file as usual

```bash
git add assets/intro.mp4
git commit -m "feat: add intro video"
git push
```

On `git push`, the real video is uploaded to the LFS server, while the commit itself contains only the pointer file, which looks like this:

```text
version https://git-lfs.github.com/spec/v1
oid sha256:4d7a21466428fa89f9934b13d79b8245227d259c36c9c239743c5b18c41b8f9e1
size 524288000
```

### Step 4: Clone and work with LFS files

A normal clone downloads the LFS files for the checked-out commit automatically, as long as Git LFS is installed:

```bash
git clone https://github.com/example/project.git
git lfs ls-files
```

`git lfs ls-files` lists the files managed by LFS in the current commit. If LFS files were not downloaded (for example after `GIT_LFS_SKIP_SMUDGE=1 git clone ...`, a fast clone that skips them), fetch them with:

```bash
git lfs pull
```

### Step 5: Free local disk space (optional)

Old LFS objects accumulate in `.git/lfs`. Remove objects that are no longer needed locally (they remain on the server):

```bash
git lfs prune
```

## Commands

| Command | What it does |
|---|---|
| `git lfs install` | Enable LFS for your user account (once per machine) |
| `git lfs track "*.psd"` | Track a pattern with LFS (writes to `.gitattributes`) |
| `git lfs ls-files` | List LFS-managed files in the current commit |
| `git lfs pull` | Download the LFS files for the current commit |
| `git lfs fetch` | Download LFS objects without checking them out |
| `git lfs prune` | Delete unneeded local LFS objects |
| `git lfs migrate import --include="*.mp4"` | Move already-committed large files into LFS (rewrites history) |

## Common Mistakes

- **Tracking after committing:** `git lfs track` only affects files committed afterwards. A large file already in history stays in history; moving it requires `git lfs migrate import`, which rewrites history and must be coordinated with the whole team.
- **Forgetting to commit `.gitattributes`:** without it, teammates commit the same file types as normal Git files.
- **Cloning without Git LFS installed:** you get pointer files instead of real content — a tiny text file where your video should be. Install LFS, then run `git lfs pull`.
- **Assuming every host supports LFS:** the remote must support Git LFS, and hosts such as GitHub apply storage and bandwidth quotas. Check your plan before pushing gigabytes.
- **Unquoted patterns:** `git lfs track *.psd` lets the shell expand the pattern to matching files in the current folder. Always quote: `"*.psd"`.
- **Tracking text files:** LFS is for large binaries. Source code belongs in normal Git, where diffs and merges work properly.

## Exercise

1. Install Git LFS and run `git lfs install`, then confirm with `git lfs version`.
2. In a practice repository, run `git lfs track "*.bin"`, inspect `.gitattributes`, and commit it.
3. Create a file `sample.bin`, add and commit it, then run `git lfs ls-files` and `git show HEAD:sample.bin` to see the pointer file stored in the commit.
4. Clone the practice repository into a second folder and confirm `sample.bin` arrives with its real content.

## Official References

This lesson follows the official Git and Git LFS documentation:

- [Git LFS official site](https://git-lfs.com/)
- [Git documentation: gitattributes](https://git-scm.com/docs/gitattributes)

---

[Previous: Credential Helpers](63-credential-helpers.md) · [Index](README.md) · [Next: Submodules](65-submodules.md)
