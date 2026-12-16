# Lesson 13: Sub-issues & Task Lists

[النسخة العربية](../../ar/github/13-sub-issues-and-task-lists.md)

## What it is

**Sub-issues** break a large issue into smaller child issues, each with its own discussion, assignee, labels, and open/closed state; the parent shows overall progress as children close. A **task list** is simpler: a checklist inside an issue or pull request description, written with `- [ ]` Markdown, where items can be plain text or references to other issues. Sub-issues are for work that deserves its own thread; task lists are for steps within one piece of work.

## Why you need it

- Large features (epics) become manageable, assignable pieces instead of one overwhelming issue.
- Progress is visible at a glance: the parent issue shows how many sub-issues are done.
- Task lists keep small checklists — release steps, review criteria — attached to the work itself.

## Practical Example

1. Create a parent issue describing a feature, for example "Add user profiles".
2. In the parent issue, use the sub-issues section to create children such as "Design profile page", "Add profile API", and "Write profile tests", or attach existing issues as sub-issues.
3. Assign each sub-issue to an owner and track them independently; closing a child updates the parent's progress.
4. Inside one sub-issue, add a task list for its internal steps and tick items off as you complete them.
5. Close the parent when all sub-issues are done and the feature is verified.

## Commands / UI Steps

Task list Markdown you can paste into any issue or pull request:

```markdown
- [x] Design the profile page
- [ ] Implement the profile API
- [ ] #58 Write profile tests
- [ ] Update the documentation
```

Referencing another issue inside a task list (as with `#58` above) links the two and shows that issue's state inline. With the GitHub CLI you can create the child issues quickly, then attach them as sub-issues from the parent issue's page:

```bash
gh issue create --title "Design profile page" --body "Part of the user profiles feature."
gh issue create --title "Add profile API" --body "Part of the user profiles feature."
```

## Try it on GitHub

Open this guide's issue list and look for a parent issue with sub-issues or task lists tracking the lesson plan: [Issues](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues). In your own repository, open any issue and look for the sub-issues section in its sidebar area.

## Common Mistakes

- **Making everything a sub-issue:** tiny steps belong in a task list; sub-issues are for work needing its own discussion or owner.
- **Deep nesting without need:** two levels (parent and children) are usually enough; deeper trees become hard to follow.
- **Task lists nobody updates:** an unchecked box for finished work misleads everyone; tick items as you go.
- **Duplicating the same work** as both a task list item and a separate issue, so progress is tracked in two places.
- **Closing the parent early:** wait until children are done, or explicitly move remaining children elsewhere.

## Exercise

1. In a practice repository, create a parent issue for a small feature and add three sub-issues.
2. Add a task list with at least three steps inside one sub-issue and check one off.
3. Close one sub-issue and observe the parent's progress indicator change.

## Official References

- [GitHub Docs: Adding sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues)
- [GitHub Docs: About task lists](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/about-task-lists)
- [GitHub Docs: About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/about-issues)

---

[Previous: Issues](12-issues.md) · [Index](README.md) · [Next: Discussions](14-discussions.md)
