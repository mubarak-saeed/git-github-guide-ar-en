# Lesson 68: Partial Clone

[النسخة العربية](../../ar/git/68-partial-clone.md)

## What it is

A partial clone downloads only part of a repository's objects at clone time and fetches the rest **on demand**, when a command actually needs them. A filter decides what is left out — most commonly `blob:none`, which downloads all commits and directory trees but no file contents (blobs) until checkout needs them.

The remote you cloned from becomes a **promisor remote**: it promises to provide the missing objects later, whenever Git asks.

```mermaid
flowchart LR
    A["git clone --filter=blob:none"] --> B["Commits + trees<br/>downloaded now"]
    B --> C["File contents fetched<br/>on demand from promisor"]
```

Do not confuse the three "small clone" tools:

- **Sparse checkout** (previous lesson) filters the working tree.
- **Partial clone** filters which objects are downloaded.
- **Shallow clone** (next lesson) limits history depth.

They combine well: partial + sparse is the standard monorepo setup.

## Why you need it

- To clone a huge repository in seconds instead of downloading years of file contents.
- To work in a monorepo where you touch a small part: only the files you open are ever downloaded.
- To keep full history (unlike shallow clone) while still cloning fast.

## Practical Example

### Step 1: Clone with a filter

```bash
git clone --filter=blob:none https://github.com/example/monorepo.git
```

Git downloads the history and trees, then fetches just the blobs needed for the initial checkout. Browsing history (`git log`) works immediately; opening an old version of a file fetches that blob at that moment.

Other useful filters:

```bash
# No trees or blobs at all — the smallest clone; everything is fetched on demand
git clone --filter=tree:0 https://github.com/example/monorepo.git

# Skip blobs larger than 1 MB
git clone --filter=blob:limit=1m https://github.com/example/monorepo.git
```

### Step 2: Combine with sparse checkout

```bash
git clone --filter=blob:none --sparse https://github.com/example/monorepo.git
cd monorepo
git sparse-checkout set src
```

Only `src/` (plus root files) is checked out, and only those blobs are downloaded.

### Step 3: Inspect the promisor configuration

```bash
git config --get remote.origin.promisor
git config --get remote.origin.partialclonefilter
```

```text
true
blob:none
```

These settings tell Git where to fetch missing objects from, and which filter was used.

### Step 4: Know the server requirement

Partial clone needs a server that supports object filtering. GitHub and other major hosts do. A plain local clone does not: cloning from a local path or `file://` URL prints

```text
warning: filtering not recognized by server, ignoring
```

and silently performs a full clone — the promisor settings may still be recorded, but nothing was actually filtered. For a self-hosted server, filtering must be enabled explicitly (for example `uploadpack.allowFilter`).

## Commands

| Command | What it does |
|---|---|
| `git clone --filter=blob:none <url>` | Clone without file contents; fetch blobs on demand |
| `git clone --filter=tree:0 <url>` | Clone with commits only; fetch trees and blobs on demand |
| `git clone --filter=blob:limit=1m <url>` | Skip blobs larger than the limit |
| `git clone --filter=blob:none --sparse <url>` | Partial clone plus sparse checkout |
| `git config --get remote.origin.partialclonefilter` | Show the filter used for this clone |

## Common Mistakes

- **Trying it against a local path and seeing no effect:** local/`file://` clones warn `filtering not recognized by server, ignoring` and download everything. Test partial clone against a host that supports it.
- **Working offline and hitting missing objects:** commands that need unfetched blobs (checking out an old commit, `git blame` on untouched files) require network access to the promisor remote.
- **Deleting or renaming the promisor remote:** without it, Git cannot fetch the missing objects. Keep `origin` reachable.
- **Confusing partial with shallow:** partial clone keeps the full commit history; it is objects that are missing, not commits. If you only need recent history, shallow clone is the simpler tool.
- **Running `git fsck` and panicking at missing objects:** in a partial clone, missing promisor objects are expected, not corruption.

## Exercise

1. Pick a large public repository on a host that supports partial clone and clone it with `--filter=blob:none`. Compare the clone time and `.git` size with a normal clone.
2. Run `git config --get remote.origin.promisor` and `git config --get remote.origin.partialclonefilter` in the partial clone.
3. Check out an older commit and observe Git fetching the needed blobs.
4. Clone a small local repository with `--filter=blob:none` via a `file://` URL and note the `filtering not recognized by server` warning.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: partial-clone](https://git-scm.com/docs/partial-clone)
- [Git documentation: git-clone](https://git-scm.com/docs/git-clone)

---

[Previous: Sparse Checkout](67-sparse-checkout.md) · [Index](README.md) · [Next: Shallow Clone](69-shallow-clone.md)
