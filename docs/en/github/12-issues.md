# Lesson 12: Issues

[النسخة العربية](../../ar/github/12-issues.md)

## What it is

An **issue** is a tracked unit of work or discussion inside a repository: a bug report, a feature request, a task, or a question that needs an answer. Each issue has a number (`#42`), a title, a description, comments, labels, assignees, and an open/closed state. Issues are the project's shared to-do list and memory — unlike chat messages, they stay searchable and linkable forever.

## Why you need it

- Bugs and ideas get recorded instead of forgotten in chat threads.
- Work becomes visible: anyone can see what is planned, in progress, or blocked.
- Pull requests can reference and automatically close issues, tying code to its reason.

## Practical Example

1. Open the repository's **Issues** tab and click **New issue**.
2. Write a specific title, such as "Login button does nothing on Safari", not "Bug".
3. In the description, include steps to reproduce, expected behavior, actual behavior, and environment details for bugs; or the problem and proposed solution for features.
4. Add labels (Lesson 19), assign someone responsible, and attach a milestone (Lesson 18) if it belongs to a release.
5. Discuss in comments; when a pull request fixes it, write `Fixes #42` in the pull request description so merging closes the issue automatically.
6. Close issues that are done, duplicated, or no longer relevant, with a short closing comment.

## Commands / UI Steps

```bash
# Create, list, and close issues with the GitHub CLI
gh issue create --title "Login button does nothing on Safari" \
  --body "Steps to reproduce: ..." --label bug
gh issue list --state open
gh issue view 42
gh issue close 42 --comment "Fixed in #57."
```

Useful search filters on the Issues tab:

```text
is:issue is:open label:bug
is:issue assignee:@me
is:issue milestone:"v1.0" no:assignee
```

## Try it on GitHub

Browse this guide's issues to see how the lessons themselves were planned and tracked: [Issues](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues).

## Common Mistakes

- **Vague titles** like "Problem" or "Help": the title should let a reader triage without opening the issue.
- **Missing reproduction steps** in bug reports: if maintainers cannot reproduce it, they cannot fix it.
- **One issue containing five unrelated requests:** split them so each can be discussed, assigned, and closed independently.
- **Using issues for support chat:** questions belong in Discussions (Lesson 14) when the project enables them.
- **Never closing stale issues:** an issue list with hundreds of dead items stops being useful; triage regularly.
- **Reporting security vulnerabilities publicly:** use private vulnerability reporting or the project's `SECURITY.md` instead.

## Exercise

1. In a practice repository, open an issue describing a small improvement, with a clear title and acceptance criteria.
2. Label it, assign it to yourself, and add a comment with your plan.
3. Fix it in a pull request containing `Fixes #<number>` and confirm the issue closes on merge.

## Official References

- [GitHub Docs: About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/about-issues)
- [GitHub Docs: Creating an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue)
- [GitHub Docs: Searching and filtering issues and pull requests](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/filtering-and-searching-issues-and-pull-requests)

---

[Previous: Archive & Transfer](11-archive-and-transfer.md) · [Index](README.md) · [Next: Sub-issues & Task Lists](13-sub-issues-and-task-lists.md)
