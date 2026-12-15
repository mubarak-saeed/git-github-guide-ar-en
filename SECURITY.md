# Security Policy

This project is educational Markdown content, but we take vulnerabilities, leaked secrets, and any content that could put a reader or contributor at risk seriously.

## Reporting a vulnerability or a leaked secret

Do not open a public Issue containing vulnerability details, a password, an API key, or personal data.

Use [private security reporting on GitHub](https://github.com/mubarak-saeed/git-github-guide-ar-en/security/advisories/new), and include:

- A description of the problem and its possible impact.
- Its location in the Repository or lesson.
- Steps to reproduce it, if any.
- Any suggested fix.

If you find a secret published in the Repository, do not copy it, use it, or republish it. Report it privately so its owner can revoke or replace it, because deleting a secret from the latest version does not remove it from Git History.

## Supported scope

Security reports are handled on the latest version of the `main` Branch. There are no separately supported older releases at this stage.

## What counts as a security issue?

- Passwords, API keys, or access tokens published in the content or History.
- Commands or teaching examples that, when followed as written, could delete data, expose secrets, or weaken a reader's account security without a clear warning.
- Malicious or misleading links inside lessons.
- Future GitHub Actions settings, templates, or scripts that could allow unauthorized execution or secret leakage.

Ordinary teaching errors, broken links, and missing images belong in the [bug report template](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues/new?template=bug.yml).

## Contributor practices

- Never put real secrets in lessons, examples, or screenshots.
- Use clearly fake values such as `YOUR_API_KEY` and `OWNER/REPO`.
- Review `git diff` before every Commit and Pull Request.
- Do not run scripts or Workflows from untrusted contributions without reviewing them.
- When explaining dangerous commands such as `git reset --hard` or `git push --force`, clearly state their impact and the safe alternative.
