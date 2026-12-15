# Lesson 77: Commit Notes — `git notes`

[النسخة العربية](../../ar/git/77-commit-notes.md)

## What it is

`git notes` attaches extra information to a commit *after the fact*, without changing the commit itself. The note is stored separately — by default under the ref `refs/notes/commits` — and `git log` displays it under the commit message as a `Notes:` section.

Because the commit is untouched, its hash does not change and no history is rewritten. Notes can be added, edited, or removed at any time, even for old, published commits.

```mermaid
flowchart LR
    A["Commit a1b2c3d<br/>(unchanged)"] --- B["Note: 'Reviewed by Sara;<br/>fixes issue #42'"]
    B --> C["Stored in<br/>refs/notes/commits"]
```

## Why you need it

- To record review or test results against a commit after it was created.
- To link a commit to external information (a ticket, a deployment, a benchmark result) discovered later.
- Tools use notes to store metadata — for example, some CI systems attach build results to commits.

## Practical Example

1. Add a note to the latest commit:

   ```bash
   git notes add -m "Reviewed and tested locally." HEAD
   ```

2. See it in the log:

   ```bash
   git log -1
   ```

   ```text
   commit a1b2c3d...
   Author: ...
   Date:   ...

       feat: add search

   Notes:
       Reviewed and tested locally.
   ```

3. Show, append, and edit notes:

   ```bash
   git notes show HEAD
   git notes append -m "Also verified on staging." HEAD
   git notes edit HEAD
   ```

   `append` adds a new paragraph; `edit` opens your editor. Note that `git notes add` refuses if a note already exists — use `append`, `edit`, or `add -f` to overwrite.

4. List all notes (note object → annotated object):

   ```bash
   git notes list
   ```

5. Remove a note:

   ```bash
   git notes remove HEAD
   ```

### Sharing notes

Notes are **not** pushed or fetched by default. Share them explicitly:

```bash
git push origin refs/notes/commits
git fetch origin refs/notes/commits:refs/notes/commits
```

To make fetching automatic, add a fetch refspec once:

```bash
git config --add remote.origin.fetch 'refs/notes/*:refs/notes/*'
```

If two people edit notes independently, their notes histories can diverge; `git notes merge` merges one notes ref into another.

### Separate note namespaces

Use `--ref` to keep different kinds of notes apart, for example review notes versus CI results:

```bash
git notes --ref=reviews add -m "Approved." HEAD
git log --show-notes=reviews -1
```

## Commands

| Command | What it does |
|---|---|
| `git notes add -m "text" <commit>` | Attach a note |
| `git notes append -m "text" <commit>` | Add a paragraph to an existing note |
| `git notes edit <commit>` | Edit a note in your editor |
| `git notes show <commit>` | Print a commit's note |
| `git notes list` | List all notes |
| `git notes remove <commit>` | Delete a note |
| `git notes copy <from> <to>` | Copy a note to another commit |
| `git push origin refs/notes/commits` | Share notes with the remote |

## Common Mistakes

- **Expecting notes to travel with `git push`:** they do not. Without pushing `refs/notes/commits`, teammates never see them — and a fresh clone has none.
- **Using notes instead of a good commit message:** information known at commit time belongs in the message, where it is permanent and always visible. Notes are for information learned later.
- **Assuming notes survive a rewrite automatically:** after rebase or amend, the commit has a new hash, so its note stays attached to the old hash. Git copies notes during some operations if `notes.rewriteRef` is configured, but do not rely on it blindly — check after rewriting.
- **Putting secrets in notes:** notes are ordinary Git objects; once pushed, they are as public as commits.
- **Confusing notes with annotated tags:** a tag names a point in history; a note annotates an object without naming it.

## Exercise

1. In a practice repository, add a note to an older commit and find it with `git log`.
2. Append a second paragraph, then show the note with `git notes show`.
3. Create a second clone (or a bare remote) and push only the branch — confirm the note is missing there. Then push `refs/notes/commits` and fetch it in the clone.
4. Remove the note and confirm `git notes list` is empty.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-notes](https://git-scm.com/docs/git-notes)
- [Pro Git: Notes](https://git-scm.com/book/en/v2/Git-Tools-Notes)

---

[Previous: Replacing a Commit Temporarily — `git replace`](76-replacing-a-commit-temporarily.md) · [Index](README.md) · [Next: Bundling and Transferring a Repository — `git bundle`](78-bundling-and-transferring-a-repository.md)
