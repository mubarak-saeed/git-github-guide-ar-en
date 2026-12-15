# Lesson 55: File Attributes — `.gitattributes`

[النسخة العربية](../../ar/git/55-file-attributes.md)

## What it is

`.gitattributes` is a text file you place in the repository (usually at its root) that tells Git how to treat specific paths: whether a file is text or binary, which line endings it should have, how to diff or merge it, and whether it should be included in exported archives.

Each line has the same shape: a path pattern, then one or more attributes.

```text
pattern    attribute1 attribute2=value -attribute3
```

```mermaid
flowchart LR
    A["A file path"] --> B{"Does it match a pattern<br/>in .gitattributes?"}
    B -->|"Yes"| C["Git applies the listed attributes:<br/>text, binary, eol, diff, merge..."]
    B -->|"No"| D["Git falls back to its<br/>automatic detection and config"]
```

Unlike your personal `git config`, `.gitattributes` is committed with the project, so the whole team gets the same rules on every machine.

## Why you need it

- **Consistent line endings:** force LF for scripts and CRLF for Windows batch files, whatever each developer's settings are (the next lesson goes deeper).
- **Correct binary handling:** stop Git from trying to diff or convert images and other binary files.
- **Cleaner exports:** keep build folders and test data out of release archives made with `git archive`.
- **Better diffs:** tell Git which driver to use for special formats, or mark generated files so reviews stay readable.

## Practical Example

1. Create `.gitattributes` at the repository root:

   ```text
   # Normalize line endings for text files, store them as LF
   * text=auto eol=lf

   # Windows scripts need CRLF in the working tree
   *.bat text eol=crlf
   *.cmd text eol=crlf

   # Images are binary: no conversion, no text diff
   *.png binary
   *.jpg binary

   # Markdown gets the built-in markdown diff driver
   *.md text diff=markdown

   # Keep build output out of git archive exports
   build/ export-ignore
   ```

2. Ask Git which attributes apply to specific files:

   ```bash
   git check-attr -a -- notes.txt run.bat logo.png
   ```

   You will see lines such as:

   ```text
   notes.txt: text: set
   notes.txt: eol: lf
   run.bat: text: set
   run.bat: eol: crlf
   logo.png: binary: set
   logo.png: diff: unset
   logo.png: merge: unset
   logo.png: text: unset
   ```

   Notice that `binary` is a built-in macro: it expands to `-diff -merge -text`, which is why the three `unset` lines appear.

3. See how files are stored in the index versus your working tree:

   ```bash
   git ls-files --eol
   ```

   The `i/` column is the line ending in the index (what will be committed), `w/` is the working tree, and `attr/` shows the attributes in effect.

4. Commit the file so the rules travel with the project:

   ```bash
   git add .gitattributes
   git commit -m "chore: add gitattributes"
   ```

5. If files were already committed with the wrong endings before you added the rules, renormalize them once:

   ```bash
   git add --renormalize .
   git status
   ```

   Review the staged changes, then commit them as a separate, clearly named commit.

## Common Attributes

| Attribute | Meaning |
|---|---|
| `text` | Treat the file as text; normalize line endings to LF in the repository |
| `text=auto` | Let Git decide whether the file is text, then normalize if it is |
| `-text` | Never convert line endings for this file |
| `binary` | Macro for `-diff -merge -text`: treat as binary |
| `eol=lf` / `eol=crlf` | Force this line ending in the working tree (implies `text`) |
| `diff` / `-diff` | Generate a text diff, or never diff this file |
| `diff=markdown` | Use a named diff driver (built-in ones include `markdown`, `python`, `ruby`) |
| `merge` / `-merge` | Allow text merging, or keep one side on conflict |
| `export-ignore` | Exclude the path from `git archive` exports |
| `linguist-generated` | GitHub-specific: collapse the file in pull request diffs |

Patterns follow the same style as `.gitignore`: `*.txt` matches at any level, `/docs/*.md` is anchored to the root, and a pattern ending in `/` matches a directory.

Attributes can also live in a `.gitattributes` inside a subfolder (applying only below it), in `.git/info/attributes` (local to your clone, never committed), or in the file named by `core.attributesFile` (your personal defaults for all repositories). When several files set the same attribute, the one closest to the file wins, and within one file the last matching line wins.

## Commands

```bash
# Show all attributes that apply to files
git check-attr -a -- notes.txt logo.png

# Show one attribute only
git check-attr eol -- notes.txt

# Line endings in index vs working tree, with attributes
git ls-files --eol

# Re-apply the rules to already-tracked files
git add --renormalize .

# Commit the rules with the project
git add .gitattributes
git commit -m "chore: add gitattributes"
```

## Common Mistakes

- **Expecting the rules to fix old commits:** `.gitattributes` affects new checkouts and new commits. Files already stored with CRLF stay that way until you run `git add --renormalize .` and commit the result.
- **Forgetting to commit `.gitattributes`:** uncommitted rules protect only your machine; teammates keep hitting the same problems.
- **Marking a text file `binary` by accident:** Git then stops showing diffs and stops merging it, which hides real changes.
- **Using `export-ignore` and expecting it to ignore files:** it only affects `git archive` exports. To stop tracking files you still need `.gitignore` (Lesson 11).
- **Pattern mistakes:** `build` and `build/` are not the same, and a pattern without a slash matches at any depth. Verify with `git check-attr -a` instead of guessing.
- **Relying on GitHub-only attributes locally:** `linguist-generated` and friends are read by GitHub; plain Git ignores them, which is harmless but worth knowing.

## Exercise

1. In a practice project, add a `.gitattributes` that sets `* text=auto eol=lf`, marks `*.png` as `binary`, and gives `*.bat` `eol=crlf`.
2. Create `notes.txt`, `run.bat`, and a fake `logo.png`, then run `git check-attr -a` on all three and read the output.
3. Add the files and run `git ls-files --eol`; identify the `i/`, `w/`, and `attr/` columns for each file.
4. Add a `build/` folder with a file inside, mark it `export-ignore`, commit everything, and confirm `git archive --format=tar HEAD | tar -tf -` does not list the build output.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: gitattributes](https://git-scm.com/docs/gitattributes)
- [Git documentation: git-check-attr](https://git-scm.com/docs/git-check-attr)
- [Git documentation: git-archive](https://git-scm.com/docs/git-archive)

---

[Previous: Checking Repository Integrity — `git fsck`](54-checking-repository-integrity.md) · [Index](README.md) · [Next: Line Endings: LF and CRLF](56-line-endings.md)
