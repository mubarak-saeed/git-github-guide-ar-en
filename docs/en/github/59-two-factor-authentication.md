# Lesson 59: Two-factor Authentication

[النسخة العربية](../../ar/github/59-two-factor-authentication.md)

## What it is

**Two-factor authentication (2FA)** adds a second proof of identity at sign-in — an authenticator app code, a passkey, a security key, or (where available) an SMS code — on top of your password.

## Why you need it

- A stolen or reused password alone no longer opens your account.
- It protects everything your account can reach: code, tokens, and organizations.
- GitHub requires 2FA for many contributors, so enabling it early avoids surprises.

## Practical Example

1. Go to **Settings → Password and authentication → Two-factor authentication → Enable**.
2. Choose an authenticator app (recommended) and scan the QR code; confirm with the 6-digit code.
3. Save the **recovery codes** in a password manager or printed copy — they are your way back in if you lose the device.
4. Optionally add a passkey or security key as an additional method, then sign out and back in to test.

## UI Steps

1. **Settings → Password and authentication** → enable **Two-factor authentication**.
2. Set up an authenticator app and confirm the code.
3. Download and safely store recovery codes.
4. Add a second method (passkey or security key) if available.

## Try it on GitHub

➡ [Open your account security settings](https://github.com/settings/security)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Not saving recovery codes | Losing your phone without them can lock you out of your account. |
| Storing recovery codes in the same place as your password only | Keep an offline or separately secured copy. |
| Relying on SMS when an app or passkey is available | Authenticator apps and passkeys are stronger and work without mobile signal. |

## Exercise

1. Enable 2FA with an authenticator app.
2. Store the recovery codes in two safe places.
3. Sign out and sign back in using the second factor.

## Official References

- [About two-factor authentication](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/about-two-factor-authentication)
- [Configuring two-factor authentication](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication)
- [Accessing GitHub using two-factor authentication](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/accessing-github-using-two-factor-authentication)

---

[⬅ Previous: Commit Signing](58-commit-signing.md) · [Index](README.md) · [Next: Codespaces ➡](60-codespaces.md)
