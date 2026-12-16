# Lesson 74: Teams

[النسخة العربية](../../ar/github/74-teams.md)

## What it is

A team is a named group of organization members, such as `@your-org/backend`. You grant a team access to repositories once, mention it in issues and pull requests, and require its review through CODEOWNERS. Teams can be nested: a parent team such as `engineering` can contain child teams such as `backend` and `frontend`, and children inherit the parent's repository access.

## Why you need it

- Grant and revoke repository access for a whole group at once.
- Route reviews to the right people with `@org/team` mentions and CODEOWNERS.
- Mirror your real structure, including nested groups.

## Practical Example

1. In the organization, open **Teams → New team**.
2. Name it for its responsibility, for example `backend`, and choose a parent team if it belongs under a larger group.
3. Add members and at least one **team maintainer** who can manage membership.
4. Give the team access to specific repositories with the lowest role that works, such as Write for contributors and Maintain for leads.
5. Reference the team in a `CODEOWNERS` file so its members are requested for review automatically.

## Commands and UI Steps

UI steps: `Organization → Teams → New team → members → Repositories → Add repository`. In CODEOWNERS:

```text
# .github/CODEOWNERS
/src/api/   @OWNER/backend
/docs/      @OWNER/docs-team
```

## Try it on GitHub

Replace `OWNER` with your organization in `https://github.com/orgs/OWNER/teams`. In this repository, check whether a [CODEOWNERS file](https://github.com/mubarak-saeed/git-github-guide-ar-en/blob/main/.github/CODEOWNERS) exists and who it names.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Granting access person by person | It does not scale and is easy to forget when someone leaves. Grant to teams. |
| Admin role for every team | Most teams need Write or Maintain. Reserve Admin for owners of that repository. |
| Empty or stale teams | A team nobody maintains still receives review requests. Review membership regularly. |

## Exercise

Design three teams for a project (for example `backend`, `frontend`, `docs`), assign each a repository role, and write the CODEOWNERS lines that request their review.

## Official References

- [GitHub Docs: About teams](https://docs.github.com/en/organizations/organizing-members-into-teams/about-teams)
- [GitHub Docs: Creating a team](https://docs.github.com/en/organizations/organizing-members-into-teams/creating-a-team)
- [GitHub Docs: About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)

---

[⬅ Previous: Organizations](73-organizations.md) · [Index](README.md) · [Next: Protected Branches ➡](75-protected-branches.md)
