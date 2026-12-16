# Lesson 73: Organizations

[النسخة العربية](../../ar/github/73-organizations.md)

## What it is

An organization is a shared account that owns repositories, teams, and settings for a group — a company, a school, or an open-source project. Unlike a personal account, it has **owners** who administer it, **members** who collaborate, and optionally **billing managers**. Repositories belong to the organization, so they survive individual people leaving.

## Why you need it

- Keep company or community code under shared, transferable ownership.
- Apply one set of policies — base permissions, security settings, billing — to many repositories.
- Use teams, audit logs, and SSO features that personal accounts do not have.

## Practical Example

1. Create the organization and choose its plan; the name becomes part of every repository URL, so pick it carefully.
2. Add at least two owners so the organization is never locked to one person.
3. Set the **base permission** for members — `Read` is a safe default — and grant more through teams.
4. Create or transfer a repository into the organization.
5. Review member privileges: who can create repositories, fork private ones, or change visibility.

## Commands and UI Steps

UI steps: `github.com/organizations/new` → name and contact email → invite members. Afterwards: `Organization → Settings → Member privileges` for base permissions, and `Organization → People` to manage owners and members.

## Try it on GitHub

Start at [github.com/organizations/new](https://github.com/organizations/new). For an existing organization, replace `OWNER` in `https://github.com/orgs/OWNER/repositories` and `https://github.com/organizations/OWNER/settings/profile`.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Keeping company code in a personal account | When that person leaves, ownership and access become a negotiation. Use an organization from the start. |
| One single owner | If that account is lost, so is control. Always keep at least two owners. |
| Base permission set to Write or Admin | Everyone gets that access to every repository. Start with Read and add teams. |

## Exercise

Sketch an organization for a small team: list its owners, base permission, and three repositories. If you can, create a free test organization and set its base permission to Read.

## Official References

- [GitHub Docs: About organizations](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations)
- [GitHub Docs: Creating a new organization from scratch](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/creating-a-new-organization-from-scratch)
- [GitHub Docs: Setting base permissions for an organization](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/setting-base-permissions-for-an-organization)

---

[⬅ Previous: Models & MCP](72-models-and-mcp.md) · [Index](README.md) · [Next: Teams ➡](74-teams.md)
