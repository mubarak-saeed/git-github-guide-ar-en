# Lesson 43: Annotated Tags

[النسخة العربية](../../ar/git/43-annotated-tags.md)

## What it is

An **annotated tag** is a full Git object of its own, not just a name. Along with pointing at a commit, it stores:

- a message (for example, release notes),
- the name and email of the person who created it (the tagger),
- the date it was created.

You create one with `-a` (annotated) and `-m` (message):

```bash
git tag -a v1.0.0 -m "Release 1.0.0"
```

```mermaid
flowchart LR
    A["Lightweight tag<br/>name only"] --> B["commit"]
    C["Annotated tag object<br/>message + tagger + date"] --> B
```

## Why you need it

- For real releases: anyone who receives the tag can see who released it, when, and what the release contains.
- The message can hold release notes or a summary of changes.
- Annotated tags are what tools expect: for example, `git describe` (Lesson 47) uses annotated tags by default and ignores lightweight ones.
- They can also be signed later (a topic in the project configuration section), which lightweight tags cannot.

Rule of thumb: use annotated tags for anything you publish; lightweight tags are fine for private, temporary bookmarks.

## Practical Example

### Creating an annotated tag

```bash
git tag -a v1.0.0 -m "Release 1.0.0: first stable version"
```

Without `-m`, Git opens your editor so you can write a longer message:

```bash
git tag -a v1.1.0
```

To tag an older commit, add its hash at the end:

```bash
git tag -a v0.9.0 HEAD~2 -m "Release 0.9.0"
```

### Viewing an annotated tag

```bash
git show v1.0.0
```

```text
tag v1.0.0
Tagger: Your Name <you@example.com>
Date:   Tue Dec 15 17:16:58 2026 +0000

Release 1.0.0: first stable version

commit 15575e4e51bb9f7355b2c1ff204d19e02e775f0b
Author: Your Name <you@example.com>
...
```

Notice the two parts: first the tag object itself (tagger, date, message), then the commit it points at. With a lightweight tag, `git show` prints only the commit, because there is no tag object.

### Seeing the difference in references

```bash
git rev-parse v1.0.0
git rev-parse v1.0.0^{commit}
```

The first prints the hash of the tag object; the second, with `^{commit}`, resolves through the tag to the commit it points at. For a lightweight tag both print the same hash.

### Listing tags with their messages

```bash
git tag -n
```

This lists each tag followed by the first line of its message (for lightweight tags, the commit message).

## Commands

| Command | What it does |
|---|---|
| `git tag -a v1.0.0 -m "Release 1.0.0"` | Create an annotated tag with a message |
| `git tag -a v1.1.0` | Create an annotated tag, writing the message in your editor |
| `git tag -a v0.9.0 HEAD~2 -m "..."` | Annotate an older commit |
| `git show v1.0.0` | Show the tag object and the commit it points at |
| `git tag -n` | List tags with the first line of each message |
| `git rev-parse v1.0.0^{commit}` | Resolve a tag to its commit hash |

## Common Mistakes

- **Forgetting `-a`:** `git tag v1.0.0 -m "..."` fails, because `-m` only works with `-a` (or `-s`/`-u` for signing). A plain `git tag v1.0.0` silently creates a lightweight tag instead.
- **Reusing a tag name that already exists:** Git refuses with `fatal: tag 'v1.0.0' already exists`. Tags are meant to be permanent; do not move a published tag to a different commit — create a new version instead.
- **Writing an empty or meaningless message:** the message is the release record. Write what changed, not just the version number repeated.
- **Tagging the wrong commit:** check `git log --oneline --decorate` after tagging to confirm the tag sits where you intended, before you push it.

## Exercise

1. In a practice project, create an annotated tag: `git tag -a v1.0.0 -m "Release 1.0.0"`.
2. Create a lightweight tag on the same commit: `git tag v1.0.0-light`.
3. Run `git show` on both and compare the output.
4. Run `git tag -n` and `git rev-parse` on both tags (with and without `^{commit}`) and explain the difference to yourself.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)
- [Git documentation: Tagging basics (Pro Git)](https://git-scm.com/book/en/v2/Git-Basics-Tagging)

---

[Previous: Lightweight Tags](42-lightweight-tags.md) · [Index](README.md) · [Next: Pushing Tags](44-pushing-tags.md)
