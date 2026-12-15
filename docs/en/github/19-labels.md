# Lesson 19: Labels

[النسخة العربية](../../ar/github/19-labels.md)

## What it is

**Labels** are colored tags applied to issues and pull requests to categorize them: `bug`, `enhancement`, `documentation`, `good first issue`, `priority: high`, and so on. Each label has a name, a color, and an optional description. Labels power filtering and search, and they can drive automation — for example, a workflow that reacts when a `needs-triage` label is added.

## Why you need it

- Triage becomes fast: filter the issue list to bugs, questions, or beginner-friendly tasks instantly.
- Contributors can find suitable work, especially through `good first issue` and `help wanted`.
- Consistent labels make project health measurable: how many open bugs, how much documentation debt.

## Practical Example

1. Open the repository's **Issues** tab and click **Labels** to see the default set GitHub creates.
2. Click **New label**, give it a name such as `priority: high`, pick a color, and add a short description explaining when to use it.
3. Apply labels to issues and pull requests from their sidebar, or in bulk from the list view.
4. Filter the issues list by one or more labels to focus on a category.
5. Periodically review the label list: merge duplicates, delete unused labels, and keep naming consistent.

## Commands / UI Steps

```bash
# Create and apply labels with the GitHub CLI
gh label create "priority: high" --color "d73a4a" --description "Needs attention soon"
gh issue edit 42 --add-label "bug,priority: high"
gh issue list --label bug --state open
gh label list
```

A small, disciplined label scheme might look like:

| Group | Examples |
|---|---|
| Type | `bug`, `enhancement`, `documentation`, `question` |
| Priority | `priority: high`, `priority: low` |
| Status | `needs-triage`, `blocked`, `in-progress` |
| Community | `good first issue`, `help wanted` |

## Try it on GitHub

Browse the labels used to organize this guide's work: [Labels](https://github.com/mubarak-saeed/git-github-guide-ar-en/labels).

## Common Mistakes

- **Too many labels:** fifty near-duplicate labels guarantee nobody applies them consistently.
- **Inconsistent naming:** mixing `Bug`, `bug`, and `type: bug` fragments filtering; pick one convention.
- **Labels without descriptions:** new contributors cannot guess when each label applies.
- **Using labels for release targets:** that is what milestones are for (Lesson 18).
- **Deleting a label casually:** deleting removes it from every issue and pull request at once; rename instead when possible.

## Exercise

1. In a practice repository, review the default labels and delete or rename two you would not use.
2. Create a `priority: high` label with a description and apply it to an issue.
3. Filter the issues list by that label and confirm the URL search query reflects the filter.

## Official References

- [GitHub Docs: Managing labels](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels)
- [GitHub Docs: About labels](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-labels)

---

[Previous: Milestones](18-milestones.md) · [Index](README.md) · [Next: Issue Forms & PR Templates](20-issue-forms-and-pr-templates.md)
