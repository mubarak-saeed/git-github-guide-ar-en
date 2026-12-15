# Lesson 72: Changing a Commit Author or Date

[النسخة العربية](../../ar/git/72-changing-a-commit-author-or-date.md)

## What it is

Every commit stores two identities and two dates:

- **Author** — who originally wrote the change, and when (**author date**).
- **Committer** — who created this commit object, and when (**committer date**). They differ, for example, after a rebase or when applying someone else's patch.

Changing any of them rewrites the commit (Lesson 71): the hash changes, and so do the hashes of all following commits. The usual reasons are fixing a wrong name or email (so GitHub attributes the commit to you), or correcting a date.

```mermaid
flowchart LR
    A["Commit<br/>author: Old Name<br/>date: today"] -->|"git commit --amend<br/>--author / --date"| B["New commit<br/>author: Correct Name<br/>date: corrected<br/>(new hash)"]
```

## Why you need it

- You committed with a personal email instead of your work email, or with a misspelled name, and the commits do not show on your GitHub profile.
- You imported history from elsewhere and need to fix identities.
- A commit's date is wrong (for example, your system clock was off).

## Practical Example

### Changing the last commit

Set the author and author date with `--amend`:

```bash
git commit --amend --no-edit \
  --author="Mubarak Saeed <you@example.com>" \
  --date="2024-01-15T10:00:00+03:00"
```

`--date` sets the **author date** only. To also set the committer date, pass it as an environment variable:

```bash
GIT_COMMITTER_DATE="2024-01-15T10:00:00+03:00" \
git commit --amend --no-edit \
  --author="Mubarak Saeed <you@example.com>" \
  --date="2024-01-15T10:00:00+03:00"
```

Verify the result:

```bash
git log -1 --format='author: %an <%ae> %ad | committer: %cn <%ce> %cd' --date=iso
```

### Resetting the author to your configured identity

If you first fix your configuration (Lesson 1), `--reset-author` copies it into the commit and refreshes the author date:

```bash
git config user.name "Mubarak Saeed"
git config user.email "you@example.com"
git commit --amend --no-edit --reset-author
```

### Changing an older commit

Use interactive rebase and stop at the commit with `edit`:

```bash
git rebase -i HEAD~3
# change "pick" to "edit" on the target commit, save and close
git commit --amend --no-edit --author="Mubarak Saeed <you@example.com>"
git rebase --continue
```

For the very first commit, start the rebase from the root:

```bash
git rebase -i --root
```

Every commit after the edited one is recreated with a new hash, and their committer dates become "now" (their author dates are preserved).

### Changing many commits at once

When a whole range has the wrong identity, stop at each commit automatically is tedious. A common pattern is to amend during the rebase only when the old email matches, using environment variables `GIT_AUTHOR_NAME` and `GIT_AUTHOR_EMAIL` together with `--reset-author`. For rewriting identity across an entire repository, `git filter-repo` (Lesson 75) has `--name-callback` and `--email-callback` options designed for this.

## Commands

| Command | What it does |
|---|---|
| `git commit --amend --author="Name <email>"` | Change the last commit's author |
| `git commit --amend --date="2024-01-15T10:00:00+03:00"` | Change the author date |
| `GIT_COMMITTER_DATE="..." git commit --amend` | Also change the committer date |
| `git commit --amend --reset-author` | Author = your configured identity, date = now |
| `git rebase -i HEAD~3` then `edit` | Stop at an older commit to amend it |
| `git rebase -i --root` | Include the first commit in the rebase |
| `git log --format='%an <%ae> %ad' --date=iso` | Inspect author and date |

## Common Mistakes

- **Expecting `--date` to change both dates:** it changes only the author date. GitHub displays the author date, but `git log` sorting and some tools use the committer date.
- **Forgetting the timezone:** write dates with an offset such as `+03:00`; otherwise Git assumes your local timezone, which may not be what you intended.
- **Rewriting pushed commits casually:** fixing your email on a shared branch forces everyone to re-sync. Prefer fixing your config for future commits, and rewrite only your own unshared history — or coordinate with the team and use `--force-with-lease`.
- **Changing someone else's authorship:** correcting your own identity is fine; putting your name on another person's work is not.
- **Assuming GitHub will re-attribute old commits automatically:** attribution follows the email in the commit. After a rewrite and force push, the new commits are attributed; the old ones disappear from the branch.

## Exercise

1. In a practice repository, commit with a deliberately wrong author using `--author` at commit time, then fix it with `--amend --author`.
2. Change the author date to last week and verify with `git log --format='%an %ad %cd' --date=iso`. Which date moved?
3. Repeat with `GIT_COMMITTER_DATE` so both dates match.
4. Create three commits, then fix the author of the first one using `git rebase -i --root` and `edit`. Check which hashes changed.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Git documentation: git-rebase](https://git-scm.com/docs/git-rebase)
- [Pro Git: Rewriting History](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History)

---

[Previous: Rewriting History](71-rewriting-history.md) · [Index](README.md) · [Next: Squashing Commits](73-squashing-commits.md)
