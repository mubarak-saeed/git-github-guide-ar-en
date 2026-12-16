# Lesson 80: Audit Log

[النسخة العربية](../../ar/github/80-audit-log.md)

## What it is

The audit log records security-relevant actions in an organization or enterprise: member invitations, permission changes, repository creation or deletion, app installations, and settings changes — who did it, when, and from where. Your personal account has a smaller **security log** for sign-ins and token activity. Enterprises can also stream audit events to external systems for long-term retention and alerting.

## Why you need it

- Investigate incidents with facts instead of memory.
- Prove who changed access, and when, for compliance.
- Spot risky changes, such as a new owner or a disabled protection rule.

## Practical Example

1. As an organization owner, open **Settings → Audit log**.
2. Filter by actor, action, or date to narrow the events.
3. Open an event to see its details, including the target repository or member.
4. Export results when you need to share or archive them; check the retention window in the docs, because searchable history is limited.
5. For an enterprise, configure audit log streaming to your logging platform so records outlive the built-in window.

## Commands and UI Steps

UI steps: `Organization → Settings → Audit log`, with filters such as `actor:USERNAME` or `action:repo.destroy`. Personal account: `Settings → Security log`.

## Try it on GitHub

Your own security log is at [github.com/settings/security-log](https://github.com/settings/security-log). For an organization, replace `OWNER` in `https://github.com/organizations/OWNER/settings/audit-log`.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Looking in the wrong log | Repository events, organization audit log, enterprise audit log, and personal security log are different places. |
| Assuming infinite retention | Searchable history is limited. Stream or export if compliance needs years of records. |
| Only reading it after an incident | Review sensitive actions regularly, or alert on them through streaming. |

## Exercise

Open your personal security log and identify your most recent sign-in and any token or key events. Then list three organization actions you would want an alert for.

## Official References

- [GitHub Docs: Reviewing the audit log for your organization](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization)
- [GitHub Docs: About your security log](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/reviewing-your-security-log)

---

[⬅ Previous: Auto-merge](79-auto-merge.md) · [Index](README.md) · [Next: SSO / SAML / OIDC ➡](81-sso-saml-and-oidc.md)
