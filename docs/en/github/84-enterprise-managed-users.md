# Lesson 84: Enterprise Managed Users

[النسخة العربية](../../ar/github/84-enterprise-managed-users.md)

## What it is

Enterprise Managed Users (EMU) is an enterprise model where the company provisions and controls the GitHub accounts themselves through its identity provider, using SCIM for provisioning and SAML or OIDC for sign-in. Managed accounts can only work inside the enterprise: they cannot create public content or collaborate with outside repositories, and their usernames carry an enterprise suffix. It is a decision made when the enterprise is created; moving an existing enterprise to EMU means migrating to a new enterprise account.

## Why you need it

- Full lifecycle control: accounts appear and disappear with IdP changes.
- Prevent accidental public leaks from company accounts.
- One identity story for auditors: company accounts, company rules.

## Practical Example

1. Decide early: compare EMU with an enterprise using personal accounts plus SSO, especially if developers contribute to open source.
2. Choose a supported IdP and configure one application for both authentication (SAML/OIDC) and provisioning (SCIM).
3. Provision a pilot group and verify usernames, team sync from IdP groups, and repository access.
4. Train developers that managed accounts cannot fork or contribute outside; open-source work needs a separate personal account.
5. Roll out organization by organization, watching audit logs for provisioning errors.

## Commands and UI Steps

There is no per-repository switch; EMU is configured at enterprise creation and in the IdP:

```text
IdP (SCIM)  → creates/updates/disables managed user accounts
IdP (SAML/OIDC) → sign-in for those accounts
Managed user → private/internal enterprise repositories only
```

## Try it on GitHub

EMU is an enterprise feature, so there is nothing to open in this repository. Compare the models in the official guide linked below, and note the restrictions list before recommending it.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Choosing EMU, then needing public collaboration | Managed accounts cannot contribute outside the enterprise. Developers will need separate personal accounts for open source. |
| Assuming it can be switched on later | Adopting EMU for an existing enterprise requires migration to a new enterprise account. Decide before building. |
| Weak IdP hygiene | The IdP becomes the source of truth for access; stale groups there become stale access on GitHub. |

## Exercise

Write a short comparison for a 200-person company: EMU versus personal accounts with enforced SSO, covering open-source contribution, offboarding, and migration effort. End with a recommendation.

## Official References

- [GitHub Docs: About Enterprise Managed Users](https://docs.github.com/en/enterprise-cloud@latest/admin/concepts/identity-and-access-management/enterprise-managed-users)
- [GitHub Docs: Choosing an enterprise type for GitHub Enterprise Cloud](https://docs.github.com/en/enterprise-cloud@latest/admin/concepts/enterprise-fundamentals/choose-an-enterprise-type)
- [GitHub Docs: Abilities and restrictions of managed user accounts](https://docs.github.com/en/enterprise-cloud@latest/admin/managing-iam/understanding-iam-for-enterprises/abilities-and-restrictions-of-managed-user-accounts)

---

[⬅ Previous: Custom Properties](83-custom-properties.md) · [Index](README.md) · [Next: GitHub Classroom ➡](85-github-classroom.md)
