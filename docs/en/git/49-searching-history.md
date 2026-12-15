# Lesson 49: Searching History — `git log -S` and `git log -G`

[النسخة العربية](../../ar/git/49-searching-history.md)

## What it is

`git grep` (previous lesson) searches file contents at one point in time. `git log -S` and `git log -G` search *across history*: they list the commits where a word or pattern appeared, disappeared, or changed. This technique is called the "pickaxe".

The two options differ in what counts as a match:

- `-S 'word'` (pickaxe): commits where the **number of occurrences** of the word changed — it was added or removed.
- `-G 'pattern'`: commits whose diff has an added or removed line **matching the regex**, even if the total count stayed the same.

```mermaid
flowchart LR
    A["Commit 1<br/>login feature"] --> B["Commit 2<br/>signin feature"]
    B --> C["Commit 3<br/>TODO wording clarified"]
    A -. "git log -S 'login'<br/>count changed" .-> B
    B -. "git log -G 'TODO'<br/>line changed, count same" .-> C
```

## Why you need it

- To find the commit that introduced a function, a setting, or a bug.
- To find when a word was removed or renamed, and in which commit.
- To answer "when did this line start saying that?" without reading the whole log.

## Practical Example

Assume the history contains: `feat: add app and guide` (with a `login feature` line), then `refactor: rename login to signin`, then `docs: clarify TODO wording` (which rewords a `TODO` line without adding or removing one).

1. Find where `login` appeared or disappeared:

   ```bash
   git log --oneline -S 'login'
   ```

   ```text
   f718860 refactor: rename login to signin
   1aa91f9 feat: add app and guide
   ```

   The first commit added `login`; the second removed it. Both changed the count, so both are listed, newest first.

2. Find where `signin` was introduced:

   ```bash
   git log --oneline -S 'signin'
   ```

   ```text
   f718860 refactor: rename login to signin
   ```

3. Use `-G` with a regex to catch either word in a changed line:

   ```bash
   git log --oneline -G 'login|signin'
   ```

   ```text
   f718860 refactor: rename login to signin
   1aa91f9 feat: add app and guide
   ```

4. See the difference between `-S` and `-G`. The `TODO` wording commit changed a `TODO` line but kept the count at two:

   ```bash
   git log --oneline -S 'TODO'
   git log --oneline -G 'TODO'
   ```

   ```text
   f718860 refactor: rename login to signin
   1aa91f9 feat: add app and guide
   3a63a77 docs: clarify TODO wording
   f718860 refactor: rename login to signin
   1aa91f9 feat: add app and guide
   ```

   `-S` misses the wording commit because the count did not change; `-G` includes it because a changed line matches.

5. Add `-p` to see the actual diff of each matching commit:

   ```bash
   git log -S 'login' -p --oneline
   ```

6. Limit the search to one file, or search all branches:

   ```bash
   git log --oneline -S 'login' -- src/app.txt
   git log --oneline --all -S 'feature line'
   ```

7. Do not confuse this with searching commit *messages*, which is `--grep`:

   ```bash
   git log --oneline --grep='rename'
   ```

## Commands

| Command | What it does |
|---|---|
| `git log --oneline -S 'login'` | Commits where the count of `login` changed |
| `git log --oneline -G 'login\|signin'` | Commits whose diff lines match the regex |
| `git log -S 'login' -p` | Matching commits with their diffs |
| `git log --oneline -S 'login' -- src/app.txt` | Pickaxe search in one file only |
| `git log --oneline --all -S 'word'` | Search across all branches |
| `git log --oneline --grep='rename'` | Search commit messages, not contents |
| `git log --oneline -S 'word' -n 5` | Only the 5 newest matches |

## Common Mistakes

- **Expecting `-S` to find every commit that touched the word:** if a commit only rewords a line containing the word, the count stays the same and `-S` skips it. Use `-G` for that.
- **Forgetting `-S` takes a plain string by default:** `-S 'login|signin'` searches for that literal text. For a regex with `-S`, add `--pickaxe-regex`; or use `-G`, which is always a regex.
- **Searching only the current branch:** by default `git log` walks from `HEAD`. Add `--all` if the change might be on another branch.
- **Confusing `--grep` with the pickaxe:** `--grep` matches commit messages; `-S`/`-G` match file contents.
- **Reading the list backwards:** results are newest first, so the *last* line is usually the commit that first introduced the word.

## Exercise

1. Pick a word that exists in your project and run `git log --oneline -S 'word'` to find where it was introduced.
2. Reword a line containing that word without adding or removing it, commit, and compare `-S` and `-G` results.
3. Run the same search with `-p` and read the diff of the introducing commit.
4. Search commit messages with `--grep` and note how the results differ from the pickaxe.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-log](https://git-scm.com/docs/git-log)
- [Pro Git: Searching](https://git-scm.com/book/en/v2/Git-Tools-Searching)

---

[Previous: Searching Code — `git grep`](48-searching-code.md) · [Index](README.md) · [Next: History of a Specific File](50-history-of-a-specific-file.md)
