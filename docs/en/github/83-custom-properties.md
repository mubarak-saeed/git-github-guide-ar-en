# Lesson 83: Custom Properties

[النسخة العربية](../../ar/github/83-custom-properties.md)

## What it is

Custom properties are structured metadata fields an organization defines for its repositories — for example `environment` (production/staging), `data-sensitivity`, or `team-owner`. Each property has a type (text, single select, multi select, or true/false), can be required with a default value, and can be searched and used to target rulesets, so policy follows the metadata instead of repository names.

## Why you need it

- Classify hundreds of repositories consistently.
- Apply rulesets to exactly the repositories that need them, such as all production ones.
- Search and report by business meaning, not naming conventions.

## Practical Example

1. In organization settings, open **Custom properties** and create a property, for example `environment` as single select with `production` and `staging`.
2. Decide whether it is required, its default, and whether repository admins may change values.
3. Set values on a few repositories and confirm they appear in each repository's settings.
4. Search the organization's repositories using the property to verify the classification.
5. Create an organization ruleset targeted by `environment = production` and test it in evaluate mode.

## Commands and UI Steps

UI steps: `Organization → Settings → Custom properties → New property`, then set values per repository. Search syntax in the repository list:

```text
prop:environment=production
```

## Try it on GitHub

For your organization, start from `https://github.com/organizations/OWNER/settings/profile` and open **Custom properties** in the sidebar. Values on a repository are visible in its settings, for example [this repository's settings](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings) if its owner defines properties.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Free-text properties for everything | Typos create silent categories. Prefer single or multi select with fixed options. |
| Making a property required without a sensible default | New repositories get blocked or misclassified. Choose defaults deliberately. |
| Putting sensitive data in values | Visibility follows the repository; on public repositories, anyone can read the values. |

## Exercise

Design three custom properties for an organization (name, type, allowed values, required or not) and write the search query that finds production repositories handling sensitive data.

## Official References

- [GitHub Docs: Managing custom properties for repositories in your organization](https://docs.github.com/en/organizations/managing-organization-settings/managing-custom-properties-for-repositories-in-your-organization)
- [GitHub Docs: Custom properties (enterprise)](https://docs.github.com/en/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-organizations-in-your-enterprise/custom-properties)

---

[⬅ Previous: IP Allow List](82-ip-allow-list.md) · [Index](README.md) · [Next: Enterprise Managed Users ➡](84-enterprise-managed-users.md)
