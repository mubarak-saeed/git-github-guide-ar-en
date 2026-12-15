# Lesson 62: SSH Keys

[النسخة العربية](../../ar/git/62-ssh-keys.md)

## What it is

An SSH key pair is two matched files:

- A **private key** (`~/.ssh/id_ed25519`) that stays on your machine and is never shared.
- A **public key** (`~/.ssh/id_ed25519.pub`) that you give to services such as GitHub.

When you connect, GitHub challenges your machine to prove it holds the private key matching a registered public key — no password is typed or sent. This is the standard way to clone, fetch, and push over SSH, using URLs like `git@github.com:owner/repository.git`.

```mermaid
flowchart LR
    A["ssh-keygen"] --> B["Private key<br/>stays on your machine"]
    A --> C["Public key<br/>added to GitHub"]
    B --> D["git push over SSH"]
    C --> E["GitHub verifies<br/>the proof"]
    D --> E
```

## Why you need it

- **No password prompts:** after setup, `git push` and `git pull` just work.
- **Stronger than passwords:** GitHub does not accept your account password for Git operations over HTTPS anyway; SSH keys (or tokens, Lesson 63) are the way in.
- **Per-machine control:** one key per computer, each revocable on its own if a machine is lost.
- **Signing too:** the same key type can sign commits and tags (Lesson 61).

## Practical Example

1. Generate a key pair on your own machine. Use your GitHub email as the comment, and set a passphrase when prompted — it encrypts the private key file:

   ```bash
   ssh-keygen -t ed25519 -C "you@example.com"
   ```

   Accept the default location (`~/.ssh/id_ed25519`) unless you already have a key there and need a separate one.

2. Start the SSH agent and load the key, so you type the passphrase once per session instead of on every push:

   ```bash
   eval "$(ssh-agent -s)"
   ssh-add ~/.ssh/id_ed25519
   ssh-add -l
   ```

   On macOS, `ssh-add --apple-use-keychain ~/.ssh/id_ed25519` also stores the passphrase in the Keychain. On Windows, use the built-in OpenSSH Authentication Agent service from Git for Windows / Windows Settings.

3. Copy the **public** key and add it to GitHub:

   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```

   In GitHub: **Settings → SSH and GPG keys → New SSH key**, give it a title naming the machine, keep the type as **Authentication Key**, and paste the public key.

4. Test the connection:

   ```bash
   ssh -T git@github.com
   ```

   The first time, SSH asks you to confirm GitHub's host key fingerprint — compare it with the fingerprints published in GitHub Docs before accepting. A successful test greets you by username and notes that GitHub does not provide shell access.

5. Clone with the SSH URL, or switch an existing repository from HTTPS to SSH:

   ```bash
   git clone git@github.com:owner/repository.git

   # Existing repository
   git remote set-url origin git@github.com:owner/repository.git
   git remote -v
   ```

### Multiple accounts or keys: `~/.ssh/config`

When you have separate keys (for example personal and work GitHub accounts), describe them in `~/.ssh/config`:

```text
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519
  IdentitiesOnly yes

Host github-work
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_work
  IdentitiesOnly yes
```

Then clone work repositories with `git@github-work:owner/repository.git`, and SSH picks the right key. You can inspect what SSH resolved without connecting: `ssh -G github-work`.

## Commands

```bash
# Generate a key pair (run on your own machine)
ssh-keygen -t ed25519 -C "you@example.com"

# Load the key into the agent and list loaded keys
ssh-add ~/.ssh/id_ed25519
ssh-add -l

# Show the public key to paste into GitHub
cat ~/.ssh/id_ed25519.pub

# Show the key fingerprint
ssh-keygen -lf ~/.ssh/id_ed25519.pub

# Test the GitHub connection
ssh -T git@github.com

# Switch a repository remote to SSH
git remote set-url origin git@github.com:owner/repository.git
```

## Common Mistakes

- **Sharing the private key:** only the `.pub` file ever leaves your machine. If the private key leaks, delete that key from GitHub immediately and generate a new pair.
- **Pasting the private key into GitHub:** GitHub rejects it, but treat the incident seriously — generate a fresh pair anyway.
- **Loose file permissions:** SSH refuses keys that other users can read. On Linux/macOS: `chmod 700 ~/.ssh` and `chmod 600 ~/.ssh/id_ed25519`.
- **Still using the HTTPS remote:** the key is fine, but the repository URL decides the protocol. Check `git remote -v` and switch with `git remote set-url`.
- **Skipping the passphrase:** without one, anyone who copies the file owns your access. With the agent, the passphrase costs you one prompt per session.
- **One key copied to every machine:** generate a separate key per machine so losing one laptop means revoking one key, not all of them.
- **Blindly accepting host key prompts:** the fingerprint check on first connection is what stops a man-in-the-middle. Verify it against GitHub's published fingerprints.

## Exercise

1. Generate an Ed25519 key pair on your machine with a passphrase, and look at both files in `~/.ssh` — note which one is safe to share.
2. Load the key into the agent and confirm it with `ssh-add -l`.
3. Add the public key to your GitHub account as an Authentication Key, then run `ssh -T git@github.com`.
4. Clone one of your repositories with its SSH URL, or switch an existing clone's remote to SSH and run `git fetch` to prove it works.
5. Print your key's fingerprint with `ssh-keygen -lf` and find the same fingerprint in GitHub's SSH keys settings.

## Official References

This lesson follows the official Git documentation:

- [GitHub Docs: Generating a new SSH key and adding it to the ssh-agent](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)
- [GitHub Docs: Adding a new SSH key to your GitHub account](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)
- [GitHub Docs: Testing your SSH connection](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection)
- [Git documentation: git-config (`core.sshCommand`)](https://git-scm.com/docs/git-config)

---

[Previous: Signing Commits and Tags](61-signing-commits-and-tags.md) · [Index](README.md) · [Next: Credential Helpers](63-credential-helpers.md)
