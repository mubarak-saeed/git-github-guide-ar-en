# Lesson 51: Push Protection

[النسخة العربية](../../ar/github/51-push-protection.md)

## What it is

**Push protection** is secret scanning applied at push time: when a push contains a detected secret, GitHub blocks it and tells you where the secret is, before it enters the repository.

## Why you need it

- Preventing a leak is far cheaper than rotating credentials and rewriting history.
- The block message points at the exact file and line to fix.
- It protects every contributor, including first-time ones.

## Practical Example

1. Enable it under **Settings → Code security → Push protection** (for public repositories it is available by default for supported secrets).
2. Try pushing a commit that contains a fake test secret in a throwaway repository and read the block message.
3. Remove the secret from the commit — amend or rebase so it is not in any commit being pushed — and push again.
4. Only bypass the block, with a written reason, when you are certain the value is not a real secret, if your settings allow bypassing.

## Commands

```bash
# Fix the file, then fold the fix into the offending commit
git add path/to/file
git commit --amend --no-edit
git push
```

If the secret is in an older commit, use interactive rebase to edit that commit, or reset and recommit cleanly. Never force-push shared history without coordinating with your team.

## Try it on GitHub

➡ [Open this guide repository's code security settings area via its Security tab](https://github.com/mubarak-saeed/git-github-guide-ar-en/security)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Bypassing the block for a real secret | The secret becomes public history. Remove it and rotate it if it ever left your machine. |
| Fixing only the latest commit | Push protection scans every commit in the push; clean each one that contains the secret. |
| Turning push protection off after one false positive | Use the bypass-with-reason flow for that case instead of disabling protection for everyone. |

## Exercise

1. Confirm push protection is enabled on a repository you own.
2. In a test repository, push a clearly fake secret and observe the block.
3. Remove it by amending and push successfully.

## Official References

- [About push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection)
- [Enabling push protection for your repository](https://docs.github.com/en/code-security/secret-scanning/enabling-secret-scanning-features/enabling-push-protection-for-your-repository)
- [Working with push protection from the command line](https://docs.github.com/en/code-security/secret-scanning/using-advanced-secret-scanning-and-push-protection-features/working-with-push-protection-from-the-command-line)

---

[⬅ Previous: Secret Scanning](50-secret-scanning.md) · [Index](README.md) · [Next: Dependency Graph ➡](52-dependency-graph.md)
