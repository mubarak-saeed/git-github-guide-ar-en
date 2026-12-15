# Lesson 17: Interactive Rebase

[النسخة العربية](../../ar/git/17-interactive-rebase.md)

## What it is

Interactive rebase (`git rebase -i`) opens a list of your recent commits in an editor and lets you decide what happens to each one: keep it, reword its message, squash it into the previous commit, drop it, or reorder the lines. Git then replays the commits according to your list.

It is the main tool for cleaning up your own work before sharing it — turning a series of "wip", "fix typo", and "try again" commits into a small set of clear, logical commits.

```mermaid
flowchart LR
    A["feat: add a"] --> B["fix: typo b"]
    B --> C["feat: add c"]
    A -.-> D["feat: add a<br/>(typo fix squashed in)"]
    D -.-> E["feat: add c"]
```

## Why you need it

- To squash small fix-up commits into the commit they belong to.
- To fix a commit message that was unclear or wrong.
- To drop an accidental commit, or reorder commits into a logical sequence.
- To present reviewers with a clean, readable history.

## Practical Example

Suppose your last three commits are:

```text
d737fe6 feat: add c
69f493f fix: typo b
45fa733 feat: add a
```

1. Start an interactive rebase over the last three commits. `HEAD~3` means "the commit three steps before the current one", so the three commits after it are the ones you can edit:

   ```bash
   git rebase -i HEAD~3
   ```

2. Git opens your editor with a todo list, oldest commit first:

   ```text
   pick 45fa733 feat: add a
   pick 69f493f fix: typo b
   pick d737fe6 feat: add c
   ```

   The commented lines below the list explain every command. Remember: **if you remove a line, that commit will be lost** — use `drop` explicitly when you mean it. If you remove everything, the rebase is aborted.

3. To squash the typo fix into the commit before it, change its `pick` to `squash`:

   ```text
   pick 45fa733 feat: add a
   squash 69f493f fix: typo b
   pick d737fe6 feat: add c
   ```

   Save and close the editor. Git replays the commits and opens the editor again so you can combine the two messages into one. The history becomes:

   ```text
   65f0fc7 feat: add c
   a58cb46 feat: add a
   ```

4. Other common actions in the todo list:

   - `reword` — keep the commit but edit its message.
   - `edit` — pause after applying the commit so you can amend it, then run `git rebase --continue`.
   - `fixup` — like `squash`, but discard this commit's message and keep only the previous one.
   - `drop` — remove the commit entirely.
   - Reordering the lines reorders the commits.

5. A handy workflow: when you notice a fix that belongs to an earlier commit, commit it with a `fixup!` message naming that commit, then let Git arrange the squash automatically:

   ```bash
   git commit -m "fixup! feat: add c"
   git rebase -i --autosquash HEAD~2
   ```

6. If anything goes wrong — a conflict you do not understand, or a wrong edit — cancel and return to the state before the rebase:

   ```bash
   git rebase --abort
   ```

   Conflicts during interactive rebase are resolved exactly as in the merge-conflict lesson: edit the file, `git add` it, then `git rebase --continue`.

## Commands

| Command | What it does |
|---|---|
| `git rebase -i HEAD~3` | Interactively edit the last 3 commits |
| `git rebase -i main` | Interactively edit the commits your branch adds on top of `main` |
| `git rebase -i --autosquash HEAD~5` | Automatically squash `fixup!`/`squash!` commits into their targets |
| `git commit --fixup <commit>` | Create a `fixup!` commit for an earlier commit |
| `git rebase --continue` | Continue after resolving a conflict or an `edit` stop |
| `git rebase --abort` | Cancel and restore the branch as it was |

In the todo list: `pick` keep, `reword` edit message, `edit` stop and amend, `squash` meld into previous keeping both messages, `fixup` meld into previous discarding this message, `drop` remove the commit.

## Common Mistakes

- **Editing commits that are already shared:** interactive rebase rewrites hashes, so the golden rule from the previous lesson applies with full force — only rewrite your own unpublished commits.
- **Deleting a todo line by accident:** a removed line means a lost commit. Read the list before saving, and use `drop` when removal is intentional.
- **Trying to squash the first commit in the list:** `squash` and `fixup` meld into the *previous* commit, so the first line has nothing to meld into. Widen the range by one (`HEAD~4` instead of `HEAD~3`) if the target commit is just outside.
- **Forgetting the editor will open again:** after a `squash`, Git opens the editor to combine messages. Closing it without saving keeps both messages, which is valid but untidy.
- **Choosing too large a range:** rewriting dozens of commits invites conflicts. Limit the range to your own recent work, for example `git rebase -i main` on a feature branch.
- **Panicking mid-rebase:** `git status` always explains where you are and what to do next, and `git rebase --abort` safely restores the original branch.

## Exercise

1. In a practice repository, make three commits: a feature, a small typo fix, and another feature.
2. Run `git rebase -i HEAD~3` and squash the typo fix into the first commit. Verify with `git log --oneline`.
3. Reword the message of the last commit using `reword`.
4. Add a junk commit, then remove it with `drop`.
5. Make a `fixup!` commit for an earlier commit and apply it with `git rebase -i --autosquash`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)
- [Pro Git: Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History)

---

[Previous: Rebasing History — `git rebase`](16-rebasing-history.md) · [Index](README.md) · [Next: Cherry-Picking a Commit — `git cherry-pick`](18-cherry-picking-a-commit.md)
