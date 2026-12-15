# Lesson 45: Deleting Tags Locally and Remotely

[النسخة العربية](../../ar/git/45-deleting-tags-locally-and-remotely.md)

## What it is

Deleting a tag has two separate halves:

1. **Locally:** `git tag -d v1.0.0` removes the tag from your machine.
2. **Remotely:** `git push origin --delete v1.0.0` removes it from the remote.

Doing only one half leaves the tag alive in the other place — and a later `git fetch --tags` or `git push --tags` can bring it back.

```mermaid
flowchart LR
    A["git tag -d v1.0.0"] --> B["Gone locally"]
    C["git push origin --delete v1.0.0"] --> D["Gone on the remote"]
    B --> E["Fully deleted"]
    D --> E
```

## Why you need it

- To remove a tag created by mistake, for example on the wrong commit, before anyone depends on it.
- To clean up test or temporary tags that were pushed accidentally.
- To retire a broken release tag so nobody deploys from it (usually together with publishing a fixed version).

## Practical Example

### Deleting a local tag

```bash
git tag -d v1.0.0
```

```text
Deleted tag 'v1.0.0' (was 15575e4)
```

The commit itself is not deleted; only the name pointing at it is removed.

### Deleting a remote tag

```bash
git push origin --delete v1.0.0
```

```text
To https://github.com/you/project.git
 - [deleted]         v1.0.0
```

An older equivalent syntax you may see in existing scripts:

```bash
git push origin :refs/tags/v1.0.0
```

### The full cleanup, in order

```bash
git tag -d v1.0.0
git push origin --delete v1.0.0
git ls-remote --tags origin
```

The last command verifies the tag is really gone from the remote.

### When a teammate still has the deleted tag

Deleting a remote tag does not delete it from other people's machines. If a teammate later runs `git push --tags`, the tag comes back. For a tag that must stay deleted, tell the team to remove it locally too:

```bash
git tag -d v1.0.0
git fetch origin --prune --prune-tags
```

`--prune-tags` removes local tags that no longer exist on the remote (when fetching all tags).

## Commands

| Command | What it does |
|---|---|
| `git tag -d v1.0.0` | Delete a tag locally |
| `git push origin --delete v1.0.0` | Delete a tag on the remote |
| `git push origin :refs/tags/v1.0.0` | Older syntax for deleting a remote tag |
| `git ls-remote --tags origin` | Verify which tags the remote still has |
| `git fetch origin --prune --prune-tags` | Remove local tags deleted on the remote |

## Common Mistakes

- **Deleting only locally:** the tag remains on GitHub for everyone. Always check both halves.
- **Deleting only remotely:** your local copy survives, and a future `git push --tags` resurrects it on the remote.
- **Deleting a published release tag casually:** other people, scripts, and deployments may reference that version. Prefer publishing a new fixed version (for example `v1.0.1`) and leaving the old tag in place, unless the tag itself is wrong or dangerous.
- **Expecting deletion to erase the commit or the release files:** deleting a tag removes the name only. The commit stays in history, and a GitHub Release built from the tag needs to be removed separately on GitHub.
- **Re-creating the same tag name on a different commit right after deleting:** teammates who still have the old tag will get conflicts when fetching. If a version must change, use a new version number.

## Exercise

1. In a practice project with a remote, create and push a tag named `v9.9.9-test`.
2. Delete it locally with `git tag -d v9.9.9-test`, then check `git ls-remote --tags origin` — notice it is still on the remote.
3. Delete it remotely with `git push origin --delete v9.9.9-test` and verify again.
4. Fetch with `git fetch origin --tags` and confirm the tag does not come back.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)
- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Git documentation: git-fetch](https://git-scm.com/docs/git-fetch)

---

[Previous: Pushing Tags](44-pushing-tags.md) · [Index](README.md) · [Next: Semantic Versioning](46-semantic-versioning.md)
