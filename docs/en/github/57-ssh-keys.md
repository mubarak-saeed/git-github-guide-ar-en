# Lesson 57: SSH Keys

[النسخة العربية](../../ar/github/57-ssh-keys.md)

## What it is

An **SSH key pair** lets you authenticate to GitHub over SSH without a password or token: you keep the private key on your computer and add the public key to your GitHub account.

## Why you need it

- No password typing for `git clone`, `fetch`, and `push` over SSH.
- Each device can have its own key, which you can revoke individually if a device is lost.
- The private key never leaves your machine.

## Practical Example

1. Generate a key pair with the command below, using your GitHub email, and set a passphrase.
2. Copy the **public** key (the `.pub` file) and add it under **Settings → SSH and GPG keys → New SSH key**.
3. Test the connection, then clone a repository using its SSH URL.
4. For an existing clone, switch its remote from HTTPS to SSH with `git remote set-url`.

## Commands

```bash
# Generate an Ed25519 key pair
ssh-keygen -t ed25519 -C "you@example.com"

# Show the public key to copy into GitHub settings
cat ~/.ssh/id_ed25519.pub

# Test the connection
ssh -T git@github.com

# Clone this guide over SSH
git clone git@github.com:mubarak-saeed/git-github-guide-ar-en.git

# Or switch an existing clone's remote
git remote set-url origin git@github.com:OWNER/REPO.git
```

## Try it on GitHub

➡ [Add a new SSH key to your account](https://github.com/settings/ssh/new)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Sharing or committing the private key | Only the `.pub` public key goes to GitHub. Treat the private key like a password. |
| Using one key on every device | Generate a separate key per device so you can revoke just the lost one. |
| Skipping the passphrase | A passphrase protects the key if your disk is copied; use an SSH agent so you type it once per session. |

## Exercise

1. Generate an Ed25519 key pair with a passphrase.
2. Add the public key to GitHub and run `ssh -T git@github.com`.
3. Clone this guide's repository over SSH.

## Official References

- [About SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/about-ssh)
- [Generating a new SSH key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)
- [Adding a new SSH key to your GitHub account](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)
- [Testing your SSH connection](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection)

---

[⬅ Previous: Fine-grained Tokens](56-fine-grained-tokens.md) · [Index](README.md) · [Next: Commit Signing ➡](58-commit-signing.md)
