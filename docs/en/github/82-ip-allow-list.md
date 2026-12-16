# Lesson 82: IP Allow List

[النسخة العربية](../../ar/github/82-ip-allow-list.md)

## What it is

An IP allow list restricts access to an organization or enterprise to approved IP addresses or CIDR ranges — your office network or VPN exit points. Requests from other addresses are denied for the web interface, API, and Git operations. It is a network-level control that complements SSO and MFA; it does not replace them.

## Why you need it

- Ensure company code is only reachable from managed networks.
- Satisfy compliance rules about where data can be accessed from.
- Reduce the value of a stolen password or token used from elsewhere.

## Practical Example

1. Collect the exact public IP ranges of your offices and VPN gateways; confirm whether they are static.
2. Add the ranges in the organization or enterprise security settings, with a description for each.
3. Test from an allowed network and from outside it before enforcing.
4. Decide how GitHub-hosted Actions runners and installed GitHub Apps are treated, since they do not come from your network.
5. Document who updates the list when office IPs change, and keep an owner able to reach GitHub to fix mistakes.

## Commands and UI Steps

UI steps: `Organization → Settings → Authentication security → IP allow list → Add IP address`. Entries use CIDR notation:

```text
203.0.113.10/32    a single address
198.51.100.0/24    a range of 256 addresses
```

(These are documentation example ranges — replace them with your real ones.)

## Try it on GitHub

For your organization, replace `OWNER` in `https://github.com/organizations/OWNER/settings/security` and find the IP allow list section. This is a paid-plan feature; check the official page for your plan.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Enforcing before adding your current address | You can lock yourself out. Add and verify ranges first, ideally with a second owner on another network. |
| Dynamic home IPs | Residential addresses change. Route people through a VPN with stable exits instead of listing homes. |
| Forgetting automation | CI runners, webhooks, and apps originate outside your ranges; plan their access explicitly. |

## Exercise

Draft an allow list for a company with one office (`/24`) and a VPN gateway (`/32`). Note what breaks for a developer working from home and how you would handle it.

## Official References

- [GitHub Docs: Managing allowed IP addresses for your organization](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-allowed-ip-addresses-for-your-organization)
- [GitHub Docs: Managing allowed IP addresses for your enterprise](https://docs.github.com/en/enterprise-cloud@latest/admin/configuring-settings/configuring-security-settings-for-your-enterprise/managing-allowed-ip-addresses-for-your-enterprise)

---

[⬅ Previous: SSO / SAML / OIDC](81-sso-saml-and-oidc.md) · [Index](README.md) · [Next: Custom Properties ➡](83-custom-properties.md)
