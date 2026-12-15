# Lesson 88: Conventional Commits

[النسخة العربية](../../ar/git/88-conventional-commits.md)

## What it is

**Conventional Commits** is a specification for commit messages that makes history readable by both humans and tools. Every message follows this shape:

```text
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

Common types are:

| Type | Meaning |
|---|---|
| `feat` | A new feature |
| `fix` | A bug fix |
| `docs` | Documentation only |
| `refactor` | Code change that neither fixes a bug nor adds a feature |
| `test` | Adding or correcting tests |
| `chore` | Maintenance that does not change application code |
| `perf` | A performance improvement |
| `style` | Formatting that does not change meaning |

An optional **scope** in parentheses names the area: `feat(api): add token login`. A **breaking change** is marked with `!` before the colon — `feat(api)!: require token` — and/or a `BREAKING CHANGE:` footer explaining what broke. Under Semantic Versioning, `fix` maps to a patch release, `feat` to a minor release, and a breaking change to a major release, which is why tools can generate changelogs and version bumps from these messages.

```mermaid
flowchart LR
    M["feat(api)!: require token on every request"] --> T["type: feat"]
    M --> S["scope: api"]
    M --> B["!: breaking change"]
    M --> D["description: require token..."]
    T --> V[Tools derive changelog + version bump]
    B --> V
```

## Why you need it

- History becomes scannable: the type alone tells a reader what kind of change each commit is.
- Changelogs and Semantic Versioning bumps can be generated automatically and reliably.
- Reviewers and future you can search history by type, for example all fixes since the last release.
- The format forces a clear, short description of one atomic change (previous lesson).

## Practical Example

### Step 1: Write everyday commits in the format

```bash
git commit -m "feat: add login form"
git commit -m "fix: prevent login crash on empty password"
git commit -m "docs: document greeting"
git commit -m "chore(release): bump version to 1.1.0"
```

### Step 2: Mark a breaking change

```bash
printf 'api v2\n' > api.txt
git add api.txt
git commit -m "feat(api)!: require token on every request" \
  -m "BREAKING CHANGE: anonymous requests are no longer accepted."
```

### Step 3: Verify the message

```bash
git log -1 --format='%s%n%b'
```

Output:

```text
feat(api)!: require token on every request
BREAKING CHANGE: anonymous requests are no longer accepted.
```

The subject carries the type, scope, breaking marker, and description; the footer spells out the impact for anyone upgrading.

## Commands

| Command | What it does |
|---|---|
| `git commit -m "feat: add search box"` | A feature commit |
| `git commit -m "fix(auth): reject expired tokens"` | A fix with a scope |
| `git commit -m "feat(api)!: require token"` | A breaking change, marked with `!` |
| `git commit -m "feat: ..." -m "BREAKING CHANGE: ..."` | Breaking change explained in a footer |
| `git log --oneline -10` | Scan history by type at a glance |
| `git log --grep='^fix' --oneline` | List fix commits only |
| `git log -1 --format='%s%n%b'` | Show the full message of the last commit |

## Common Mistakes

- **Inventing types** such as `update:`, `change:`, or `misc:`: tools and teammates expect the standard set. Pick the closest standard type.
- **Hiding a breaking change:** if existing users must change their code or configuration, mark it with `!` and a `BREAKING CHANGE:` footer — never let it slip in as a plain `feat`.
- **Vague descriptions** such as `fix: bug` or `feat: stuff`: the description must say what changed, in the imperative mood: "add", "prevent", "require".
- **Capitalizing or ending the description with a period inconsistently:** pick one style — commonly lowercase, no trailing period — and keep it uniform.
- **One message for several changes:** Conventional Commits assumes atomic commits. Split the change first, then label each part.
- **Using `chore` for everything:** a user-visible fix labeled `chore` disappears from the generated changelog. Label by real impact.

## Exercise

1. In a practice repository, make one commit of each type: `feat`, `fix`, `docs`, and `chore`, each with a clear description.
2. Make a fifth commit with a scope, such as `fix(auth): ...`.
3. Make a sixth commit that is a breaking change, using both `!` and a `BREAKING CHANGE:` footer.
4. Run `git log --oneline -6` and `git log --grep='^fix' --oneline`, and confirm the history is easy to scan and filter.

## Official References

- [Conventional Commits specification](https://www.conventionalcommits.org/en/v1.0.0/)
- [Semantic Versioning](https://semver.org/)
- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Git documentation: git-log](https://git-scm.com/docs/git-log)

---

[Previous: Atomic commits](87-atomic-commits.md) · [Index](README.md) · [Next: Reviewing changes before committing](89-reviewing-changes-before-committing.md)
