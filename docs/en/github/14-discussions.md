# Lesson 14: Discussions

[النسخة العربية](../../ar/github/14-discussions.md)

## What it is

**GitHub Discussions** is a forum inside a repository for conversations that are not tracked work: questions, ideas, announcements, and community chat. Discussions are organized into categories (such as Q&A, Ideas, and Announcements), support threaded replies, polls, and marking an answer as accepted in Q&A categories. Unlike issues, a discussion has no open/closed workload state — it is conversation, not a task.

## Why you need it

- Keeps the issue tracker focused on actionable bugs and tasks.
- Gives users a place to ask "how do I…?" and find previous answers through search.
- Builds community around a project without needing an external forum.

## Practical Example

1. A repository owner enables Discussions in **Settings → General → Features** by ticking **Discussions**; a **Discussions** tab appears.
2. Customize categories to fit the project, for example Q&A (answerable), Ideas, and Announcements (maintainers only).
3. A user with a question opens a new discussion in Q&A instead of filing an issue.
4. Others reply in threads; when a reply solves the problem, the author or a maintainer marks it as the accepted answer, which is highlighted for future readers.
5. If a discussion reveals a real bug, convert it into an issue from the discussion's menu and continue tracking there.

## Commands / UI Steps

Discussions are primarily a web-UI feature. The main actions:

| Action | Where |
|---|---|
| Enable Discussions | Repository **Settings → General → Features** |
| Start a discussion | **Discussions** tab → **New discussion** → pick a category |
| Mark accepted answer | **Mark as answer** on a reply (Q&A categories) |
| Convert to issue | Discussion's **⋯** menu → **Create issue from discussion** |
| Pin an announcement | Discussion's **⋯** menu → **Pin discussion** |

Writing `@username` mentions a person, `#123` links an issue or pull request, and Markdown formatting works exactly as in issues.

## Try it on GitHub

Visit this guide's Discussions tab — if it is not enabled there yet, the owner can switch it on in repository settings: [Discussions](https://github.com/mubarak-saeed/git-github-guide-ar-en/discussions). In your own repository the URL is `https://github.com/OWNER/REPO/discussions`.

## Common Mistakes

- **Filing questions as issues** when Discussions exist: questions in the tracker bury real bugs.
- **Reporting bugs in Discussions:** bugs need tracking, labels, and closing — convert them to issues.
- **Never marking accepted answers:** future visitors cannot tell which reply actually solved the problem.
- **Too many categories:** start with a few; empty categories make a community look abandoned.
- **Expecting Discussions in every repository:** the feature is opt-in, so check for the tab before linking people to it.

## Exercise

1. Enable Discussions in a practice repository and review the default categories.
2. Post a Q&A discussion asking a real question about your project, then answer it from a second perspective (or ask a friend to).
3. Mark the best reply as the answer and pin an announcement discussion welcoming visitors.

## Official References

- [GitHub Docs: About discussions](https://docs.github.com/en/discussions/collaborating-with-your-community-using-discussions/about-discussions)
- [GitHub Docs: Enabling or disabling GitHub Discussions for a repository](https://docs.github.com/en/discussions/managing-discussions-for-your-community/enabling-or-disabling-github-discussions-for-a-repository)
- [GitHub Docs: Participating in a discussion](https://docs.github.com/en/discussions/collaborating-with-your-community-using-discussions/participating-in-a-discussion)

---

[Previous: Sub-issues & Task Lists](13-sub-issues-and-task-lists.md) · [Index](README.md) · [Next: Code Review](15-code-review.md)
