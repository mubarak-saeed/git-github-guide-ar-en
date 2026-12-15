# Lesson 31: Finding the commit that introduced a bug — `git bisect`

[النسخة العربية](../../ar/git/31-finding-the-commit-that-introduced-a-bug.md)

## What it is

`git bisect` finds **which commit introduced a bug** using binary search. You tell Git one commit where things worked (**good**) and one where they are broken (**bad**). Git checks out the commit in the middle; you test it and answer `good` or `bad`; Git halves the range each time until exactly one commit remains: the first bad one.

With 1,000 commits between good and bad, bisect needs only about 10 tests — not 1,000.

```mermaid
flowchart LR
    A["good ✓ ............ bad ✗"] --> B["Test the middle commit"]
    B -->|"good"| C["Bug is in the second half"]
    B -->|"bad"| D["Bug is in the first half"]
    C --> B
    D --> B
    B --> E["First bad commit found"]
```

## Why you need it

- A bug appeared "sometime in the last few weeks" and reading every commit by hand would take hours.
- The commit that broke things is not obvious from its message — bisect gives you the exact commit to inspect with `git show`.
- With an automated test, bisect can run completely unattended and pinpoint the culprit while you do something else.

## Practical Example

1. Make sure your working directory is clean (commit or stash your work first — bisect will check out other commits), then start:

   ```bash
   git bisect start
   git bisect bad HEAD
   git bisect good <old-commit-hash>
   ```

   Here `HEAD` (the current commit) is broken, and `<old-commit-hash>` is a commit you know worked — for example, last week's release. Git checks out a commit in the middle and tells you how many steps remain.

2. Test the checked-out code — run the app, run the failing test, whatever reveals the bug — then answer:

   ```bash
   git bisect good
   ```

   or, if the bug is present:

   ```bash
   git bisect bad
   ```

   Git checks out the next middle commit. Repeat until Git announces:

   ```text
   <hash> is the first bad commit
   ```

3. Inspect the culprit and return to your branch:

   ```bash
   git show <hash>
   git bisect reset
   ```

   `git bisect reset` is essential: it checks your original branch back out and ends the session.

4. **Automate it** when you have a test script that exits with code `0` when things work and non-zero when they are broken:

   ```bash
   git bisect start
   git bisect bad HEAD
   git bisect good <old-commit-hash>
   git bisect run ./test.sh
   git bisect reset
   ```

   Git runs the script at each step and reports the first bad commit by itself.

5. If a particular commit cannot be tested (it does not build, for example), skip it:

   ```bash
   git bisect skip
   ```

> **Note:** Bisect assumes the bug was introduced once and stayed. If the behavior flip-flops between commits, or your test is unreliable, the result can point at the wrong commit. Make the test as small and deterministic as possible.

## Commands

| Command | What it does |
|---|---|
| `git bisect start` | Begin a bisect session |
| `git bisect bad HEAD` | Mark the current commit as broken |
| `git bisect good <commit-hash>` | Mark a known-working commit |
| `git bisect good` / `git bisect bad` | Answer for the commit Git just checked out |
| `git bisect run ./test.sh` | Automate: run a test script at each step |
| `git bisect skip` | Skip a commit that cannot be tested |
| `git bisect log` | Show the answers given so far in this session |
| `git bisect reset` | End the session and return to your branch |
| `git show <commit-hash>` | Inspect the first bad commit once found |

## Common Mistakes

- **Starting with uncommitted changes:** bisect checks out other commits and can conflict with or carry your edits. Commit or stash everything first.
- **Marking the wrong endpoints:** the "good" commit must truly work and the "bad" one must truly be broken. Verify both before starting, or the search range is meaningless.
- **Forgetting `git bisect reset`:** you will be left on a detached HEAD in the middle of history, and new commits made there are easy to lose. Always reset when done — even if you abandon the search midway.
- **An unreliable test:** if the test sometimes passes on broken code (or fails on good code), bisect converges on the wrong commit. Test one clear symptom.
- **Editing code during the session:** fixes made mid-bisect pollute the test. Find the culprit first, reset, then fix on your branch.

## Exercise

1. In a practice repository, commit a file `app.txt` containing the word `good`.
2. Make four harmless commits (edit another file), then commit a change that replaces `good` with `bad` in `app.txt`, and one more harmless commit after it.
3. Run `git bisect start`, mark `HEAD` as bad and the first commit as good.
4. At each step, check `app.txt` and answer `git bisect good` or `git bisect bad` until Git names the first bad commit. Is it the one you expected?
5. Finish with `git bisect reset`, then repeat the search automatically with a script that runs `grep -q good app.txt` via `git bisect run`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-bisect](https://git-scm.com/docs/git-bisect)
- [Pro Git: Debugging with Git](https://git-scm.com/book/en/v2/Git-Tools-Debugging-with-Git)

---

[Previous: Cleaning untracked files — `git clean`](30-cleaning-untracked-files.md) · [Index](README.md) · [Next: Seeing who last changed each line — `git blame`](32-seeing-who-last-changed-each-line.md)
