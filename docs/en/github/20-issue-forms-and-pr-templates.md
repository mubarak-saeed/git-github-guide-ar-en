# Lesson 20: Issue Forms & PR Templates

[النسخة العربية](../../ar/github/20-issue-forms-and-pr-templates.md)

## What it is

**Issue forms** and **pull request templates** are files in the `.github/` folder that pre-structure new issues and pull requests. An issue form (YAML) presents fields — dropdowns, checkboxes, required text areas — so bug reports arrive with reproduction steps and environment details instead of "it doesn't work". A pull request template (Markdown) pre-fills the description with sections like summary, testing, and checklist. Multiple issue templates can be offered through a template chooser.

## Why you need it

- Complete reports from the start: fewer round-trips asking for missing details.
- Consistent pull request descriptions that reviewers can scan quickly.
- Required fields and checklists enforce project standards automatically.

## Practical Example

1. Create `.github/ISSUE_TEMPLATE/bug_report.yml` defining a form with required fields for description, steps to reproduce, and expected behavior; set `labels: ["bug"]` so new reports are labeled automatically.
2. Optionally add `.github/ISSUE_TEMPLATE/config.yml` to customize the chooser, for example linking questions to Discussions instead of issues.
3. Create `.github/pull_request_template.md` with sections for summary, related issue, testing, and a checklist.
4. Commit both to the default branch.
5. Click **New issue** and choose the bug report form; then open a test pull request and confirm the template pre-fills its description.

## Commands / UI Steps

A minimal issue form, `.github/ISSUE_TEMPLATE/bug_report.yml`:

```yaml
name: Bug report
description: Report something that is not working
title: "[Bug]: "
labels: ["bug"]
body:
  - type: textarea
    id: description
    attributes:
      label: What happened?
    validations:
      required: true
  - type: textarea
    id: steps
    attributes:
      label: Steps to reproduce
      placeholder: 1. Go to ... 2. Click ... 3. See error
    validations:
      required: true
```

A minimal pull request template, `.github/pull_request_template.md`:

```markdown
## Summary

<!-- What changed and why? -->

## Related issue

Fixes #

## Testing

- [ ] Tests pass locally
- [ ] Manually verified the change
```

## Try it on GitHub

Open this guide's new-issue chooser to see how templates present themselves: [New issue](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues/new/choose). In your own repository, the same page is `https://github.com/OWNER/REPO/issues/new/choose`.

## Common Mistakes

- **Templates on a non-default branch:** GitHub reads them from the default branch; merge them there first.
- **Forms so long nobody completes them:** ask only for information you actually use in triage.
- **Invalid YAML:** one indentation error silently breaks the form; validate before committing.
- **Forgetting the template chooser config:** without `config.yml`, blank issues remain available, which may or may not be what you want.
- **Checklists reviewers ignore:** keep pull request template items few and meaningful.

## Exercise

1. In a practice repository, add a bug-report issue form with two required fields and an automatic `bug` label.
2. Add a pull request template with Summary and Testing sections.
3. Open a test issue through the form and a test pull request, and confirm both are pre-structured as designed.

## Official References

- [GitHub Docs: Configuring issue templates for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)
- [GitHub Docs: Syntax for issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms)
- [GitHub Docs: Creating a pull request template for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)

---

[Previous: Labels](19-labels.md) · [Index](README.md) · [Next: Saved Replies](21-saved-replies.md)
