# Lesson 80: Repository Maintenance — `git gc` and `git prune`

[النسخة العربية](../../ar/git/80-repository-maintenance.md)

## What it is

As you work, Git accumulates loose objects, unreachable commits (from amends, rebases, and resets), and stale references. **Garbage collection** — `git gc` — cleans this up: it packs objects efficiently, prunes unreachable objects that are old enough, and tidies refs. `git prune` is the part that deletes unreachable loose objects.

Git also runs a lightweight `git gc --auto` by itself after operations like `commit`, `merge`, and `rebase` when thresholds are exceeded, so most repositories stay healthy without manual intervention.

```mermaid
flowchart LR
    A["Loose + unreachable<br/>objects"] -->|"git gc"| B["Packed objects<br/>+ pruned garbage"]
    C["git count-objects -v"] -.->|"inspect"| A
```

## Why you need it

- To reclaim disk space in a repository that has grown large.
- To speed up operations in a repository with many loose objects.
- To permanently remove unreachable objects — for example, after purging sensitive data from history (Lesson 75), so the old objects do not linger locally.
- To verify repository health with `git fsck` (Lesson 54).

## Practical Example

1. Inspect the current state:

   ```bash
   git count-objects -v
   ```

   Key fields: `count` (loose objects), `in-pack` (packed objects), `packs` (number of pack files), and `size-pack` (their total size in KiB).

2. Preview what pruning would delete, without deleting anything:

   ```bash
   git prune --dry-run --expire=now
   ```

   This lists unreachable objects. By default, `git prune` and `git gc` only remove unreachable objects older than two weeks — a safety window that keeps reflog recovery possible.

3. Run garbage collection:

   ```bash
   git gc
   ```

   Afterwards, `git count-objects -v` typically shows `count: 0` and the objects moved into a single pack.

4. To remove unreachable objects immediately, ignoring the two-week grace period:

   ```bash
   git gc --prune=now
   ```

   Combine this with reflog expiry only when you are certain nothing needs recovery — for example, after a secret purge:

   ```bash
   git reflog expire --expire=now --all
   git gc --prune=now
   ```

5. For ongoing, scheduled maintenance, Git provides `git maintenance`:

   ```bash
   git maintenance start    # register hourly/daily/weekly background tasks
   git maintenance run      # run maintenance tasks once, now
   git maintenance stop     # unregister the schedule
   ```

   `git maintenance start` sets up operating-system scheduling (cron, launchd, or Task Scheduler) for tasks such as `gc`, `commit-graph`, and `prefetch`. It is most useful for large repositories you work in daily.

## Commands

| Command | What it does |
|---|---|
| `git count-objects -v` | Show loose/packed object statistics |
| `git gc` | Pack objects and prune old unreachable ones |
| `git gc --prune=now` | Prune unreachable objects immediately |
| `git prune --dry-run --expire=now` | Preview what pruning would delete |
| `git reflog expire --expire=now --all` | Drop reflog protection for old positions |
| `git fsck` | Check repository integrity |
| `git maintenance start` / `run` / `stop` | Manage scheduled background maintenance |

## Common Mistakes

- **Running `git gc --prune=now` casually:** it destroys your safety net. Commits you could have recovered via the reflog (Lesson 29) become unrecoverable once pruned. Keep the default grace period unless you have a specific reason.
- **Expecting `gc` to shrink a repository with a huge committed file:** if the file is reachable from history, packing keeps it. Removing it requires rewriting history (Lesson 75).
- **Using `--aggressive` routinely:** `git gc --aggressive` spends much more CPU for usually tiny gains. It is a rare, one-off optimization, not a habit.
- **Thinking maintenance fixes corruption:** `gc` does not repair a damaged repository. Use `git fsck` to diagnose, and restore from a clone or backup if objects are truly missing.
- **Pruning to hide a secret only locally:** pruning your clone does nothing to the remote or other clones. Rotate the secret and rewrite shared history properly (Lesson 75).

## Exercise

1. In a practice repository, run `git count-objects -v` and note the numbers.
2. Create a commit, then abandon it with `git reset --hard HEAD~1`. Find the unreachable object with `git fsck --unreachable` and preview it with `git prune --dry-run --expire=now`.
3. Recover the commit from the reflog instead of pruning it — then repeat the abandonment and this time run `git reflog expire --expire=now --all` and `git gc --prune=now`. Confirm it is gone.
4. Run `git count-objects -v` again and compare with step 1.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-gc](https://git-scm.com/docs/git-gc)
- [Git documentation: git-prune](https://git-scm.com/docs/git-prune)
- [Git documentation: git-maintenance](https://git-scm.com/docs/git-maintenance)
- [Pro Git: Maintenance and Data Recovery](https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery)

---

[Previous: Archiving a Project Snapshot — `git archive`](79-archiving-a-project-snapshot.md) · [Index](README.md) · [Next: Git Flow](81-git-flow.md)
