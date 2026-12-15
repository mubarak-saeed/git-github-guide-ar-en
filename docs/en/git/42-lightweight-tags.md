# Lesson 42: Lightweight Tags

[النسخة العربية](../../ar/git/42-lightweight-tags.md)

## What it is

A tag is a fixed name that points at one specific commit, like a bookmark in your history. Unlike a branch, a tag does not move when you make new commits: it stays on the commit you marked.

A **lightweight tag** is the simplest kind of tag. It is nothing more than a name pointing directly at a commit — no message, no author, no date of its own. You create one with `git tag <name>`:

```bash
git tag v1.0.0
```

```mermaid
flowchart LR
    A["main moves<br/>with new commits"] --> B["commit C"]
    C["tag v1.0.0<br/>stays fixed"] --> D["commit B"]
    B --> E["commit A"]
    D --> E
```

## Why you need it

- To mark an important point in history, such as a release, so you can return to it by name instead of remembering a commit hash.
- To give a release a readable name like `v1.0.0` that you can check out, compare, or deploy later.
- For quick, personal bookmarks where you do not need a message or extra information attached.

## Practical Example

### Tagging the current commit

After committing the version you want to mark:

```bash
git tag v1.0.0
```

This tags the commit `HEAD` currently points at. Nothing is printed when it succeeds.

### Listing tags

```bash
git tag
```

```text
v1.0.0
```

To list only tags matching a pattern, use `-l` with a wildcard:

```bash
git tag -l "v1.*"
```

### Tagging an older commit

You can tag any commit, not just the latest one, by adding its hash (or a reference like `HEAD~2`):

```bash
git log --oneline
git tag v0.9.0 HEAD~2
```

### Seeing tags in the history

```bash
git log --oneline --decorate
```

```text
567ae36 (HEAD -> main) fix: another
0d3c998 fix: small fix
15575e4 (tag: v1.0.0, origin/main) feat: first release
```

The `(tag: v1.0.0)` label shows exactly which commit the tag points at.

### Checking out a tag

```bash
git checkout v1.0.0
```

This puts you in a "detached HEAD" state: you are looking at that exact snapshot, but not on any branch. It is fine for inspecting or building an old release. To go back to your work:

```bash
git switch main
```

If you want to start fixing something from that release, create a branch from the tag instead:

```bash
git switch -c hotfix-1.0 v1.0.0
```

## Commands

| Command | What it does |
|---|---|
| `git tag v1.0.0` | Create a lightweight tag on the current commit |
| `git tag v0.9.0 HEAD~2` | Tag an older commit |
| `git tag` | List all tags |
| `git tag -l "v1.*"` | List tags matching a pattern |
| `git log --oneline --decorate` | Show tags next to their commits |
| `git checkout v1.0.0` | Inspect the tagged snapshot (detached HEAD) |
| `git switch -c hotfix v1.0.0` | Start a new branch from a tag |

## Common Mistakes

- **Expecting the tag to move like a branch:** it does not. New commits move `main` forward; `v1.0.0` stays on the commit you tagged. That is the whole point.
- **Tagging before committing:** a tag points at a commit, so uncommitted changes are not included. Commit first, then tag.
- **Working in detached HEAD and losing commits:** commits made after `git checkout v1.0.0` belong to no branch and can be lost when you switch away. Create a branch from the tag if you intend to commit.
- **Assuming the tag is already on GitHub:** tags are local until you push them. That is the topic of Lesson 44.
- **Using lightweight tags for public releases:** they carry no message, date, or tagger. For releases you share with others, prefer annotated tags — the next lesson.

## Exercise

1. In a practice project, make two or three commits.
2. Tag the latest commit with `git tag v1.0.0` and an older one with `git tag v0.9.0 HEAD~1`.
3. Run `git tag` and `git log --oneline --decorate` and confirm each tag sits on the right commit.
4. Check out `v0.9.0`, look at the files, then return with `git switch main`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)
- [Git documentation: Tagging basics (Pro Git)](https://git-scm.com/book/en/v2/Git-Basics-Tagging)

---

[Previous: Safe Force Push — `git push --force-with-lease`](41-safe-force-push.md) · [Index](README.md) · [Next: Annotated Tags](43-annotated-tags.md)
