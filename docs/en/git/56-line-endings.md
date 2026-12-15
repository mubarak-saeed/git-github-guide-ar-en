# Lesson 56: Line Endings: LF and CRLF

[النسخة العربية](../../ar/git/56-line-endings.md)

## What it is

Every line in a text file ends with invisible characters:

- **LF** (`\n`) — used by Linux, macOS, and most of the web.
- **CRLF** (`\r\n`) — used by Windows.

Git stores text files in the repository with LF, and can convert them to CRLF when checking out on Windows, then back to LF when committing. When this conversion is configured inconsistently, every line of a file appears changed even though nobody edited the content.

```mermaid
flowchart LR
    A["Working tree<br/>(your editor)"] -->|"git add:<br/>CRLF becomes LF"| B["Repository<br/>(stored as LF)"]
    B -->|"git checkout:<br/>LF may become CRLF"| A
```

## Why you need it

- **No phantom diffs:** a file should not show as fully rewritten because it moved between Windows and Linux.
- **Scripts that actually run:** a shell script saved with CRLF fails on Linux with errors like `bash\r: no such file or directory`; a `.bat` file may need CRLF on Windows.
- **One rule for the whole team:** line endings decided by the project, not by each developer's editor.

## The Two Layers of Control

### 1. Your personal setting: `core.autocrlf`

| Value | On commit | On checkout | Typical use |
|---|---|---|---|
| `true` | CRLF → LF | LF → CRLF | Windows |
| `input` | CRLF → LF | No conversion | Linux and macOS |
| `false` | No conversion | No conversion | Only if the project handles everything itself |

```bash
# Windows
git config --global core.autocrlf true

# Linux / macOS
git config --global core.autocrlf input
```

A related setting, `core.eol` (`lf`, `crlf`, or `native`), controls which ending Git writes on checkout when conversion is on.

### 2. The project rule: `.gitattributes` (recommended)

Personal settings differ between machines; committed attributes do not. A common project setup:

```text
# Default: detect text files, store LF, check out LF everywhere
* text=auto eol=lf

# Windows scripts keep CRLF in the working tree
*.bat text eol=crlf
*.cmd text eol=crlf
*.ps1 text eol=crlf

# Shell scripts must stay LF
*.sh text eol=lf
```

Attributes override `core.autocrlf` for the paths they cover, so the team gets identical files regardless of personal config.

## Practical Example

1. Inspect the current state of your files:

   ```bash
   git ls-files --eol
   ```

   ```text
   i/lf    w/crlf  attr/text eol=lf      notes.txt
   i/lf    w/lf    attr/text eol=crlf    run.bat
   i/-text w/-text attr/-text            logo.png
   ```

   Read it as: `i/` is what is stored in the index, `w/` is your working tree, `attr/` is the rule in effect. Here `notes.txt` is stored as LF but currently has CRLF on disk; Git will normalize it on the next commit.

2. When Git warns you, it is telling you exactly this:

   ```text
   warning: in the working copy of 'notes.txt', CRLF will be replaced by LF the next time Git touches it
   ```

   That warning is harmless once your rules are set; it disappears after the file is renormalized and committed.

3. Fix a repository that already contains CRLF files. First add the `.gitattributes` rules above, then:

   ```bash
   git add --renormalize .
   git status
   git diff --cached --stat
   ```

   Files whose stored endings change appear as modified. Commit this on its own so the history stays readable:

   ```bash
   git commit -m "chore: normalize line endings to LF"
   ```

4. Tell your editor to match: set the default line ending to LF in your editor (for example `"files.eol": "\n"` in VS Code), so new files are born correct.

## Commands

```bash
# Personal conversion behavior
git config --global core.autocrlf true    # Windows
git config --global core.autocrlf input   # Linux / macOS

# Which ending checkout writes when conversion is on
git config --global core.eol lf

# Inspect stored vs working-tree endings
git ls-files --eol

# Which rule applies to one file
git check-attr text eol -- script.sh

# Re-apply ending rules to tracked files
git add --renormalize .
```

## Common Mistakes

- **Changing `core.autocrlf` and expecting history to fix itself:** the setting only affects future conversions. Already-committed CRLF files need `.gitattributes` plus `git add --renormalize .`.
- **Setting `core.autocrlf false` on Windows in a mixed team:** CRLF then enters the repository, and Linux teammates see whole-file diffs.
- **Forcing `eol=lf` on everything, including `.bat`:** batch files with LF can misbehave in some Windows contexts; give `*.bat`, `*.cmd`, and `*.ps1` `eol=crlf`.
- **Letting the editor fight Git:** if the editor saves CRLF while attributes demand LF, every save produces a warning and a noisy status. Align the editor setting.
- **Committing the renormalization together with feature work:** the giant whitespace diff buries the real change. Always commit it separately.
- **Treating binary files as text:** conversion corrupts binaries. Mark them `binary` in `.gitattributes` (previous lesson) or rely on `text=auto` detection.

## Exercise

1. In a practice project, create a file with CRLF endings (on Linux/macOS: `printf 'a\r\nb\r\n' > legacy.txt`) and commit it before adding any rules. Check `git ls-files --eol`.
2. Add `.gitattributes` with `*.txt text eol=lf`, run `git add --renormalize .`, and observe `legacy.txt` becoming modified.
3. Commit the renormalization separately and run `git ls-files --eol` again; the index column should now read `i/lf`.
4. Check your own machine's `core.autocrlf` value and set it to the recommended value for your operating system.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-config (`core.autocrlf`, `core.eol`)](https://git-scm.com/docs/git-config)
- [Git documentation: gitattributes (`text`, `eol`)](https://git-scm.com/docs/gitattributes)
- [GitHub Docs: Configuring Git to handle line endings](https://docs.github.com/en/get-started/git-basics/configuring-git-to-handle-line-endings)

---

[Previous: File Attributes — `.gitattributes`](55-file-attributes.md) · [Index](README.md) · [Next: Git Hooks](57-git-hooks.md)
