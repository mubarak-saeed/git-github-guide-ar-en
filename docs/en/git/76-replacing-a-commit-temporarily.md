# Lesson 76: Replacing a Commit Temporarily — `git replace`

[النسخة العربية](../../ar/git/76-replacing-a-commit-temporarily.md)

## What it is

`git replace` tells Git: "whenever you look at commit X, pretend it is commit Y instead." It does **not** rewrite history — both commits stay exactly as they are. Git simply stores a *replace ref* (`refs/replace/<hash-of-X>`) and substitutes Y for X in commands like `git log`, `git show`, and `git bisect`.

```mermaid
flowchart LR
    A["Real history:<br/>A --> B --> C"] -->|"git replace A A2"| B["What Git shows:<br/>A2 --> B --> C"]
    B -.->|"git replace -d A"| A
```

Because nothing is rewritten, the replacement is instant, reversible, and local to your clone unless you explicitly share the replace refs.

## Why you need it

- **Grafting a shallow clone onto full history:** connect a truncated history to older commits without rewriting anything.
- **Fixing an old commit for local tools:** for example, a huge binary committed years ago makes `git log` or `git bisect` painful; replace that commit with a cleaned version locally while the real history stays untouched.
- **Experimenting:** test how history would look with a different ancestor before committing to a real rewrite.

## Practical Example

1. Create the replacement commit. For example, branch from the commit you want to replace, fix it, and commit:

   ```bash
   git switch -c replacement <old-commit>
   # edit files to the corrected state
   git commit -a -m "corrected version of old commit"
   git switch main
   ```

2. Register the replacement:

   ```bash
   git replace <old-commit> <replacement-commit>
   ```

3. Observe the effect:

   ```bash
   git log --oneline
   ```

   The old commit now appears with the replacement's message and content. Descendants keep their original hashes — nothing was rewritten.

4. Compare with reality using `--no-replace-objects`:

   ```bash
   git --no-replace-objects log --oneline
   ```

   This shows the true history, ignoring all replace refs. The environment variable `GIT_NO_REPLACE_OBJECTS=1` does the same for a whole session.

5. List and remove replacements:

   ```bash
   git replace -l
   git replace -d <old-commit>
   ```

   After deletion, Git shows the original history again, exactly as before.

### Sharing a replacement

Replace refs are not pushed or fetched by default. To share one deliberately:

```bash
git push origin 'refs/replace/*'
git fetch origin 'refs/replace/*:refs/replace/*'
```

Only do this if your team understands replace refs — otherwise their `git log` will mysteriously differ from the real history.

## Commands

| Command | What it does |
|---|---|
| `git replace <old> <new>` | Show `<new>` wherever `<old>` is referenced |
| `git replace -l` | List existing replace refs |
| `git replace -d <old>` | Delete a replacement |
| `git --no-replace-objects log` | Ignore replacements for one command |
| `git replace --graft <commit> <parent>...` | Replace a commit with a copy having different parents |
| `git push origin 'refs/replace/*'` | Share replace refs explicitly |

## Common Mistakes

- **Thinking `git replace` cleans history:** it does not remove anything. The original commit, including any secret in it, is still fully present and reachable with `--no-replace-objects`. For secrets, use Lesson 75 and rotate the credential.
- **Expecting teammates to see the replacement:** replace refs stay in your clone until explicitly pushed and fetched.
- **Forgetting a replacement exists:** months later, `git log` shows a commit nobody else has. Check `git replace -l` when history looks strange.
- **Replacing with a commit of a different type:** by default both objects must be the same type (commit with commit); `-f` forces it, which can confuse tools.
- **Confusing replace with rebase:** rebase creates new descendant commits; replace leaves descendants untouched and only changes your *view*.

## Exercise

1. In a practice repository with at least three commits, note the first commit's hash.
2. Create a replacement for it on a side branch with a corrected message, then run `git replace`.
3. Compare `git log --oneline` with `git --no-replace-objects log --oneline`.
4. Delete the replacement with `git replace -d` and confirm the original history returns.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-replace](https://git-scm.com/docs/git-replace)
- [Pro Git: Replace](https://git-scm.com/book/en/v2/Git-Tools-Replace)

---

[Previous: Removing a Sensitive File from All History — `git filter-repo`](75-removing-a-sensitive-file-from-all-history.md) · [Index](README.md) · [Next: Commit Notes — `git notes`](77-commit-notes.md)
