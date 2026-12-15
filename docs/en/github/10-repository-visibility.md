# Lesson 10: Repository Visibility

[النسخة العربية](../../ar/github/10-repository-visibility.md)

## What it is

**Repository visibility** controls who can see a repository. **Public** repositories are visible to everyone on the internet, though only people you grant access can push. **Private** repositories are visible only to you and the collaborators or teams you invite. Organizations on GitHub Enterprise also have **internal** visibility, visible to all members of the enterprise. You choose visibility at creation and can change it later in settings.

## Why you need it

- Public visibility is how open-source projects gain users, contributors, and reputation.
- Private visibility protects client work, unreleased products, and anything containing sensitive material.
- Choosing deliberately prevents the classic accident: publishing something that was never meant to be public.

## Practical Example

1. When creating a repository, read the visibility options carefully and pick **Public** or **Private** before clicking create.
2. To change an existing repository, open **Settings**, scroll to the **Danger Zone**, and click **Change visibility**.
3. Read GitHub's warning about consequences — for example, stars and watchers are lost when a public repository becomes private — then confirm by typing the repository name.
4. After switching to private, review **Settings → Collaborators** to confirm exactly who still has access.
5. After switching to public, re-check the whole history for secrets before announcing the link.

## Commands / UI Steps

```bash
# Create repositories with explicit visibility (GitHub CLI)
gh repo create my-open-project --public
gh repo create client-work --private

# Change visibility of an existing repository
gh repo edit OWNER/REPO --visibility private --accept-visibility-change-consequences
gh repo edit OWNER/REPO --visibility public --accept-visibility-change-consequences

# Check current visibility
gh repo view OWNER/REPO --json visibility
```

| Visibility | Who can view | Typical use |
|---|---|---|
| Public | Anyone | Open source, portfolios, documentation |
| Private | Invited collaborators/teams | Client work, unreleased products |
| Internal (Enterprise) | Enterprise members | Company-wide sharing without going public |

## Try it on GitHub

This guide's repository is public — open it in a private/incognito browser window while signed out to see the public view: [mubarak-saeed/git-github-guide-ar-en](https://github.com/mubarak-saeed/git-github-guide-ar-en). Visibility controls for your own repository live at `https://github.com/OWNER/REPO/settings`.

## Common Mistakes

- **Making a repository public with secrets in its history:** deleting the file later does not remove it from history or from copies others already made; rotate any exposed secret immediately.
- **Assuming private means backed up:** private repositories still need the same care with access and backups as any important data.
- **Forgetting collaborators after going private:** previous collaborators keep access until you remove them.
- **Losing stars and watchers unknowingly:** changing public to private removes them permanently.
- **Forks stay public:** if a public repository was forked, making the original private does not hide the forks.

## Exercise

1. Create a private practice repository and open its URL in a signed-out private window to confirm it is not visible.
2. Change it to public, reload the signed-out window, and confirm it now appears.
3. Change it back to private and note every warning GitHub shows during the process.

## Official References

- [GitHub Docs: About repository visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/about-repository-visibility)
- [GitHub Docs: Setting repository visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility)

---

[Previous: Release Assets](09-release-assets.md) · [Index](README.md) · [Next: Archive & Transfer](11-archive-and-transfer.md)
