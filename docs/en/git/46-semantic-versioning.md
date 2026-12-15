# Lesson 46: Semantic Versioning

[النسخة العربية](../../ar/git/46-semantic-versioning.md)

## What it is

Semantic Versioning (SemVer) is a widely used convention for version numbers, written as three numbers:

```text
MAJOR.MINOR.PATCH
  2  .  4  .  1
```

- **MAJOR** increases when you make incompatible changes — existing users must change their code or workflow to upgrade.
- **MINOR** increases when you add new functionality in a backward-compatible way.
- **PATCH** increases when you make backward-compatible bug fixes.

When a higher number increases, the lower ones reset to zero: after `1.4.2`, a new feature becomes `1.5.0`, and a breaking change becomes `2.0.0`.

Git does not enforce any of this. SemVer is a naming agreement between you and your users, and you apply it through your tag names, usually with a `v` prefix: `v2.4.1`.

```mermaid
flowchart LR
    A["v1.4.2"] -->|"bug fix"| B["v1.4.3"]
    A -->|"new feature"| C["v1.5.0"]
    A -->|"breaking change"| D["v2.0.0"]
```

## Why you need it

- Users can tell from the number alone whether upgrading is safe or requires work.
- It removes arguments about what the next version should be called: the kind of change decides.
- Tools and package managers (npm, Composer, and others) understand SemVer and use it to resolve compatible updates automatically.

## Practical Example

### Choosing the next version

Suppose the current release is `v1.4.2`:

| What you changed | Next version |
|---|---|
| Fixed a crash, nothing else changed | `v1.4.3` |
| Added a new export feature, old behavior untouched | `v1.5.0` |
| Removed an old API endpoint or renamed a required setting | `v2.0.0` |

Then tag the release as you learned in the previous lessons:

```bash
git tag -a v1.5.0 -m "Release 1.5.0: add CSV export"
git push origin v1.5.0
```

### Pre-releases

A version that is not ready for everyone gets a suffix after a hyphen:

```text
v2.0.0-alpha.1
v2.0.0-beta.2
v2.0.0-rc.1
```

`rc` means "release candidate". Pre-releases sort **before** the final release: `v2.0.0-rc.1` comes before `v2.0.0`. Package managers do not install them unless explicitly asked.

### Build metadata

Information after a `+` is build metadata and does not affect ordering:

```text
v1.5.0+build.42
```

It is rarely needed in Git tags; most projects skip it.

### The 0.x phase

Before the first stable release, versions start with `0`: `v0.1.0`, `v0.2.0`, and so on. In the `0.x` phase anything may change at any time, and `v1.0.0` is your declaration that the public interface is stable.

## Commands

SemVer itself adds no new Git commands; you apply it when naming tags:

| Command | What it does |
|---|---|
| `git tag -a v1.5.0 -m "Release 1.5.0"` | Tag a release using a SemVer name |
| `git tag -a v2.0.0-rc.1 -m "Release candidate"` | Tag a pre-release |
| `git tag --sort=-v:refname` | List tags sorted by version, newest first |
| `git tag -l "v1.*"` | List all 1.x releases |

## Common Mistakes

- **Increasing MAJOR for marketing:** `v2.0.0` promises breaking changes. If nothing breaks, it is a MINOR release, however big the feature feels.
- **Hiding a breaking change in a PATCH:** renaming a setting or changing default behavior in `v1.4.3` breaks users who trusted the number. If it can break someone, it is not a patch.
- **Not resetting lower numbers:** after `v1.4.2`, the next feature release is `v1.5.0`, not `v1.5.2`.
- **Inconsistent prefixes:** mixing `1.5.0`, `v1.5.0`, and `release-1.5` in one project confuses sorting and tooling. Pick one style — `v1.5.0` is the most common for Git tags — and keep it.
- **Staying on 0.x forever, or jumping to 1.0.0 too early:** `v1.0.0` is a stability promise. Make it when users can rely on the interface, not before.

## Exercise

1. Your project is at `v0.9.0`. You fix a bug, then add a feature, then declare the first stable release. Write the three version numbers in order.
2. Starting from `v3.2.1`, write the next version for: a bug fix, a new feature, and a breaking change.
3. In a practice project, create annotated tags `v1.0.0`, `v1.1.0`, `v1.0.1`, and `v2.0.0-rc.1`, then list them with `git tag --sort=-v:refname` and check the order.

## Official References

This lesson follows the official Semantic Versioning specification and the official Git documentation:

- [Semantic Versioning 2.0.0 specification](https://semver.org/)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)

---

[Previous: Deleting Tags Locally and Remotely](45-deleting-tags-locally-and-remotely.md) · [Index](README.md) · [Next: Describing a Commit Relative to a Tag — `git describe`](47-describing-a-commit-relative-to-a-tag.md)
