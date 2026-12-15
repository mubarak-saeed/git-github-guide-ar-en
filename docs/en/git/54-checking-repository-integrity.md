# Lesson 54: Checking Repository Integrity — `git fsck`

[النسخة العربية](../../ar/git/54-checking-repository-integrity.md)

## What it is

`git fsck` (file system check) verifies the internal object database of a repository: it checks that every object — commit, tree, blob, and tag — is intact, correctly hashed, and connected to the objects it references. It also reports objects that exist but are not reachable from any branch or tag.

It is a diagnostic, read-only command: it reports problems, it does not fix or delete anything.

```mermaid
flowchart LR
    A["git fsck"] --> B["Healthy:<br/>no output, exit code 0"]
    A --> C["dangling blob/commit<br/>exists but unreachable<br/>(usually harmless)"]
    A --> D["error: corrupt / missing<br/>real damage to investigate"]
```

## Why you need it

- To confirm a repository is healthy after a crash, a disk problem, or a suspicious copy.
- To find "lost" commits — for example after a hard reset — that still exist as dangling objects.
- To check a repository before archiving, backing up, or handing it over.

## Practical Example

1. Check a healthy repository:

   ```bash
   git fsck
   echo $?
   ```

   ```text
   0
   ```

   No output and exit code 0 means every object is intact and reachable. Silence is the good result here.

2. Create an unreachable object on purpose to see a dangling report. Writing content directly into the object database without referencing it does exactly that:

   ```bash
   echo 'orphan content' | git hash-object -w --stdin
   git fsck
   ```

   ```text
   a571dc0230e0b4bf40987c4f990fcd42781f699b
   dangling blob a571dc0230e0b4bf40987c4f990fcd42781f699b
   ```

   A *dangling* object is intact but not reachable from any branch, tag, or the index. Dangling objects are normal leftovers of everyday work — amended commits, resets, and dropped stashes all create them — and are not corruption.

3. Hide the dangling reports when you only care about real errors:

   ```bash
   git fsck --no-dangling
   ```

   With the dangling blob above still present, this prints nothing and exits with code 0.

4. List every unreachable object, not only dangling ones:

   ```bash
   git fsck --unreachable
   ```

   ```text
   unreachable blob a571dc0230e0b4bf40987c4f990fcd42781f699b
   ```

   Every dangling object is unreachable, but unreachable objects can also be reachable *from* another unreachable object, so this list can be longer.

5. A commit removed by a hard reset is a common dangling case. It stays reachable through the reflog at first, so `git fsck` does not report it until the reflog entry expires:

   ```bash
   git reset --hard HEAD~1
   git fsck
   ```

   After the reflog expires, the lost commit appears:

   ```text
   dangling commit 455d3d278930c82f2ef1305d1aaab3bde0e6ff7c
   ```

   You can inspect such a commit with `git show <hash>` and rescue it by creating a branch on it, as in the reflog lesson.

6. Write the dangling objects into `.git/lost-found/` for inspection:

   ```bash
   git fsck --lost-found
   ls .git/lost-found/commit/ .git/lost-found/other/
   ```

   ```text
   .git/lost-found/commit/:
   455d3d278930c82f2ef1305d1aaab3bde0e6ff7c

   .git/lost-found/other/:
   a571dc0230e0b4bf40987c4f990fcd42781f699b
   ```

7. For a stricter check of packed objects as well:

   ```bash
   git fsck --full
   ```

## Commands

| Command | What it does |
|---|---|
| `git fsck` | Verify the object database; silence means healthy |
| `git fsck --full` | Also check objects inside pack files |
| `git fsck --no-dangling` | Hide dangling reports, show only real problems |
| `git fsck --unreachable` | List all unreachable objects |
| `git fsck --lost-found` | Write dangling objects to `.git/lost-found/` |
| `git fsck --connectivity-only` | Check connectivity only, skip content checks |
| `git show <hash>` | Inspect a dangling commit found by `fsck` |
| `git count-objects -v` | Count objects and packs in the repository |

## Common Mistakes

- **Treating "dangling" as corruption:** dangling blobs and commits are a normal by-product of amending, resetting, and rebasing. They are intact objects that nothing points to, and Git eventually prunes them during garbage collection.
- **Expecting output from a healthy repository:** `git fsck` prints nothing when everything is fine. Check the exit code with `echo $?` if you want explicit confirmation.
- **Expecting `fsck` to repair damage:** it only reports. Real corruption (messages containing `error:`, `corrupt`, or `missing`) usually means restoring from a clone or backup.
- **Looking for a just-reset commit with `fsck` first:** while the reflog still references it, it is reachable and will not be reported as dangling. Use `git reflog` to recover recent work; `fsck` is for older losses.
- **Running it in the wrong folder:** like other Git commands, it needs to run inside a repository, or it fails with `not a git repository`.

## Exercise

1. Run `git fsck` in your repository and confirm the result (silence and exit code 0, or a list of dangling objects).
2. Create a dangling blob with `echo 'test' | git hash-object -w --stdin`, then find it with `git fsck`.
3. Run `git fsck --no-dangling` and `git fsck --unreachable` and compare the outputs.
4. If a dangling commit is reported, inspect it with `git show <hash>` without changing your branches.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-fsck](https://git-scm.com/docs/git-fsck)
- [Git documentation: git-hash-object](https://git-scm.com/docs/git-hash-object)
- [Pro Git: Maintenance and Data Recovery](https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery)

---

[Previous: Change Statistics — `git diff --stat`](53-change-statistics.md) · [Index](README.md) · [Next: File Attributes — `.gitattributes`](55-file-attributes.md)
