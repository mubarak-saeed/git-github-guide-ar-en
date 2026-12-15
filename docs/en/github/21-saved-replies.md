# Lesson 21: Saved Replies

[النسخة العربية](../../ar/github/21-saved-replies.md)

## What it is

**Saved replies** are reusable comment templates stored on your GitHub account. When you comment on an issue or pull request, you can insert a saved reply with two clicks instead of retyping the same text. They are personal to your account and available in every repository where you comment. Typical uses: asking for reproduction steps, explaining why an issue is being closed, or thanking a first-time contributor.

## Why you need it

- Maintainers answer the same questions repeatedly; saved replies make those answers instant and consistent.
- Well-written templates stay polite and complete even when you are busy or tired.
- New contributors get the same helpful guidance every time, including links to docs and guidelines.

## Practical Example

1. Go to your GitHub account settings and open **Saved replies** (under the account settings sidebar).
2. Click **Add a saved reply**, give it a title such as "Needs reproduction steps", and write the Markdown body, including any links.
3. Save it, then open any issue and click into the comment box.
4. Click the saved-replies icon (the arrow/document icon in the comment toolbar) and choose your reply; its text is inserted into the comment.
5. Personalize the inserted text before posting — add the person's name or a detail specific to their issue.

## Commands / UI Steps

Saved replies are managed in the web UI only; there is no Git command. The workflow:

| Step | Where |
|---|---|
| Create or edit replies | [github.com/settings/replies](https://github.com/settings/replies) |
| Insert a reply | Comment box toolbar → saved-replies icon → choose reply |
| Edit after inserting | Directly in the comment box before posting |

Example saved reply body:

```markdown
Thanks for the report! To help us reproduce this, could you add:

1. The exact steps that trigger the problem
2. What you expected to happen
3. Your operating system and browser versions

Once we can reproduce it, we can start on a fix.
```

## Try it on GitHub

Create your first saved reply in your account settings: [Saved replies settings](https://github.com/settings/replies). Then try inserting it into a comment on any issue in this guide's repository: [Issues](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues).

## Common Mistakes

- **Posting templates unedited:** a reply that ignores the specifics of the issue feels robotic; always personalize.
- **Using saved replies to close issues curtly:** a template should explain the reason and point to alternatives, not just say "closing".
- **Outdated links inside replies:** review your saved replies when documentation moves.
- **Too many similar replies:** a short, well-named set is faster to use than a long list.
- **Expecting team-shared replies:** saved replies belong to your personal account; each maintainer keeps their own set.

## Exercise

1. Create two saved replies: one asking for reproduction steps, one thanking a contributor and explaining next steps.
2. Insert each into a comment box on a practice issue, personalize the text, and post one of them.
3. Edit a saved reply in settings and confirm the updated text appears next time you insert it.

## Official References

- [GitHub Docs: Using saved replies](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/using-saved-replies)

---

[Previous: Issue Forms & PR Templates](20-issue-forms-and-pr-templates.md) · [Index](README.md) · [Next: GitHub Actions](22-github-actions.md)
