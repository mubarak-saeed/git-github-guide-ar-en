# Lesson 61: Signing Commits and Tags

[النسخة العربية](../../ar/git/61-signing-commits-and-tags.md)

## What it is

Anyone can put any name and email in `user.name` and `user.email` — Git does not check them. Signing attaches a cryptographic signature, made with a private key only you hold, to a commit or an annotated tag. Others can verify that the signature matches your public key, proving the commit really came from the key's owner and was not altered afterwards.

Git supports two signing formats in everyday use:

- **OpenPGP (GPG)** — the traditional option.
- **SSH** — sign with the same kind of key you use to push (Lesson 62); simpler to set up.

On GitHub, correctly signed commits and tags display a **Verified** badge.

```mermaid
flowchart LR
    A["Your private key"] --> B["Sign the commit"]
    B --> C["Commit carries<br/>the signature"]
    C --> D["Anyone with your<br/>public key can verify"]
    D --> E["GitHub shows<br/>Verified"]
```

Signing is not encryption: the commit content stays fully readable. It proves origin and integrity, nothing more.

## Why you need it

- **Trust in the history:** teammates and users can confirm a release tag or a sensitive commit really came from you.
- **Protection against impersonation:** a forged author name is trivial; a forged signature is not.
- **Required by some projects:** certain repositories and employers only accept signed commits, enforced by branch protection.

## Practical Example: Signing with an SSH Key

1. You need an SSH key pair (Lesson 62). For signing, GitHub also needs the **public** key registered as a *signing* key: in GitHub, go to **Settings → SSH and GPG keys → New SSH key**, choose key type **Signing Key**, and paste the contents of your `.pub` file. (The same public key can be added twice: once for authentication, once for signing.)

2. Tell Git to sign with SSH and which key to use:

   ```bash
   git config --global gpg.format ssh
   git config --global user.signingkey ~/.ssh/id_ed25519.pub
   ```

   Pointing at the `.pub` file works when the private key is loaded in your SSH agent; pointing at the private key file also works. Never share or commit the private key.

3. Sign one commit explicitly, or turn signing on for everything:

   ```bash
   git commit -S -m "feat: add signed feature"

   # Or sign every commit and annotated tag automatically
   git config --global commit.gpgsign true
   git config --global tag.gpgsign true
   ```

4. Sign a release tag:

   ```bash
   git tag -s v1.0.0 -m "Release 1.0.0"
   ```

   Only annotated tags can be signed; lightweight tags have nowhere to store a signature.

5. Verify locally. For SSH signatures Git needs an *allowed signers* file listing which key belongs to which identity:

   ```bash
   echo "you@example.com $(cat ~/.ssh/id_ed25519.pub)" > ~/.ssh/allowed_signers
   git config --global gpg.ssh.allowedSignersFile ~/.ssh/allowed_signers

   git log -1 --show-signature
   git verify-commit HEAD
   git verify-tag v1.0.0
   ```

   A good signature prints a line like:

   ```text
   Good "git" signature for you@example.com with ED25519 key SHA256:...
   ```

   For a compact view across history, `git log --format='%h %G? %GS %s'` shows `G` for a good signature, with the signer's identity.

## The GPG Variant

If your project uses OpenPGP instead:

```bash
# List your secret keys and copy the long key ID
gpg --list-secret-keys --keyid-format=long

git config --global gpg.format openpgp
git config --global user.signingkey <YOUR-KEY-ID>
git config --global commit.gpgsign true
```

Add the corresponding public key to GitHub under **Settings → SSH and GPG keys → New GPG key**. The email on the key must match the commit's author email, or GitHub will not show **Verified**.

## Commands

```bash
# Choose the signing format and key
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub

# Sign everything automatically
git config --global commit.gpgsign true
git config --global tag.gpgsign true

# Sign a single commit / annotated tag
git commit -S -m "feat: ..."
git tag -s v1.0.0 -m "Release 1.0.0"

# Verify
git log --show-signature
git verify-commit HEAD
git verify-tag v1.0.0
```

## Common Mistakes

- **Registering the key for authentication only:** on GitHub, a key added as an *Authentication Key* does not verify signatures. Add it again as a *Signing Key* (or add the GPG public key).
- **Email mismatch:** the key's identity and the commit author email must line up, otherwise the signature verifies cryptographically but GitHub does not mark it **Verified**.
- **Signing with a key whose private half is unavailable:** if the agent does not hold the key and Git cannot read it, commits fail. Load it with `ssh-add` (Lesson 62) or point `user.signingkey` at the private key file.
- **Trying to sign a lightweight tag:** `git tag v1.0.0` creates no tag object to sign. Use `git tag -s` (implies annotated) with `-m`.
- **Losing the private key:** old signatures still verify against the public key, but you cannot sign new commits until you register a new key. Back up keys securely and revoke lost ones on GitHub.
- **Expecting signing to hide content or prove the code is good:** it proves who signed and that nothing changed since — not that the change is correct or safe.

## Exercise

1. Using your SSH key from Lesson 62, configure `gpg.format ssh` and `user.signingkey` in a practice project (local config is fine).
2. Create a signed commit with `git commit -S` and a signed tag with `git tag -s v0.1.0 -m "first signed release"`.
3. Create an allowed signers file, configure `gpg.ssh.allowedSignersFile`, and verify both with `git verify-commit HEAD` and `git verify-tag v0.1.0`.
4. Run `git log --format='%h %G? %GS %s'` and identify the signature status column.
5. If you use GitHub, add your public key as a Signing Key, push the practice repository, and look for the **Verified** badge.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-commit (`-S`)](https://git-scm.com/docs/git-commit)
- [Git documentation: git-tag (`-s`, `-v`)](https://git-scm.com/docs/git-tag)
- [Git documentation: git-config (`gpg.format`, `user.signingkey`)](https://git-scm.com/docs/git-config)
- [GitHub Docs: Signing commits](https://docs.github.com/en/authentication/managing-commit-signature-verification/signing-commits)
- [GitHub Docs: About commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification)

---

[Previous: Directory-Specific Configuration — Conditional Includes](60-directory-specific-configuration.md) · [Index](README.md) · [Next: SSH Keys](62-ssh-keys.md)
