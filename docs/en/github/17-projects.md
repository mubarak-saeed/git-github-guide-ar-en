# Lesson 17: Projects

[النسخة العربية](../../ar/github/17-projects.md)

## What it is

**GitHub Projects** is a planning tool that organizes issues and pull requests — from one or several repositories — into tables, boards, and roadmaps. A project has custom fields (status, priority, iteration, assignees, dates), multiple views with filters and grouping, and automations that move items as their state changes. It is the layer where individual issues become a visible plan.

## Why you need it

- A board view shows what is planned, in progress, and done at a glance.
- Custom fields and filters let one project serve different audiences: developers, managers, release planning.
- Items stay linked to real issues and pull requests, so the plan never drifts from the actual work.

## Practical Example

1. From your profile, organization, or a repository's **Projects** tab, click **New project** and choose a template such as **Board** or **Table**.
2. Add existing issues and pull requests, or create draft items for ideas not yet ready to be issues.
3. Set the **Status** field on each item (Todo, In progress, Done) and drag cards between board columns as work moves.
4. Add custom fields such as **Priority** or **Iteration**, then create a second view grouped or filtered by them.
5. Enable built-in automations, for example moving an item to **Done** when its issue closes or its pull request merges.

## Commands / UI Steps

```bash
# Create and inspect projects with the GitHub CLI
gh project create --owner @me --title "Guide roadmap"
gh project list --owner @me
gh project item-add <project-number> --owner @me \
  --url https://github.com/OWNER/REPO/issues/42
```

| View | Best for |
|---|---|
| Board | Daily workflow by status |
| Table | Bulk editing fields, spreadsheet-style planning |
| Roadmap | Timeline of items by date or iteration |

## Try it on GitHub

See this guide's own project board, which tracks the lesson plan: [Projects for mubarak-saeed](https://github.com/users/mubarak-saeed/projects). The repository's Projects tab is at [Projects](https://github.com/mubarak-saeed/git-github-guide-ar-en/projects).

## Common Mistakes

- **Duplicating work as draft items forever:** convert drafts into real issues once work is defined, so discussion and history attach to them.
- **Too many fields and views:** start with Status and one or two fields; add complexity only when a real question needs it.
- **A board nobody updates:** rely on automations tied to issue and pull request state instead of manual card moving.
- **One giant project for everything:** separate projects per product or initiative keep filters and views meaningful.
- **Confusing Projects with milestones:** milestones group work by release target inside one repository (Lesson 18); projects plan across repositories with custom fields.

## Exercise

1. Create a board project for a practice repository and add three issues to it.
2. Move one card to **In progress** and add a **Priority** field with values on each item.
3. Create a table view grouped by Priority, then close one issue and check whether automation moved its card.

## Official References

- [GitHub Docs: About Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects)
- [GitHub Docs: Creating a project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project)
- [GitHub Docs: Automating your project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project)

---

[Previous: CODEOWNERS](16-codeowners.md) · [Index](README.md) · [Next: Milestones](18-milestones.md)
