# Lesson 81: SSO / SAML / OIDC

[النسخة العربية](../../ar/github/81-sso-saml-and-oidc.md)

## What it is

Single sign-on (SSO) lets people authenticate to GitHub through your identity provider (IdP), such as Microsoft Entra ID, Okta, or Google Workspace. Organizations can require **SAML** SSO; enterprises can use SAML or **OIDC**. Members still have GitHub accounts, but access to the organization or enterprise requires an active IdP session, so disabling someone in the IdP cuts their access. Provisioning accounts and teams is a separate job, handled by SCIM where available.

## Why you need it

- One login and one place to disable access when someone leaves.
- Enforce your company's MFA and conditional-access policies.
- Meet enterprise security and compliance requirements.

## Practical Example

1. Choose the IdP and create the GitHub application there, exchanging the metadata or endpoints GitHub asks for.
2. In the organization or enterprise security settings, configure SAML (or OIDC for enterprise) and test with your own account first.
3. Download and store the recovery codes somewhere safe — they are your way back in if the IdP breaks.
4. Require SSO enforcement only after owners have successfully signed in through the IdP.
5. Remind members to authorize their personal access tokens and SSH keys for SSO, or API and Git access will fail.

## Commands and UI Steps

UI steps: `Organization → Settings → Authentication security → SAML single sign-on` (enterprise: `Enterprise → Settings → Authentication security`). Key terms:

```text
IdP        your identity provider (Entra ID, Okta, ...)
SAML/OIDC  the protocol GitHub and the IdP use to exchange sign-in
SCIM       separate protocol that provisions users and teams
Enforce    members must have an IdP session to reach the organization
```

## Try it on GitHub

For your organization, replace `OWNER` in `https://github.com/organizations/OWNER/settings/security`. Availability depends on plan: organization SAML and enterprise SAML/OIDC are paid-plan features — confirm on the official pages below.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Enforcing SSO before testing | A misconfigured IdP can lock out every owner. Test first, keep recovery codes, then enforce. |
| Forgetting token and key authorization | Web sign-in works while API calls fail until each token or key is authorized for SSO. |
| Confusing SSO with provisioning | SSO authenticates; it does not create accounts or teams. That is SCIM's role. |

## Exercise

Write a rollout checklist for enabling SAML SSO on a 20-person organization, including testing, recovery codes, enforcement timing, and what members must do with their tokens.

## Official References

- [GitHub Docs: About SAML single sign-on for organizations](https://docs.github.com/en/organizations/managing-saml-single-sign-on-for-your-organization/about-saml-single-sign-on-for-organizations)
- [GitHub Docs: About SAML for enterprise IAM](https://docs.github.com/en/enterprise-cloud@latest/admin/identity-and-access-management/using-saml-for-enterprise-iam/about-saml-for-enterprise-iam)
- [GitHub Docs: About OIDC for enterprise IAM](https://docs.github.com/en/enterprise-cloud@latest/admin/identity-and-access-management/using-oidc-for-enterprise-iam/about-oidc-for-enterprise-iam)

---

[⬅ Previous: Audit Log](80-audit-log.md) · [Index](README.md) · [Next: IP Allow List ➡](82-ip-allow-list.md)
