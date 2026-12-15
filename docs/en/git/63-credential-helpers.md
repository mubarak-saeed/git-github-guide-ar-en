# Lesson 63: Credential Helpers

[النسخة العربية](../../ar/git/63-credential-helpers.md)

## What it is

When you clone or push over **HTTPS**, Git needs a username and a credential — for GitHub, that credential is a personal access token, not your account password. A credential helper is a program Git calls to store and retrieve those credentials, so you type the token once instead of on every push.

Git talks to the helper with three actions:

```mermaid
flowchart TD
    A["Git needs credentials<br/>for https://github.com"] --> B["helper: get"]
    B -->|"found"| C["Use them"]
    B -->|"not found"| D["Prompt you"]
    D --> E{"Login succeeded?"}
    E -->|"Yes"| F["helper: store"]
    E -->|"No"| G["helper: erase"]
```

With SSH remotes (Lesson 62) you do not need credential helpers at all; they exist for the HTTPS workflow.

## Why you need it

- **Type the token once:** no repeated pasting of a long personal access token.
- **Safer storage:** good helpers keep credentials in your operating system's keychain instead of a plain file.
- **Per-host control:** different credentials for GitHub, a company server, and so on.

## Choosing a Helper

| Helper | Platform | Storage |
|---|---|---|
| `manager` (Git Credential Manager) | Windows, macOS, Linux | OS credential store; handles GitHub sign-in in the browser |
| `osxkeychain` | macOS | macOS Keychain |
| `libsecret` | Linux (GNOME) | GNOME Keyring |
| `cache` | Linux/macOS | Memory only, for a limited time |
| `store` | Any | **Plain text file** (`~/.git-credentials`) — avoid |

Git Credential Manager (`manager`) is the recommended default where available; it is bundled with Git for Windows and installable on macOS and Linux.

## Practical Example

1. Configure a helper. Pick the line for your system:

   ```bash
   # Git Credential Manager (recommended, cross-platform)
   git config --global credential.helper manager

   # macOS Keychain
   git config --global credential.helper osxkeychain

   # Linux: memory cache for one hour
   git config --global credential.helper "cache --timeout=3600"
   ```

2. Use an HTTPS remote as usual:

   ```bash
   git clone https://github.com/owner/repository.git
   ```

   The first time, Git prompts for your username and token (or Git Credential Manager opens the browser sign-in). On success it calls the helper's `store` action; later pushes call `get` and stay silent.

3. Verify what is configured:

   ```bash
   git config --get credential.helper
   ```

4. To forget a stored credential — for example after revoking a token — ask Git to reject it, which calls the helper's `erase` action:

   ```bash
   printf 'protocol=https\nhost=github.com\n' | git credential reject
   ```

   The next HTTPS operation prompts again, and you can enter the new token.

### Per-host helpers

You can scope a helper to one host, which is useful when different servers need different handling:

```bash
git config --global credential.https://github.com.helper manager
```

Setting `credential.helper` to an empty value resets the list of helpers, which matters when a system-wide config already defines one you want to replace rather than add to:

```bash
git config --global credential.helper ""
git config --global --add credential.helper manager
```

## Commands

```bash
# Configure a helper
git config --global credential.helper manager
git config --global credential.helper osxkeychain
git config --global credential.helper "cache --timeout=3600"

# Scope a helper to one host
git config --global credential.https://github.com.helper manager

# Inspect the current setting
git config --get credential.helper

# Forget stored credentials for a host
printf 'protocol=https\nhost=github.com\n' | git credential reject

# See what Git would use, without changing anything
printf 'protocol=https\nhost=github.com\n' | git credential fill
```

Note that `git credential fill` prints the credential it found, including the token — do not run it on a shared screen or paste its output anywhere.

## Common Mistakes

- **Using the `store` helper:** it writes credentials in plain text to `~/.git-credentials`. Anyone or any program that reads that file owns your token. Prefer `manager`, `osxkeychain`, `libsecret`, or `cache`.
- **Embedding the token in the remote URL:** `https://user:TOKEN@github.com/...` leaves the secret in `.git/config` and in shell history. Let a helper store it instead.
- **Typing your GitHub password:** GitHub requires a personal access token (or browser sign-in via Git Credential Manager) for HTTPS Git operations; the account password is rejected.
- **Blaming the helper for an expired token:** when pushes suddenly start failing with authentication errors, the token probably expired or was revoked. Reject the stored credential and enter a fresh token.
- **Stacking helpers unintentionally:** multiple `credential.helper` values accumulate; Git asks each in turn. Use an empty value first when you mean to replace, not add.
- **Sharing `git credential fill` output:** it contains the actual secret. Treat it like the token itself.

## Exercise

1. Check whether you already have a helper: `git config --get credential.helper`.
2. Configure the recommended helper for your operating system.
3. Clone or fetch one of your repositories over HTTPS, enter your token when prompted, then run `git fetch` again and confirm you are not prompted a second time.
4. Forget the stored credential with `git credential reject` for `github.com`, fetch again, and observe the prompt return.
5. Decide for your main machine: SSH keys (Lesson 62) or HTTPS with a helper — and note why.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: gitcredentials](https://git-scm.com/docs/gitcredentials)
- [Git documentation: git-credential](https://git-scm.com/docs/git-credential)
- [Git documentation: git-credential-cache](https://git-scm.com/docs/git-credential-cache)
- [Git documentation: git-credential-store](https://git-scm.com/docs/git-credential-store)
- [GitHub Docs: Caching your GitHub credentials in Git](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git)

---

[Previous: SSH Keys](62-ssh-keys.md) · [Index](README.md) · [Next: Git LFS](64-git-lfs.md)
