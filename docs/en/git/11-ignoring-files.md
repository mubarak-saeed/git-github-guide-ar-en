# Lesson 11: Ignoring Files — `.gitignore`

[النسخة العربية](../../ar/git/11-ignoring-files.md)

## What it is

`.gitignore` is a text file you place at the repository root, listing patterns for files and folders you do not want Git to track. Any untracked file matching a pattern in it will not appear in `git status` and will not enter commits.

```mermaid
flowchart TD
    A["A new file in the project"] --> B{"Is it already tracked?"}
    B -->|"Yes"| C[".gitignore has no effect on it"]
    B -->|"No"| D{"Does it match a pattern in .gitignore?"}
    D -->|"Yes"| E["It becomes ignored and does not appear in git status"]
    D -->|"No"| F["It appears as an untracked file"]
```

## Why you need it

- **Secrets:** a `.env` file holds passwords and API keys, and must never enter the history.
- **Automatically generated files:** such as `node_modules/` and build folders like `dist/` and `build/` — they are large and can be regenerated.
- **Personal and temporary files:** log files like `*.log`, editor settings, and operating system files.

The golden rule: track code and source; ignore what is generated from it or what is secret.

## Practical Example

1. Create a `.gitignore` file at the repository root (note the dot at the start of the name, and no extension).
2. Write the patterns in it, one pattern per line:

   ```gitignore
   # Secrets
   .env

   # Dependencies and build output
   node_modules/
   dist/
   build/

   # Log files
   *.log
   !important.log
   ```

   Lines starting with `#` are explanatory comments only.

3. Verify that ignoring works: create a test file, then show the status:

   ```bash
   git status
   ```

   Neither `debug.log` nor `.env` will appear in the list, while `important.log` will, because the `!important.log` line exempts it from being ignored.

4. To find out exactly why a given file is ignored:

   ```bash
   git check-ignore -v debug.log
   ```

   It prints the responsible line from `.gitignore`, such as:

   ```text
   .gitignore:10:*.log	debug.log
   ```

5. Commit the `.gitignore` file itself, so everyone working on the project benefits from it:

   ```bash
   git add .gitignore
   git commit -m "chore: add gitignore"
   ```

## Ready-Made Patterns

| Pattern | Meaning |
|---|---|
| `.env` | A file with this name in any folder |
| `*.log` | Every file ending in `.log` |
| `node_modules/` | A folder with this name and everything inside it |
| `/dist/` | The `dist` folder at the repository root only |
| `docs/*.tmp` | `.tmp` files directly inside `docs` |
| `**/temp/` | A `temp` folder at any level |
| `!important.log` | An exception: do not ignore this file |
| `# comment` | An explanatory line with no effect |

## Commands

```bash
# Check which files Git sees (ignored files do not appear)
git status

# Find out why a file is ignored, and which line is responsible
git check-ignore -v debug.log

# List ignored files in the current folder
git status --ignored

# Commit the .gitignore file itself
git add .gitignore
git commit -m "chore: add gitignore"
```

## Common Mistakes

- **The file is already tracked:** if `.env` entered an earlier commit, adding it to `.gitignore` does not stop tracking it. The fix is in the next lesson: `git rm --cached .env`, then commit, while adding the pattern to `.gitignore`.
- **The secret already entered the history:** stopping tracking does not erase old copies from previous commits. Change the password or key immediately and treat it as exposed.
- **Ignoring a folder, then exempting a file inside it:** a pattern like `logs/` with `!logs/keep.txt` does not work, because Git does not enter an ignored folder at all. Ignore the contents instead: `logs/*`, then `!logs/keep.txt`.
- **Placing `.gitignore` in an inner folder:** its patterns then apply only to that folder and below. The usual place is the repository root.
- **Forgetting to commit `.gitignore`:** without a commit it will not reach your teammates, and everyone returns to the extra-files problem.
- **Extra spaces at the end of a line:** they may count as part of the pattern, so it matches nothing. Always verify with `git check-ignore -v`.

## Exercise

1. In a practice project, create a `.gitignore` that ignores `.env`, `*.log`, and a `temp/` folder.
2. Actually create the three files, then run `git status` and confirm they do not appear.
3. Add the exception `!important.log`, create that file, and confirm it now appears.
4. Check why a file is ignored with `git check-ignore -v`, then commit the `.gitignore` file.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: gitignore](https://git-scm.com/docs/gitignore)
- [GitHub Docs: Ignoring files](https://docs.github.com/en/get-started/git-basics/ignoring-files)

---

[Previous: Viewing a Commit or File — `git show`](10-viewing-a-commit-or-file.md) · [Index](README.md) · [Next: Removing and Moving Files — `git rm` and `git mv`](12-removing-and-moving-files.md)
