# Lesson 11: Archive & Transfer

[النسخة العربية](../../ar/github/11-archive-and-transfer.md)

## What it is

**Archiving** a repository makes it read-only: code, issues, and pull requests stay visible and searchable, but nobody can push, open issues, or comment. It is the honest end-of-life state for a finished or abandoned project. **Transferring** moves a repository to a different owner — another user or an organization — keeping its history, issues, pull requests, stars, and watchers, with redirects from the old URL.

## Why you need it

- Archiving tells visitors "this project is no longer maintained" instead of leaving them guessing.
- Transferring is how a personal project becomes an organization project, or how client work is handed over.
- Both are safer than deleting, which destroys history and breaks every link permanently.

## Practical Example

1. Before archiving, update the README with a short note: the project is archived, why, and what to use instead.
2. Close or comment on open issues and pull requests so contributors are not left hanging.
3. Open **Settings**, scroll to the **Danger Zone**, click **Archive this repository**, and confirm. A banner now marks the repository as archived; you can unarchive later from the same place.
4. To transfer instead, click **Transfer** in the Danger Zone, type the repository name, and enter the new owner's username or organization.
5. The new owner accepts the transfer (for user-to-user transfers), and GitHub redirects the old `OWNER/REPO` URL to the new location.

## Commands / UI Steps

```bash
# Archive or unarchive with the GitHub CLI
gh repo archive OWNER/REPO
gh repo unarchive OWNER/REPO

# After a transfer, update your local clone's remote
git remote set-url origin https://github.com/NEW-OWNER/REPO.git
git remote -v
```

| Action | Effect | Reversible? |
|---|---|---|
| Archive | Repository becomes read-only, stays visible | Yes, unarchive anytime |
| Transfer | Ownership moves, URL redirects to new owner | Only by transferring back |
| Delete | Repository and history are gone | Briefly restorable, then permanent |

## Try it on GitHub

The archive and transfer controls live in a repository's settings Danger Zone — for this guide's repository that is [Settings](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings) (visible only to the owner). In your own repository, use `https://github.com/OWNER/REPO/settings` and scroll to the bottom. Do not archive a repository you are actively using just to test; use a throwaway practice repository.

## Common Mistakes

- **Deleting instead of archiving:** deletion breaks links, package references, and history that archiving would have preserved.
- **Archiving without a README note:** visitors deserve to know the project ended and where to go instead.
- **Transferring to the wrong account:** double-check the new owner's exact username; regaining a transferred repository requires their cooperation.
- **Forgetting local clones after transfer:** redirects help, but update your remotes to the new URL to avoid surprises.
- **Assuming transfer moves everything:** some settings, such as webhooks, secrets, and deploy keys, need review under the new owner.

## Exercise

1. Create a throwaway practice repository, add a README note saying it is archived, then archive it.
2. Try to open an issue in it and confirm GitHub refuses; then unarchive it.
3. Read the transfer dialog (without confirming) and list what GitHub says will and will not move.

## Official References

- [GitHub Docs: Archiving repositories](https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories)
- [GitHub Docs: Transferring a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository)
- [GitHub Docs: Deleting a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/deleting-a-repository)

---

[Previous: Repository Visibility](10-repository-visibility.md) · [Index](README.md) · [Next: Issues](12-issues.md)
