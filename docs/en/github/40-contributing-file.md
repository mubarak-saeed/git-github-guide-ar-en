# Lesson 40: CONTRIBUTING.md

[النسخة العربية](../../ar/github/40-contributing-file.md)

## What it is

`CONTRIBUTING.md` tells people how to help: how to set up the project, run tests, name branches, format commits, and open a pull request. GitHub links to it automatically when someone opens an issue or pull request, so guidance appears exactly when it is needed.

## Why you need it

- New contributors succeed without asking basic questions.
- Reviews get faster because contributions arrive in the expected shape.
- It signals that the project welcomes help — and how.

## Practical Example

### Step 1: Create the file

Add `CONTRIBUTING.md` in the root (GitHub also recognizes `docs/` and `.github/`).

### Step 2: Cover the path

Setup commands, test command, branch and commit conventions, and what a good pull request description contains.

### Step 3: Link related files

Point to the code of conduct and issue templates.

## Markdown

````markdown
# Contributing

## Setup
```bash
npm install
npm test
```

## Pull requests
- Branch from `main`: `feat/short-description`
- Keep each pull request focused on one change
- Describe what changed and how you tested it
````

## Try it on GitHub

[CONTRIBUTING of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/blob/main/CONTRIBUTING.md)

## Common Mistakes

- Writing rules nobody can follow because the setup steps are missing or outdated.
- A long legal-style document that scares away first-time contributors; keep it practical.
- Forgetting to mention how to run tests, the step reviewers care about most.

## Exercise

1. Write a contributing guide with setup, test, and pull-request sections.
2. Open a new pull request and confirm GitHub links to the guide.

## Official References

- [Setting guidelines for repository contributors](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors)

---

[⬅ Previous: LICENSE](39-license.md) · [Index](README.md) · [Next: CODE_OF_CONDUCT.md ➡](41-code-of-conduct.md)
