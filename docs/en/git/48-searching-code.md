# Lesson 48: Searching Code — `git grep`

[النسخة العربية](../../ar/git/48-searching-code.md)

## What it is

`git grep` searches for a word or pattern inside the files Git tracks. By default it searches the tracked files in your working tree, so it only sees files Git knows about — untracked files are skipped unless you ask for them.

It can also search inside an old commit, which makes it different from searching the folder with an editor: you can ask "where was `login` used two commits ago?" without checking anything out.

```mermaid
flowchart LR
    A["git grep -n 'TODO'<br/>tracked files now"] --> B["src/app.txt:3:TODO: add tests"]
    C["git grep -n 'login' HEAD~2<br/>files in an old commit"] --> D["HEAD~2:src/app.txt:2:login feature"]
```

## Why you need it

- To find every place a function, variable, or word is used before renaming or deleting it.
- To collect all `TODO` notes left in the project.
- To check whether a word still exists in an old version of the code.
- To search only tracked files, ignoring build output and other untracked noise.

## Practical Example

Assume `src/app.txt` contains a `signin feature` line and two `TODO` lines, as in the earlier lessons.

1. Search for a word, with line numbers:

   ```bash
   git grep -n 'TODO'
   ```

   ```text
   src/app.txt:3:TODO: add tests
   src/app.txt:4:TODO: add docs
   ```

   Each result is `file:line:matching text`. Without `-n`, Git prints only the file and the matching line.

2. Ignore letter case with `-i`:

   ```bash
   git grep -n -i 'SIGNIN'
   ```

   ```text
   src/app.txt:2:signin feature
   ```

3. List only the names of files that match, or count the matches per file:

   ```bash
   git grep -l 'TODO'
   git grep -c 'TODO'
   ```

   ```text
   src/app.txt
   src/app.txt:2
   ```

4. Search inside an old commit by naming it after the pattern:

   ```bash
   git grep -n 'login' HEAD~2
   ```

   ```text
   HEAD~2:src/app.txt:2:login feature
   ```

   The results are prefixed with the commit you searched. Your current files do not change.

5. Limit the search to one folder with a pathspec after `--`:

   ```bash
   git grep -n 'TODO' -- src/
   ```

6. Search for either of two words with repeated `-e`:

   ```bash
   git grep -n -e 'hello' -e 'Manual'
   ```

   ```text
   docs/manual.md:1:# Manual
   src/app.txt:1:hello world
   ```

7. Untracked files are not searched by default. If `notes.txt` is untracked and contains the word `untracked`, this finds nothing and exits with code 1:

   ```bash
   git grep -n 'untracked'
   ```

   Add `--untracked` to include them:

   ```bash
   git grep -n --untracked 'untracked'
   ```

   ```text
   notes.txt:1:untracked TODO here
   ```

## Commands

| Command | What it does |
|---|---|
| `git grep -n 'TODO'` | Search tracked files, showing line numbers |
| `git grep -n -i 'signin'` | Search ignoring letter case |
| `git grep -l 'TODO'` | Names of matching files only |
| `git grep -c 'TODO'` | Number of matching lines per file |
| `git grep -n -w 'TODO'` | Match whole words only |
| `git grep -n -F 'TODO:'` | Treat the pattern as plain text, not a regex |
| `git grep -n 'login' HEAD~2` | Search the files of an old commit |
| `git grep -n 'TODO' -- src/` | Search only inside `src/` |
| `git grep -n -e 'hello' -e 'Manual'` | Match either pattern |
| `git grep -n --untracked 'word'` | Also search untracked files |
| `git grep --cached -n 'TODO'` | Search the staged (index) versions |
| `git grep -q 'TODO'` | Print nothing; exit code 0 means "found" |

## Common Mistakes

- **Expecting untracked files to be searched:** by default they are not. Use `--untracked`, or stage the file first.
- **Forgetting that the pattern is a regex:** characters like `.` and `*` have special meanings. Use `-F` for a literal string, for example when searching for `app.txt`.
- **Putting options after the pattern:** `git grep 'TODO' --cached` fails with `option '--cached' must come before non-option arguments`. Options go before the pattern; paths go after `--`.
- **Confusing "no match" with an error:** when nothing matches, `git grep` prints nothing and exits with code 1. That is a normal result, not a failure.
- **Searching history with `git grep`:** it searches file contents at one point in time. To find *which commit* introduced or removed a word, use `git log -S`, the next lesson.

## Exercise

1. In any repository, search for a word you know exists with `git grep -n 'word'`.
2. Repeat with `-l` and `-c`, and compare what each form tells you.
3. Create an untracked file containing a unique word, confirm `git grep` does not find it, then find it with `--untracked`.
4. Search for a word in an old commit with `git grep -n 'word' HEAD~1` and note the prefix in the results.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-grep](https://git-scm.com/docs/git-grep)
- [Pro Git: Searching](https://git-scm.com/book/en/v2/Git-Tools-Searching)

---

[Previous: Describing a Commit Relative to a Tag — `git describe`](47-describing-a-commit-relative-to-a-tag.md) · [Index](README.md) · [Next: Searching History — `git log -S` and `git log -G`](49-searching-history.md)
