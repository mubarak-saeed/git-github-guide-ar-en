# Lesson 8: Tags & Releases

[النسخة العربية](../../ar/github/08-tags-and-releases.md)

## What it is

A **tag** is a permanent label pointing at one specific commit, typically marking a version such as `v1.2.0`. Unlike a branch, a tag does not move as new commits arrive. A **release** is GitHub's packaging of a tag: a page with release notes, the tagged source code as downloadable archives, and optional attached files (Lesson 9). Tags are a Git concept; releases are a GitHub feature built on top of them.

## Why you need it

- Users and tools need stable version names to depend on, install, and roll back to.
- Release notes communicate what changed in each version in one predictable place.
- Semantic versioning (`MAJOR.MINOR.PATCH`) in tags signals how risky an upgrade is.

## Practical Example

1. Make sure `main` contains everything for the new version and checks are green.
2. On GitHub, open the repository's **Releases** page and click **Draft a new release**.
3. Click **Choose a tag**, type a new tag such as `v1.0.0`, and choose **Create new tag: v1.0.0 on publish**, targeting `main`.
4. Give the release a title and write notes: highlights, breaking changes, and upgrade steps. The **Generate release notes** button can draft them from merged pull requests.
5. Mark it as a **pre-release** if it is not production-ready, then click **Publish release**.
6. GitHub creates the tag, the release page, and automatic source archives (`.zip` and `.tar.gz`).

## Commands / UI Steps

```bash
# Create and push an annotated tag locally
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0

# List and inspect tags
git tag --list
git show v1.0.0

# Create a release from the terminal with the GitHub CLI
gh release create v1.0.0 --title "Version 1.0.0" --generate-notes
```

| Version part | Increase when |
|---|---|
| `MAJOR` (`v2.0.0`) | Breaking changes users must adapt to |
| `MINOR` (`v1.1.0`) | New features, backward compatible |
| `PATCH` (`v1.0.1`) | Bug fixes only |

## Try it on GitHub

Browse this guide's releases and tags: [Releases](https://github.com/mubarak-saeed/git-github-guide-ar-en/releases) · [Tags](https://github.com/mubarak-saeed/git-github-guide-ar-en/tags).

## Common Mistakes

- **Moving or reusing a published tag:** users may already depend on it; publish a new version instead.
- **Tagging the wrong commit:** verify you are on the intended branch and commit before tagging.
- **Releases without notes:** a version number alone tells users nothing; summarize changes and breaking items.
- **Inconsistent versioning:** skipping numbers or mixing formats (`v1`, `1.0`, `release-2`) confuses users and tooling.
- **Forgetting to push the tag:** a local tag nobody else can see does not exist for your team until pushed.

## Exercise

1. In a practice repository, create an annotated tag `v0.1.0` locally and push it.
2. Draft a release from that tag with short notes and publish it.
3. Download the automatic source archive from the release page and confirm it contains your project files.

## Official References

- [GitHub Docs: About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
- [GitHub Docs: Managing releases in a repository](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)
- [GitHub Docs: Viewing your repository's releases and tags](https://docs.github.com/en/repositories/releasing-projects-on-github/viewing-your-repositorys-releases-and-tags)

---

[Previous: Draft Pull Requests](07-draft-pull-requests.md) · [Index](README.md) · [Next: Release Assets](09-release-assets.md)
