# Lesson 61: Dev Containers

[النسخة العربية](../../ar/github/61-dev-containers.md)

## What it is

A **dev container** configuration (`.devcontainer/devcontainer.json`) describes the development environment for a repository: base image, tools and features to install, ports to forward, and commands to run after creation. Codespaces and VS Code use it to build identical environments.

## Why you need it

- New contributors get a working setup with one click instead of a long README of install steps.
- Tool versions are pinned in the repository, ending "works on my machine" drift.
- The same definition works in Codespaces and locally with the Dev Containers extension.

## Practical Example

1. In your repository, create `.devcontainer/devcontainer.json` with the example below.
2. Commit it, then create a codespace; GitHub builds the environment from your configuration.
3. Adjust features (for example Node, Python, or the GitHub CLI) and `postCreateCommand` to install project dependencies.
4. When you change the configuration, rebuild the codespace so the new definition takes effect.

## Commands

```json
{
  "name": "Guide dev container",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/devcontainers/features/node:1": {},
    "ghcr.io/devcontainers/features/github-cli:1": {}
  },
  "forwardPorts": [3000],
  "postCreateCommand": "npm install"
}
```

Keep `postCreateCommand` fast and idempotent: it runs on every new codespace.

## Try it on GitHub

➡ [Open this guide's repository, where you can add a .devcontainer folder](https://github.com/mubarak-saeed/git-github-guide-ar-en)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| A huge image with everything installed | Slow builds discourage use. Start from a small base and add only needed features. |
| Secrets baked into the image or config | Pass secrets through Codespaces secrets or environment variables, never the JSON file. |
| Forgetting to rebuild after editing the config | Existing codespaces keep the old environment until rebuilt. |

## Exercise

1. Add a minimal `devcontainer.json` to a test repository.
2. Create a codespace and verify the tools from your features are present.
3. Add a `postCreateCommand` and rebuild to see it run.

## Official References

- [Introduction to dev containers](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers)
- [Creating a dev container configuration](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/creating-a-dev-container-configuration)
- [Adding features to a devcontainer file](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/adding-features-to-a-devcontainer-file)

---

[⬅ Previous: Codespaces](60-codespaces.md) · [Index](README.md) · [Next: Copilot ➡](62-copilot.md)
