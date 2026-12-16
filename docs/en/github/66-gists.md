# Lesson 66: Gists

[النسخة العربية](../../ar/github/66-gists.md)

## What it is

A gist is a small, shareable set of one or more files — a snippet, a log excerpt, or a short script. Every gist is also a Git repository, so it has history and can be cloned or forked. A **public** gist is discoverable; a **secret** gist is unlisted and not searchable, but anyone who has the link can open it, so secret does not mean private.

## Why you need it

- Share a snippet without creating a whole repository.
- Send a reproducible example when asking for help.
- Keep small notes or scripts with version history.

## Practical Example

1. Go to Gist and sign in.
2. Write a clear description, name the file with a real extension such as `fix.py`, and paste the content.
3. Add a second file if the example needs input and output.
4. Choose **Create secret gist** for a link you share with specific people, or **Create public gist** for content meant for everyone.
5. Copy the link; later, edit the gist and check its **Revisions** to see each change.

## Commands and UI Steps

```bash
# With GitHub CLI
gh gist create fix.py --desc "Reproducible example"
gh gist list
# Clone a gist like any repository
git clone https://gist.github.com/<gist-id>.git
```

## Try it on GitHub

Create or browse gists at [gist.github.com](https://gist.github.com/). Before creating one, search your text for tokens, passwords, and private URLs.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Putting secrets in a secret gist | Secret only means unlisted. Never paste credentials; rotate any secret you exposed. |
| No file extension | Syntax highlighting and language detection need a name such as `query.sql`, not `gistfile1`. |
| Using a gist as project documentation | Once it needs issues, tests, or several contributors, move it into a repository. |

## Exercise

Create a secret gist with one Markdown file explaining a command you learned. Edit it once, then open Revisions and confirm both versions are recorded.

## Official References

- [GitHub Docs: Editing and sharing content with gists](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists)
- [GitHub Docs: Creating gists](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists/creating-gists)

---

[⬅ Previous: Insights](65-insights.md) · [Index](README.md) · [Next: GitHub CLI ➡](67-github-cli.md)
