# Lesson 90: Never committing secrets

[النسخة العربية](../../ar/git/90-never-committing-secrets.md)

## What it is

A **secret** is anything that grants access: passwords, API keys, access tokens, private SSH keys, database credentials, and `.env` files that contain them. Once a secret is committed, deleting it in a later commit does **not** remove it: it remains in the history, in every clone, and — if pushed — potentially in public, where automated scanners find leaked keys within minutes.

The rule is therefore absolute: **secrets never enter a commit.** Keep them in environment variables or a secret manager, ignore the files that hold them, and commit only a placeholder template such as `.env.example`.

```mermaid
flowchart LR
    S[Real secret] --> ENV[".env (ignored, local only)"]
    ENV -.->|never committed| X[Git history]
    T[".env.example with placeholders"] --> C[Committed safely]
    G[.gitignore] -->|blocks| ENV
    CHK["git check-ignore + diff review"] --> G
```

## Why you need it

- A leaked key lets anyone use your account, spend your quota, or read your data — and revocation is the only real remedy.
- History rewriting (Lesson 75) is disruptive and cannot recall copies other people already cloned.
- Prevention is cheap: a `.gitignore` entry, an example file, and a diff review before every commit (previous lesson).
- GitHub adds safety nets — secret scanning and push protection can block known secret patterns — but they are a last line of defense, not a substitute for keeping secrets out.

## Practical Example

### Step 1: Ignore secret files before creating them

```bash
printf '.env\n*.pem\n' > .gitignore
```

Add the patterns for your stack too, such as `*.key`, `credentials.json`, or local configuration files — before the real files exist, so they are never tracked by accident.

### Step 2: Commit a placeholder template, keep the real file local

```bash
printf 'API_KEY=replace-with-your-own-key\n' > .env.example
printf 'API_KEY=not-a-real-secret-for-demo-only\n' > .env
git add .gitignore .env.example
git commit -m "chore: ignore env files and add example"
```

Teammates copy `.env.example` to `.env` and fill in their own values; the real values never leave their machine.

### Step 3: Verify the secret file is ignored and untracked

```bash
git check-ignore -v .env
git status --short
git ls-files | grep env
```

`git check-ignore -v` reports which `.gitignore` line matches:

```text
.gitignore:1:.env	.env
```

`git status --short` shows nothing for `.env`, and `git ls-files` lists only `.env.example` — the real file is not tracked.

### Step 4: Scan the staged diff before committing

```bash
git diff --staged | grep -iE 'api_key|password|secret'
```

No output means no obvious secret pattern is staged. Make this — together with reading `git diff --staged` — a habit, and consider a pre-commit hook (Lesson 57) or a dedicated scanner for the whole team.

### If a secret was committed anyway

1. **Rotate it immediately:** revoke the leaked key and issue a new one. This step is not optional, even if the repository is private.
2. Remove it from all history with a tool such as `git filter-repo` (Lesson 75) and force-push the rewritten history.
3. Tell everyone with a clone to re-clone, and check provider logs for misuse.

## Commands

| Command | What it does |
|---|---|
| `echo ".env" >> .gitignore` | Ignore the real environment file |
| `git check-ignore -v .env` | Show which ignore rule matches a path |
| `git ls-files` | List tracked files; secrets must not appear |
| `git rm --cached .env` | Stop tracking a file while keeping it on disk |
| `git diff --staged` | Read exactly what is about to be committed |
| `git log --all --full-history -- .env` | Check whether a path ever entered history |
| `git grep -iE 'api_key\|password\|secret'` | Search tracked content for suspicious patterns |

## Common Mistakes

- **Committing `.env` "just this once" to share settings:** share `.env.example` with placeholders instead; real values travel through a secret manager or a private channel, never Git.
- **Deleting the secret in a follow-up commit and feeling safe:** the old commit still contains it. Rotate the secret and rewrite history.
- **Adding `.env` to `.gitignore` after it is already tracked:** ignore rules do not untrack files. Run `git rm --cached .env`, commit that, and rotate anything that was exposed.
- **Hard-coding keys in source code or tests:** read them from environment variables everywhere, including scripts and CI configuration.
- **Trusting a private repository:** private today can become public tomorrow, and every clone is a copy. The rule applies everywhere.
- **Pasting real secrets into issues, pull requests, or logs:** they are just as exposed there. Redact first, and rotate if one slipped through.

## Exercise

1. In a practice repository, add `.env` and `*.pem` to `.gitignore` before creating any secret file.
2. Create `.env.example` with a placeholder and `.env` with a fake demo value; commit only `.gitignore` and `.env.example`.
3. Prove the setup works: run `git check-ignore -v .env`, `git status --short`, and `git ls-files`, and confirm `.env` is ignored and untracked.
4. Stage a harmless change and scan it with `git diff --staged | grep -iE 'api_key|password|secret'`; confirm there is no match.

> **Next:** This completes the Git path. The GitHub path begins with the GitHub index.

## Official References

- [Git documentation: gitignore](https://git-scm.com/docs/gitignore)
- [Git documentation: git-check-ignore](https://git-scm.com/docs/git-check-ignore)
- [GitHub Docs: About secret scanning](https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning)
- [GitHub Docs: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

---

[Previous: Reviewing changes before committing](89-reviewing-changes-before-committing.md) · [Index](README.md) · [Next: GitHub Path Index](../github/README.md)
