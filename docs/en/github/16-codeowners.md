# Lesson 16: CODEOWNERS

[النسخة العربية](../../ar/github/16-codeowners.md)

## What it is

A **`CODEOWNERS`** file maps file paths in a repository to the people or teams responsible for them. When a pull request touches those paths, GitHub automatically requests review from the listed owners. Combined with branch protection ("require review from code owners"), it guarantees that changes to sensitive areas — payment code, CI configuration, documentation — are approved by the people who know them best.

## Why you need it

- The right reviewers are requested automatically; authors do not need to know who owns what.
- Sensitive paths get mandatory expert approval instead of relying on memory or goodwill.
- Ownership is documented in the repository itself, visible to everyone.

## Practical Example

1. Create a file named `CODEOWNERS` in the repository root, the `docs/` folder, or the `.github/` folder (the `.github/` location is common).
2. Add rules using path patterns similar to `.gitignore`, followed by usernames, team names, or email addresses.
3. Commit the file to the default branch; GitHub validates the syntax and warns about unknown users or teams.
4. Open a pull request that changes a covered path and watch GitHub request review from the owners automatically.
5. Optionally enable **Require review from Code Owners** in branch protection so their approval is mandatory before merging.

## Commands / UI Steps

Example `.github/CODEOWNERS`:

```text
# Default owner for everything not matched below
*                    @mubarak-saeed

# Documentation is reviewed by the docs team
/docs/               @mubarak-saeed/docs-team
*.md                 @mubarak-saeed

# CI and workflow changes need the maintainers
/.github/workflows/  @mubarak-saeed
```

Rules are evaluated top to bottom, and the **last** matching pattern wins for a given file. Owners must have write access to the repository (directly or through a team) to be valid code owners.

## Try it on GitHub

Start creating a `CODEOWNERS` file in this guide's repository (you will need write access to actually commit it): [New file: .github/CODEOWNERS](https://github.com/mubarak-saeed/git-github-guide-ar-en/new/main/.github?filename=CODEOWNERS). In your own repository, replace the owner and repo: `https://github.com/OWNER/REPO/new/main/.github?filename=CODEOWNERS`.

## Common Mistakes

- **Listing people without write access:** GitHub ignores invalid owners and shows a syntax warning; grant access or use a team.
- **Forgetting the last-match-wins rule:** a broad `*` rule placed at the bottom overrides specific rules above it.
- **Expecting CODEOWNERS alone to block merges:** without branch protection requiring code-owner review, it only requests reviews.
- **Owners who never respond:** stale ownership blocks work; review the file when people change roles.
- **Wrong file location or name:** it must be named exactly `CODEOWNERS` (no extension) in the root, `docs/`, or `.github/`.

## Exercise

1. In a practice repository, add `.github/CODEOWNERS` assigning `*.md` files to yourself.
2. Open a pull request changing a Markdown file and confirm you are auto-requested as reviewer.
3. Add a second, more specific rule below the first and verify the last-match-wins behavior.

## Official References

- [GitHub Docs: About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
- [GitHub Docs: About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

---

[Previous: Code Review](15-code-review.md) · [Index](README.md) · [Next: Projects](17-projects.md)
