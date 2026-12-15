# Contributing Guide

Thank you for your interest in contributing to the Git & GitHub Guide. The goal is content that is correct, simple, and practical — built using professional Git and GitHub workflows itself.

## Before you start

1. Search the existing Issues so work is not duplicated.
2. Open an Issue describing the lesson or improvement you propose, or comment on an existing Issue and ask to work on it.
3. Wait for scope confirmation if the change is large or adds a new section.
4. Work in a separate Branch for each Issue.

## Workflow

- One Branch per task, with a clear name such as `docs/git-branches` or `fix/github-actions-links`.
- Small, real Commits; each Commit is one understandable change.
- Clear Commit messages, preferably Conventional Commits such as:
  - `docs(git): add branches lesson`
  - `fix(github): correct Actions settings link`
- One Pull Request per Issue, with a description of what changed and how you verified it.
- Link the Pull Request to its Issue with `Closes #123` when the task is complete.

## Languages

- English is the official primary language; the Arabic version follows it with the same structure and order.
- Lesson numbers and file names are identical in both languages, for example `docs/en/git/01-installation-and-configuration.md` and `docs/ar/git/01-installation-and-configuration.md`.
- Technical terms stay in English in both versions, such as Repository, Branch, Commit, Pull Request, Merge, and Staging Area. If a term is written in Arabic, put the English equivalent in parentheses next to it.
- File and folder names are in English, in kebab-case.

## Writing lessons

- Explain simply, and start with the concept before the command or the button.
- Include a practical example or copy-ready commands when needed.
- Mention common mistakes and how to avoid them.
- Add a small exercise at the end of the lesson.
- Link to the previous lesson, the index, and the next lesson.
- When explaining a GitHub feature, add a direct link to that feature whenever possible, and explain how to replace `OWNER/REPO` when needed.
- Do not copy text from other documentation or websites; write the explanation in your own words and cite the source when you rely on one.

## Images and diagrams

- Store images in the `assets` folder and follow the guidelines in [assets/README.md](assets/README.md).
- Use clear English file names in kebab-case.
- Add descriptive `alt` text for readers who cannot see the image.
- Do not use copyrighted images without a clear license.

## Before opening a Pull Request

- Verify that internal Markdown links work.
- Verify that images render and have alt text.
- Review spelling, heading order, and list numbering.
- Make sure the change does not mix unrelated topics in one Pull Request.

## Code of Conduct and Security

All participation in this project follows the [Code of Conduct](CODE_OF_CONDUCT.md). Report vulnerabilities or leaked secrets privately as described in the [Security Policy](SECURITY.md), never in a public Issue.

## License

By contributing to this project, you agree that your contribution will be published under the project's [MIT License](LICENSE).
