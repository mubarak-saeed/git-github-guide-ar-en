# Lesson 7: Commit Messages and Conventional Commits

[النسخة العربية](../../ar/git/07-commit-messages.md)

## What it is

A commit message is the description you write with every commit to explain **what changed and why**. **Conventional Commits** is a standardized convention for writing those messages, keeping the history clear and machine-readable (for generating a changelog, for example).

The basic format:

```text
<type>: <description>

[optional body: a fuller explanation]

[optional footer: e.g. a link to an issue number]
```

A complete example:

```text
feat: add password reset by email

Users can now request a reset link from the login page.
The link expires after 30 minutes.

Closes #42
```

## Why you need it

- Months later, a good message tells you **why** a change happened, not just what changed (the code itself tells you what).
- It makes reviewing work easier for the team, and tracing the cause of a later bug faster.
- A standardized format lets tools generate changelogs and releases automatically.

## Common Types

| Type | When to use it |
|---|---|
| `feat` | A new feature |
| `fix` | A bug fix |
| `docs` | Documentation changes only |
| `style` | Formatting that does not change behavior (spacing, punctuation) |
| `refactor` | Restructuring code without changing behavior |
| `perf` | A performance improvement |
| `test` | Adding or updating tests |
| `build` | The build system or dependencies |
| `ci` | Continuous integration configuration |
| `chore` | Maintenance tasks that do not touch production code |

You can add a **scope** in parentheses to name the affected part:

```text
fix(auth): reject expired tokens
feat(cart): add discount code field
```

If a change **breaks compatibility** (a breaking change), add `!` before the colon and explain it in the footer:

```text
feat(api)!: rename user endpoint

BREAKING CHANGE: /api/users is now /api/members
```

## Practical Example

Suppose you fixed a bug: the login button does nothing when an email is entered in an invalid format.

1. A weak message:

```text
fix bug
```

It tells nobody which bug, or where.

2. A good commit message in the standardized format:

```bash
git commit -m "fix(auth): show error when email format is invalid"
```

3. If the change needs an explanation, open the editor by running `git commit` without `-m`, then write a short title, a blank line, and the explanation:

```text
fix(auth): show error when email format is invalid

The login form silently failed on invalid emails.
Now it highlights the field and shows a clear message.
```

## Commands

```bash
# One-line commit message
git commit -m "feat: add search to products page"

# Title and body directly from the command line
git commit -m "fix: prevent duplicate orders" -m "The submit button is now disabled after the first click."

# Open the editor to write a full commit message
git commit

# Review recent commit messages
git log --oneline
```

## Practical Rules for a Good Commit Message

- Keep the title short (ideally around 50 characters or less) and in the one language the project has agreed on.
- Write in the imperative mood: `add`, not `added` or `adds` — as if completing the sentence "This commit will…".
- Do not end the title with a period.
- Explain the **reason** in the body; do not just restate the code.
- One commit message, one purpose: if you need the word "and" a lot, the commit probably needs splitting.

## Common Mistakes

- Messages like `update`, `changes`, or `final` mean nothing a week later.
- Mixing two languages or two formats in the same project without agreement.
- A very long title that explains every detail instead of putting details in the body.
- Forgetting the blank line between the title and the body, so the whole message shows up as one garbled title in tools.
- Writing the message in a hurry before committing: review what you staged first (`git diff --staged` — the next lesson), then write a message that describes it accurately.

## Exercise

Rewrite these weak messages in Conventional Commits format, choosing the right type for each:

1. `changes`
2. `fixed the problem`
3. `added new page and fixed css and updated readme`

Then, in a practice repository: create a file and commit it with a full message (title + body) using `git commit` without `-m`, and display it with `git log` to check its shape.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Pro Git: Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project)

---

[Previous: Creating a Commit](06-saving-changes.md) · [Index](README.md) · [Next: Viewing Differences (Diff)](08-viewing-differences.md)
