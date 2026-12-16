# Lesson 60: Codespaces

[النسخة العربية](../../ar/github/60-codespaces.md)

## What it is

A **codespace** is a cloud development environment for a repository: a container with your code, tools, and editor (VS Code in the browser or desktop), started in seconds from GitHub.

## Why you need it

- No local setup: clone, install, and configure steps disappear for new contributors.
- Everyone gets the same environment, defined by the repository (next lesson).
- You can code from any machine with a browser, including reviewing a pull request in a full editor.

## Practical Example

1. Open a repository, click **Code → Codespaces → Create codespace on main**.
2. Wait for the environment to build, then edit files in the browser editor and use the integrated terminal.
3. Commit and push from the codespace exactly as you would locally.
4. When done, stop the codespace to pause billing; delete it when you no longer need its state.

## Commands

```bash
# Manage codespaces with the GitHub CLI
gh codespace create -R OWNER/REPO
gh codespace list
gh codespace ssh
gh codespace stop
gh codespace delete
```

Codespaces usage (compute core-hours and storage) is billed to the account or organization that owns it, with included quotas on many plans — check your usage in settings.

## Try it on GitHub

➡ [See your codespaces, or create one from this guide's Code button](https://github.com/codespaces)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Leaving codespaces running | Running codespaces consume core-hours. Stop them when you finish; delete ones you will not reuse. |
| Treating a codespace as permanent storage | Uncommitted work lives only there. Commit and push, or keep important files in the repository. |
| Putting secrets in the repository for the codespace | Use Codespaces secrets in settings instead of committing credentials. |

## Exercise

1. Create a codespace for a small repository.
2. Make a trivial change in the browser editor and push it.
3. Stop the codespace and check your usage in settings.

## Official References

- [GitHub Codespaces overview](https://docs.github.com/en/codespaces/overview)
- [Creating a codespace for a repository](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository)
- [Codespaces quickstart](https://docs.github.com/en/codespaces/getting-started/quickstart)

---

[⬅ Previous: Two-factor Authentication](59-two-factor-authentication.md) · [Index](README.md) · [Next: Dev Containers ➡](61-dev-containers.md)
