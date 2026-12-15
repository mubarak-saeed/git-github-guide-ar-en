# Lesson 44: Pushing Tags

[النسخة العربية](../../ar/git/44-pushing-tags.md)

## What it is

Creating a tag only creates it on your machine. A normal `git push` does **not** send tags to the remote — you must push them explicitly:

```bash
git push origin v1.0.0
```

Once a tag is on the remote (for example, GitHub), everyone who clones or fetches the repository receives it, and it appears as a release point they can check out.

```mermaid
flowchart LR
    A["git tag -a v1.0.0<br/>(local only)"] --> B["git push origin v1.0.0"]
    B --> C["Tag on the remote<br/>visible to everyone"]
    D["git push origin main"] -.->|"does not send tags"| C
```

## Why you need it

- A release only exists for your team and users once its tag is on the remote.
- On GitHub, pushed tags appear under the repository's tags/releases, and can be turned into a GitHub Release with notes and downloadable files.
- CI/CD pipelines commonly start a deployment when a version tag is pushed.

## Practical Example

### Pushing a single tag

```bash
git push origin v1.0.0
```

```text
To https://github.com/you/project.git
 * [new tag]         v1.0.0 -> v1.0.0
```

### Pushing all tags at once

```bash
git push origin --tags
```

This sends every local tag that the remote does not have yet. Use it carefully: it also pushes private or experimental tags you may not want to publish.

### Pushing a branch together with its annotated tags

```bash
git push --follow-tags origin main
```

`--follow-tags` pushes the branch plus any **annotated** tags that point at commits being pushed. Lightweight tags are not included. This is a safe everyday option when you release from `main`.

### Verifying what the remote has

```bash
git ls-remote --tags origin
```

```text
1f96101d2ed5e777afc1e5222207eeb1c547599d	refs/tags/v1.0.0
15575e4e51bb9f7355b2c1ff204d19e02e775f0b	refs/tags/v1.0.0^{}
```

The `^{}` line is the commit the annotated tag points at. A lightweight tag has only one line, pointing straight at the commit.

### Receiving tags from the remote

Tags that point into the history you fetch arrive automatically with `git fetch` and `git pull`. To fetch all tags explicitly:

```bash
git fetch origin --tags
```

## Commands

| Command | What it does |
|---|---|
| `git push origin v1.0.0` | Push one tag |
| `git push origin --tags` | Push all local tags |
| `git push --follow-tags origin main` | Push a branch plus its annotated tags |
| `git ls-remote --tags origin` | List tags on the remote |
| `git fetch origin --tags` | Fetch all tags from the remote |

## Common Mistakes

- **Assuming `git push` sent the tag:** it does not. If the tag is missing on GitHub, this is almost always why. Push it explicitly.
- **Pushing all tags without checking:** `--tags` publishes every local tag, including test tags like `test1` or `backup`. Run `git tag` first and clean up, or push tags one by one.
- **Expecting `--follow-tags` to send lightweight tags:** it only follows annotated tags. This is one more reason to annotate releases.
- **Moving a tag after pushing it:** if you re-tag a different commit with the same name and force-push, everyone who already fetched the old tag now has a conflicting version. Treat published tags as permanent; release a new version number instead.
- **Tagging a commit that is not pushed yet:** pushing the tag also pushes the commit it points at, which may publish work you were not ready to share. Check what the tag points at with `git show v1.0.0` first.

## Exercise

1. In a practice project with a remote, create an annotated tag `v1.0.0` and a lightweight tag `draft`.
2. Run a normal `git push origin main`, then `git ls-remote --tags origin` and confirm neither tag arrived.
3. Push only the release: `git push origin v1.0.0`, and verify with `git ls-remote --tags origin`.
4. Decide whether `draft` should ever be published; notice how `--tags` would have sent it too.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)
- [Git documentation: Tagging basics (Pro Git)](https://git-scm.com/book/en/v2/Git-Basics-Tagging)

---

[Previous: Annotated Tags](43-annotated-tags.md) · [Index](README.md) · [Next: Deleting Tags Locally and Remotely](45-deleting-tags-locally-and-remotely.md)
