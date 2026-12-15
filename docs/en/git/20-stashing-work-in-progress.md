# Lesson 20: Stashing Work in Progress — `git stash`

[النسخة العربية](../../ar/git/20-stashing-work-in-progress.md)

## What it is

`git stash` temporarily shelves your uncommitted changes and returns your working folder to the last commit. The changes are stored safely inside the repository, and you can bring them back later — on the same branch or a different one. Restoring them is the subject of the next lesson.

By default, the stash includes changes to tracked files, both staged and unstaged. Untracked (new) files are **not** included unless you ask with `-u`.

```mermaid
flowchart LR
    A["Uncommitted changes"] --> B["git stash push"]
    B --> C["Clean working folder<br/>(matches last commit)"]
    B --> D["Stash entry<br/>stash@{0}"]
    D --> E["Restore later<br/>(next lesson)"]
```

## Why you need it

- An urgent bug needs fixing on another branch, but your current work is not ready to commit.
- You started editing on the wrong branch and want to move the changes to the right one.
- You want a clean folder to test how the last commit behaves without your edits.

## Practical Example

1. You are in the middle of editing `app.txt`, and something urgent comes up. Shelve the work with a descriptive message:

   ```bash
   git stash push -m "wip: app redesign"
   ```

   ```text
   Saved working directory and index state On main: wip: app redesign
   ```

   Your folder now matches the last commit; `git status` is clean (apart from any untracked files, which stay).

2. Switch branches, do the urgent work, and come back when ready. The stash waits inside the repository.

3. See what you have stashed:

   ```bash
   git stash list
   ```

   ```text
   stash@{0}: On main: wip: app redesign
   ```

   The newest stash is always `stash@{0}`; older ones shift to higher numbers.

4. Inspect a stash before restoring it — first a summary, then the full diff:

   ```bash
   git stash show
   git stash show -p
   ```

5. Include untracked files as well, for example new files you created:

   ```bash
   git stash push -u -m "wip: new notes"
   ```

6. Stash only some files, leaving the rest of your changes in place:

   ```bash
   git stash push -m "wip: only a" -- a.txt
   ```

7. Keep your staged changes in the folder and stash only the rest — useful for testing exactly what you are about to commit:

   ```bash
   git stash push --keep-index -m "wip: unstaged part"
   ```

## Commands

| Command | What it does |
|---|---|
| `git stash push -m "wip: message"` | Stash tracked changes with a description |
| `git stash push -u -m "wip: message"` | Also include untracked files |
| `git stash push -a -m "wip: message"` | Also include ignored files |
| `git stash push --keep-index -m "wip: message"` | Stash, but keep staged changes in the folder |
| `git stash push -m "wip: message" -- file.txt` | Stash only the named files |
| `git stash list` | List stash entries, newest first |
| `git stash show` | Summary of the newest stash |
| `git stash show -p 'stash@{1}'` | Full diff of a specific stash |
| `git stash branch fix-branch 'stash@{0}'` | Create a branch from the stash's base commit and restore it there |

Note the quotes around `'stash@{1}'`: some shells (such as zsh) treat `{...}` specially, and quoting avoids surprises.

## Common Mistakes

- **Forgetting untracked files stay behind:** a plain `git stash push` leaves new files in your folder. If they belong to the shelved work, use `-u`. Ignored files (such as `.env`) need `-a`, which is rarely what you want.
- **Stashing without a message:** after a few entries, `stash@{2}: WIP on main: 6456ace feat: base` tells you nothing. Always use `-m` with a clear description.
- **Treating the stash as long-term storage:** stashes are easy to forget and are not pushed to any remote. For work you will keep, commit it on a branch instead — even a `wip:` commit you clean up later with interactive rebase.
- **"No local changes to save":** this message means there was nothing to stash. It is not an error; your folder was already clean.
- **Assuming the stash is tied to its branch:** a stash can be restored on any branch. That is a feature — it is how you move work to the correct branch — but it also means you should check which branch you are on before restoring.
- **Stashing generated or secret files with `-a`:** including ignored files can sweep up build output or credentials. Prefer naming exactly what you need.

## Exercise

1. In a practice repository, modify a tracked file and create a new untracked file.
2. Run `git stash push -m "wip: practice"` and check `git status`: note which file remained.
3. Stash the untracked file too with `git stash push -u -m "wip: notes"`, then inspect both entries with `git stash list` and `git stash show -p`.
4. Switch to another branch and back, and confirm the stash list is unchanged.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-stash](https://git-scm.com/docs/git-stash)
- [Pro Git: Stashing and Cleaning](https://git-scm.com/book/en/v2/Git-Tools-Stashing-and-Cleaning)

---

[Previous: Working with Multiple Worktrees — `git worktree`](19-working-with-multiple-worktrees.md) · [Index](README.md) · [Next: Restoring Stashed Work — `git stash pop/apply`](21-restoring-stashed-work.md)
