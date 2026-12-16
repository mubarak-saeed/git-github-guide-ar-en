# Lesson 1: Repositories

[النسخة العربية](../../ar/github/01-repositories.md)

## What it is

A **repository** (often shortened to "repo") is a project folder tracked by Git and hosted on GitHub. It contains your files, the full history of every change to them, and collaboration tools built around that history: issues, pull requests, releases, and settings. A repository belongs to a user or an organization and is addressed as `OWNER/REPO`, for example `mubarak-saeed/git-github-guide-ar-en`.

## Why you need it

- It is the basic unit of work on GitHub: almost every other feature lives inside a repository.
- It gives your project a permanent home with version history, backups, and a shareable link.
- It lets other people view, clone, fork, and contribute to your work under rules you control.

## Practical Example

1. Sign in to GitHub and click the **+** menu in the top-right corner, then **New repository**.
2. Choose the owner, type a short descriptive name such as `my-first-repo`, and add a one-line description.
3. Pick **Public** or **Private** visibility (Lesson 10 explains the difference).
4. Tick **Add a README file** so the repository starts with an explanation page, and optionally add a `.gitignore` template and a license.
5. Click **Create repository**. GitHub opens the repository home page showing your files and the README rendered below them.

## Commands / UI Steps

Create it from the terminal instead, using the GitHub CLI (`gh`), then push an existing local project:

```bash
cd my-project
git init -b main
git add .
git commit -m "Initial commit"
gh repo create my-first-repo --public --source=. --remote=origin --push
```

Useful repository URLs follow a predictable pattern:

```text
https://github.com/OWNER/REPO            home page and files
https://github.com/OWNER/REPO/issues     issue tracker
https://github.com/OWNER/REPO/pulls      pull requests
https://github.com/OWNER/REPO/settings   settings (owner/admins only)
```

## Try it on GitHub

Open this guide's own repository and explore its tabs (Code, Issues, Pull requests, Actions): [mubarak-saeed/git-github-guide-ar-en](https://github.com/mubarak-saeed/git-github-guide-ar-en). Then start your own at [github.com/new](https://github.com/new).

## Common Mistakes

- **Creating an empty repository and not knowing how to fill it:** either initialize it with a README, or follow the push commands GitHub shows on the empty-repo page.
- **Vague names** like `test1` or `project-final-2`: use a clear, lowercase, hyphenated name; you can rename later, but links and clones then need updating.
- **Committing secrets** such as passwords or API keys: anything pushed to a public repository must be treated as published forever, even if you delete it later.
- **One repository for unrelated projects:** keep one project per repository so history, issues, and releases stay meaningful.

## Exercise

1. Create a public repository named `github-practice` with a README.
2. Edit the README in the web editor, commit the change, and view it on the repository home page.
3. Open the **Insights** tab and note what statistics GitHub shows about your repository.

## Official References

- [GitHub Docs: About repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)
- [GitHub Docs: Creating a new repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)

---

[Previous: GitHub Path Index](README.md) · [Index](README.md) · [Next: Branches](02-branches.md)
