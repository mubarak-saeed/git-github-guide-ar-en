# Lesson 12: Removing and Moving Files — `git rm` and `git mv`

[النسخة العربية](../../ar/git/12-removing-and-moving-files.md)

## What it is

- `git rm` deletes a tracked file from the project and from Git together, and stages the deletion for the next commit.
- `git mv` moves or renames a tracked file, and stages the move for the next commit.

In other words, each command does two steps in one: changing the file on disk, and staging that change.

```mermaid
flowchart LR
    A["git rm old.txt"] --> B["Deleted from disk<br/>+ deletion staged"]
    C["git mv old.txt new.txt"] --> D["Moved on disk<br/>+ move staged"]
    B --> E["git commit"]
    D --> E
```

## Why you need it

- To delete files that are no longer needed in a clean way Git understands and records in the history.
- To remove from tracking a file that entered a commit by mistake, such as `.env`, while keeping it on your machine.
- To rename a file or move it to another folder while keeping its history connected when searching with `git log --follow`.

## Practical Example

### Removing a File

1. Delete the file:

   ```bash
   git rm old.txt
   ```

   The file disappears from your folder, and the deletion appears in the staging area with status `deleted` when you run `git status`.

2. Commit the deletion:

   ```bash
   git commit -m "chore: remove old file"
   ```

   The deletion only becomes part of the history after a commit. Before that, you can undo it with the tools from a later restore lesson.

3. To delete a whole folder with its tracked files:

   ```bash
   git rm -r docs/
   ```

   And to preview without actually executing, add `-n`:

   ```bash
   git rm -r -n docs/
   ```

### Untracking a File Without Deleting It

If `.env` entered a commit by mistake and you want it to stay only on your machine:

```bash
git rm --cached .env
echo ".env" >> .gitignore
git add .gitignore
git commit -m "chore: stop tracking env file"
```

The `--cached` option removes the file from the index (staging area) only and keeps it on disk, so it leaves tracking after the next commit. Adding it to `.gitignore` (the previous lesson) prevents it from coming back. Remember: old copies remain in previous commits, so change any secret that was in it.

### Moving or Renaming a File

1. Rename a file:

   ```bash
   git mv app.txt main.txt
   ```

2. Or move it into an existing folder:

   ```bash
   git mv docs/guide.md notes/
   ```

   The destination folder `notes/` must exist before the move.

3. Verify and commit:

   ```bash
   git status
   git commit -m "refactor: rename app and move guide"
   ```

   `git status` will show the move with status `renamed: app.txt -> main.txt`.

## Commands

| Command | What it does |
|---|---|
| `git rm file.txt` | Delete a file from disk and from Git, staging the deletion |
| `git rm -r folder/` | Delete a folder with all its tracked files |
| `git rm -n file.txt` | Preview the deletion without executing it |
| `git rm --cached .env` | Stop tracking the file while keeping it on disk |
| `git mv old.txt new.txt` | Rename a file and stage the move |
| `git mv file.txt folder/` | Move a file into an existing folder |
| `git log --follow -- main.txt` | A file's history across renames |

## Common Mistakes

- **Confusing `git rm` with `git rm --cached`:** the first also deletes the file from your machine; the second keeps it. Choose deliberately, especially with configuration files.
- **Deleting or moving a file manually, then forgetting Git:** a manual deletion shows in `git status` as an unstaged deletion, and you need `git add -A` to stage it. A manual move shows as one file deleted and a new file added; Git usually detects the rename from content similarity at commit time, but `git mv` is clearer and safer.
- **Moving into a folder that does not exist:** create the folder first with `mkdir notes`, then move.
- **Changing only the letter case in a name:** on Windows and macOS, Git may not notice the difference between `App.txt` and `app.txt`. The fix: move to a temporary name, then to the final name — `git mv App.txt temp.txt`, then `git mv temp.txt app.txt`.
- **Thinking deletion erases history:** a deleted file remains present in old commits and can be viewed with `git show`, as you learned. Removing a sensitive file from all history is an advanced topic for later.
- **Deleting a file with uncommitted changes:** Git will refuse, to protect your work. Review the changes first, and only use `git rm -f` if you are sure you do not need them.

## Exercise

1. In a practice project, create `old.txt` and commit it, then delete it with `git rm` and commit the deletion.
2. Create `.env` and commit it (in the practice project only), then stop tracking it with `git rm --cached .env`, add it to `.gitignore`, and commit. Confirm the file is still on your machine.
3. Rename a file with `git mv`, and observe the `renamed` status in `git status` before committing.
4. Show the file's history after the rename with `git log --follow --oneline -- <new-name>`.

> **Next in the plan:** Lesson 13, "Creating Branches and Switching Between Them — `git branch` and `git switch`", is coming soon and will open the branches and merging section.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-rm](https://git-scm.com/docs/git-rm)
- [Git documentation: git-mv](https://git-scm.com/docs/git-mv)

---

[Previous: Ignoring Files — `.gitignore`](11-ignoring-files.md) · [Index](README.md) · [Next in the plan: Git index — Lesson 13 coming soon](README.md)
