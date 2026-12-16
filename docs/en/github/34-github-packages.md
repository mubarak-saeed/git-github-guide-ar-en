# Lesson 34: GitHub Packages

[النسخة العربية](../../ar/github/34-github-packages.md)

## What it is

GitHub Packages is a package registry hosted with your code. You publish libraries and containers — npm, Maven, NuGet, RubyGems, and OCI/Docker images — and other projects install them with their normal package manager, using GitHub authentication and permissions.

## Why you need it

- Packages live beside the source, with the same access control.
- Private packages stay inside your account or organization.
- Workflows can publish with the built-in `GITHUB_TOKEN`, no extra registry account.

## Practical Example

### Step 1: Configure the package

For npm, name the package `@OWNER/name` and point the registry to `https://npm.pkg.github.com`.

### Step 2: Authenticate

Use a token with package permissions locally, or `GITHUB_TOKEN` inside Actions.

### Step 3: Publish and install

Run your package manager's publish command; consumers add the same registry configuration and install normally.

## Commands

```ini
# .npmrc
@OWNER:registry=https://npm.pkg.github.com
```

```bash
npm publish
npm install @OWNER/your-package
```

In a workflow, grant the job `packages: write` permission and authenticate with `${{ secrets.GITHUB_TOKEN }}`.

## Try it on GitHub

[Packages of the repository owner](https://github.com/mubarak-saeed?tab=packages)

## Common Mistakes

- Forgetting the `@OWNER/` scope for npm packages — GitHub Packages requires it.
- Publishing with a token that lacks the `write:packages` scope.
- Assuming a package is public because the repository is; package visibility is managed separately.

## Exercise

1. Publish a tiny test package from a workflow.
2. Install it into a second project and confirm it resolves from GitHub Packages.

## Official References

- [Introduction to GitHub Packages](https://docs.github.com/en/packages/learn-github-packages/introduction-to-github-packages)
- [Publishing a package](https://docs.github.com/en/packages/learn-github-packages/publishing-a-package)

---

[⬅ Previous: GitHub Pages](33-github-pages.md) · [Index](README.md) · [Next: Container Registry ➡](35-container-registry.md)
