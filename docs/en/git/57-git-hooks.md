# Lesson 57: Git Hooks

[النسخة العربية](../../ar/git/57-git-hooks.md)

## What it is

A hook is a script Git runs automatically at a specific moment: before a commit is created, after a commit, before a push, and so on. If a "before" hook exits with a non-zero status, Git aborts the operation.

Client-side hooks live in `.git/hooks/` in your clone. That folder is **not** committed or cloned, so hooks are per-machine unless you share them deliberately (see `core.hooksPath` below). Git ships inactive examples there, named like `pre-commit.sample`.

```mermaid
flowchart TD
    A["git commit"] --> B["pre-commit hook"]
    B -->|"exit 0"| C["Editor opens / message is taken"]
    B -->|"exit non-zero"| X["Commit aborted"]
    C --> D["commit-msg hook"]
    D -->|"exit 0"| E["Commit created"]
    D -->|"exit non-zero"| X
    E --> F["post-commit hook"]
```

## Why you need it

- **Catch mistakes early:** block a commit that still contains a placeholder secret, leftover debug code, or failing formatting.
- **Enforce conventions:** require Conventional Commits messages (Lesson 7) on every commit, not just in code review.
- **Automate checks:** run lint or fast tests before pushing, so CI failures become rarer.

Hooks are a safety net for yourself and your team, not a security boundary: anyone can bypass a client-side hook, so real enforcement belongs on the server or in CI.

## Practical Example

### A `pre-commit` hook that blocks placeholder secrets

1. Create the file `.git/hooks/pre-commit`:

   ```sh
   #!/bin/sh
   if git diff --cached | grep -q 'SECRET-PLACEHOLDER'; then
     echo "pre-commit: remove the placeholder secret before committing" >&2
     exit 1
   fi
   exit 0
   ```

2. Make it executable (required on Linux and macOS):

   ```bash
   chmod +x .git/hooks/pre-commit
   ```

3. Try to commit a file containing `SECRET-PLACEHOLDER`. Git runs the hook, prints the message, and aborts the commit. Remove the placeholder, stage again, and the commit goes through.

### A `commit-msg` hook that enforces message format

Create `.git/hooks/commit-msg`, make it executable, and give it this content:

```sh
#!/bin/sh
grep -Eq '^(feat|fix|docs|chore)(\(.+\))?: .+' "$1" || {
  echo "commit-msg: use Conventional Commits, e.g. feat: add login" >&2
  exit 1
}
```

The hook receives the path of a file containing the proposed message as `$1`. Now `git commit -m "updated notes"` is rejected, while `git commit -m "docs: update notes"` succeeds.

### Sharing hooks with the team

Because `.git/hooks` is not cloned, put shared hooks in a committed folder and point Git at it:

```bash
mkdir .githooks
# move pre-commit and commit-msg into .githooks/, commit them
git config core.hooksPath .githooks
```

Each teammate runs that one config command after cloning. Frameworks such as Husky (Node.js) or pre-commit (Python) automate this setup, but they are built on the same mechanism.

## Common Hooks

| Hook | Runs when | Can abort? | Typical use |
|---|---|---|---|
| `pre-commit` | Before the commit is created | Yes | Lint, format check, secret scan |
| `prepare-commit-msg` | Before the editor opens | Yes | Pre-fill the message |
| `commit-msg` | After the message is written | Yes | Enforce message format |
| `post-commit` | After the commit exists | No | Notifications, bookkeeping |
| `pre-push` | Before pushing | Yes | Run tests, block pushing to `main` |
| `post-merge` | After a merge completes | No | Reinstall dependencies |
| `pre-rebase` | Before a rebase starts | Yes | Protect published branches |

Server-side hooks (`pre-receive`, `update`, `post-receive`) run on the hosting server; on GitHub you use branch protection rules and Actions instead of installing them yourself.

## Commands

```bash
# See the sample hooks Git provides
ls .git/hooks

# Activate a hook: create it without the .sample suffix, then
chmod +x .git/hooks/pre-commit

# Use a shared, committed hooks folder instead
git config core.hooksPath .githooks

# Bypass hooks for one commit (use sparingly, and know why)
git commit --no-verify -m "docs: urgent fix"

# Bypass the pre-push hook for one push
git push --no-verify
```

## Common Mistakes

- **Forgetting the executable bit:** a hook without `chmod +x` is silently ignored on Linux and macOS. If your hook "never runs", check this first.
- **Leaving the `.sample` suffix:** `pre-commit.sample` is documentation, not an active hook. The active name is exactly `pre-commit`.
- **Assuming hooks are cloned:** they are not. A teammate who never set `core.hooksPath` has no hooks at all.
- **Making `pre-commit` slow:** a hook that runs the full test suite trains everyone to use `--no-verify`. Keep it fast; put heavy checks in `pre-push` or CI.
- **Treating hooks as security:** `--no-verify` bypasses them, and they never run on the server. Secrets scanning in hooks is a reminder, not a guarantee.
- **Windows line endings in hook scripts:** a hook saved with CRLF can fail with a strange interpreter error. Keep hooks LF (Lesson 56) and start them with `#!/bin/sh`.

## Exercise

1. In a practice project, create the `pre-commit` placeholder-secret hook above, make it executable, and prove it blocks a bad commit and allows a clean one.
2. Add the `commit-msg` hook and test it with one invalid and one valid message.
3. Move both hooks into a committed `.githooks/` folder, set `core.hooksPath`, and confirm they still run.
4. Make one commit with `--no-verify` to see the bypass, then decide when (if ever) your team should allow it.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: githooks](https://git-scm.com/docs/githooks)
- [Git documentation: git-config (`core.hooksPath`)](https://git-scm.com/docs/git-config)

---

[Previous: Line Endings: LF and CRLF](56-line-endings.md) · [Index](README.md) · [Next: Commit Message Templates](58-commit-message-templates.md)
