# Lesson 58: Commit Signing

[النسخة العربية](../../ar/github/58-commit-signing.md)

## What it is

**Commit signing** cryptographically signs your commits (and tags) with a GPG, SSH, or S/MIME key. GitHub verifies the signature and shows a **Verified** badge, proving the commit really came from the key holder.

## Why you need it

- It protects against impersonation: anyone can set any author name and email in Git.
- Maintainers and organizations can require signed commits on protected branches.
- SSH signing reuses the key from the previous lesson, with no extra tooling.

## Practical Example

1. Add your public key to GitHub as a **signing key** under **Settings → SSH and GPG keys** (an SSH authentication key must be added again as a signing key, or use a dedicated one).
2. Tell Git to sign with it using the configuration below.
3. Make a commit and push it; open the commit on GitHub and look for the **Verified** badge.
4. Optionally enable vigilant mode in settings so unsigned commits claiming your identity are flagged.

## Commands

```bash
# Sign commits with your SSH key
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub
git config --global commit.gpgsign true

# Commit (signed automatically) and verify locally
git commit -m "Signed commit"
git log --show-signature -1
```

For GPG instead, generate a key with `gpg --full-generate-key`, add the public key to GitHub, and set `user.signingkey` to its key ID.

## Try it on GitHub

➡ [Manage your SSH and GPG signing keys](https://github.com/settings/keys)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Signing with an email that is not on your GitHub account | GitHub marks it unverified. Use a key whose email matches a verified account email. |
| Adding the key only as an authentication key | SSH signing needs the key registered as a signing key too. |
| Losing the private key with no backup plan | Keep an encrypted backup, or be ready to generate a new key and update settings. |

## Exercise

1. Configure SSH commit signing locally.
2. Push a signed commit to a test repository and find the Verified badge.
3. Run `git log --show-signature -1` and read the output.

## Official References

- [About commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification)
- [Signing commits](https://docs.github.com/en/authentication/managing-commit-signature-verification/signing-commits)
- [Telling Git about your signing key](https://docs.github.com/en/authentication/managing-commit-signature-verification/telling-git-about-your-signing-key)

---

[⬅ Previous: SSH Keys](57-ssh-keys.md) · [Index](README.md) · [Next: Two-factor Authentication ➡](59-two-factor-authentication.md)
