# Lesson 47: Describing a Commit Relative to a Tag — `git describe`

[النسخة العربية](../../ar/git/47-describing-a-commit-relative-to-a-tag.md)

## What it is

`git describe` answers the question: "How far is this commit from the nearest tag behind it?" It produces a readable name built from that tag:

```bash
git describe
```

```text
v1.0.0-2-g567ae36
```

Read it in three parts:

- `v1.0.0` — the nearest reachable tag,
- `2` — the number of commits since that tag,
- `g567ae36` — the abbreviated hash of the current commit (the `g` stands for Git).

If the current commit is exactly the tagged one, the output is just the tag name: `v1.0.0`.

```mermaid
flowchart LR
    A["v1.0.0<br/>(tagged commit)"] --> B["commit"] --> C["HEAD<br/>v1.0.0-2-g567ae36"]
```

## Why you need it

- To name a build precisely: "this is 2 commits after v1.0.0" is far more useful than a bare hash when reporting a bug.
- Build scripts and CI pipelines commonly stamp the version of a build with `git describe` output.
- To quickly find which release a commit belongs to, or the latest release before it.

## Practical Example

### Describing the current commit

With an annotated tag `v1.0.0` two commits behind `HEAD`:

```bash
git describe
# v1.0.0-2-g567ae36
```

### Annotated tags only, by default

By default, `git describe` only considers **annotated** tags. If your nearest tag is lightweight, it is ignored. To include lightweight tags too:

```bash
git describe --tags
```

### Getting only the nearest tag name

```bash
git describe --abbrev=0 --tags
# v1.0.0
```

This is a common way to ask "what was the last release?" in scripts.

### Always showing the full form

```bash
git describe --long
# v2.0.0-0-g567ae36
```

With `--long`, even an exactly tagged commit shows the `-0-g...` suffix, giving scripts a consistent format.

### Marking uncommitted changes

```bash
git describe --dirty
# v2.0.0-dirty
```

If your working tree has uncommitted changes, `--dirty` appends `-dirty`, warning that the build does not exactly match any commit.

### Describing a specific commit

```bash
git describe HEAD~1
git describe --tags v1.0.0^{commit}
```

You can describe any commit, not just `HEAD`.

## Commands

| Command | What it does |
|---|---|
| `git describe` | Describe `HEAD` relative to the nearest annotated tag |
| `git describe --tags` | Also consider lightweight tags |
| `git describe --abbrev=0 --tags` | Print only the nearest tag name |
| `git describe --long` | Always use the full `tag-N-gHASH` form |
| `git describe --dirty` | Append `-dirty` if there are uncommitted changes |
| `git describe HEAD~1` | Describe a specific commit |

## Common Mistakes

- **"fatal: No names found, cannot describe anything":** there is no annotated tag reachable from this commit. Either create an annotated tag, or add `--tags` if your tags are lightweight.
- **Expecting the newest tag in the repository:** `git describe` finds the nearest tag **in the history of the commit**, not the most recent tag overall. A tag on another branch that was never merged is not reachable and is ignored.
- **Reading the number as a version:** in `v1.0.0-2-g567ae36`, the `2` is a commit count, not part of the version. The next release is still yours to name (Lesson 46).
- **Using describe output as a tag name:** it identifies a build, but it is not a release. Tag real releases with annotated SemVer tags instead.

## Exercise

1. In a practice project, create an annotated tag `v1.0.0`, then make two more commits.
2. Run `git describe` and identify the three parts of the output.
3. Create a lightweight tag `checkpoint` on `HEAD` and compare `git describe` with `git describe --tags`.
4. Modify a file without committing and run `git describe --dirty`; then discard the change.
5. Get just the last release name with `git describe --abbrev=0 --tags`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-describe](https://git-scm.com/docs/git-describe)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)

---

[Previous: Semantic Versioning](46-semantic-versioning.md) · [Index](README.md) · [Next: Searching Code — `git grep`](48-searching-code.md)
