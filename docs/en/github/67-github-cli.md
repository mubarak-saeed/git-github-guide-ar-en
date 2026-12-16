# Lesson 67: GitHub CLI

[النسخة العربية](../../ar/github/67-github-cli.md)

## What it is

GitHub CLI is the official `gh` command-line tool for working with GitHub from your terminal: pull requests, issues, releases, Actions runs, gists, and API calls. It complements Git — Git manages your local repository, while `gh` talks to GitHub.

## Why you need it

- Create and review pull requests without leaving the terminal.
- Script repetitive checks, such as listing failed workflow runs.
- Use your existing GitHub sign-in instead of handling tokens in scripts.

## Practical Example

1. Install `gh` for your operating system from the official site.
2. Run `gh auth login` and sign in through the browser.
3. Clone this repository with `gh repo clone mubarak-saeed/git-github-guide-ar-en`, or run `gh repo view` inside an existing clone.
4. List open pull requests and issues, then open one in the browser with `--web`.
5. When you make a change on a branch, push it and create the pull request with `gh pr create --fill`.

## Commands and UI Steps

```bash
gh --version
gh auth login
gh auth status
gh repo view mubarak-saeed/git-github-guide-ar-en
gh pr list --repo mubarak-saeed/git-github-guide-ar-en
gh issue list --repo mubarak-saeed/git-github-guide-ar-en
gh pr create --fill          # from your pushed branch
gh run list --limit 5        # recent Actions runs
```

## Try it on GitHub

Install it from [cli.github.com](https://cli.github.com/), then run `gh repo view mubarak-saeed/git-github-guide-ar-en` and compare the output with [the repository page](https://github.com/mubarak-saeed/git-github-guide-ar-en).

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Confusing `gh` with `git` | `gh` does not commit or push code by itself; use Git for that, then `gh` for the pull request. |
| Scripting with a personal token when `gh` is signed in | Prefer `gh auth login`; fewer copied secrets means fewer leaks. |
| Running commands in the wrong repository | `gh` infers the repository from your folder. Check with `gh repo view` or pass `--repo OWNER/REPO`. |

## Exercise

Sign in with `gh auth login`, list this repository's open issues, and open one with `gh issue view <number> --web`.

## Official References

- [GitHub Docs: GitHub CLI quickstart](https://docs.github.com/en/github-cli/github-cli/quickstart)
- [GitHub Docs: GitHub CLI manual](https://cli.github.com/manual/)

---

[⬅ Previous: Gists](66-gists.md) · [Index](README.md) · [Next: REST API & GraphQL API ➡](68-rest-api-and-graphql-api.md)
