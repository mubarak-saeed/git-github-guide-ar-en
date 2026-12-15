# Lesson 60: Directory-Specific Configuration — Conditional Includes

[النسخة العربية](../../ar/git/60-directory-specific-configuration.md)

## What it is

Your global `~/.gitconfig` applies to every repository. Conditional includes let Git load an extra config file only when a condition matches — most commonly, when the repository lives under a specific directory. The classic use is one identity for work projects and another for personal projects, selected automatically by folder.

```mermaid
flowchart TD
    A["Git reads ~/.gitconfig"] --> B{"Repository under ~/work/?"}
    B -->|"Yes"| C["Also load ~/.gitconfig-work<br/>(work name, email, signing key)"]
    B -->|"No"| D{"On a release/** branch?"}
    D -->|"Yes"| E["Also load ~/.gitconfig-release"]
    D -->|"No"| F["Use the global settings as they are"]
```

The mechanism has two parts: `include.path` loads a file unconditionally, and `includeIf.<condition>.path` loads it only when the condition is true. Included values are read at the point of the include, so later settings override earlier ones.

## Why you need it

- **Separate identities:** commits in `~/work/` use your work email; commits in `~/personal/` use your personal email — no manual switching, no wrong-author commits.
- **Per-context signing and SSH:** a different signing key (Lesson 61) or SSH key (Lesson 62) per directory.
- **Safer defaults at work:** for example `core.hooksPath` or a stricter template only inside company projects.

## Practical Example

1. Keep your personal identity in `~/.gitconfig` as usual, and create `~/.gitconfig-work` with the work identity:

   ```ini
   [user]
       name = Your Name
       email = you@company.example
   ```

2. Add the conditional include at the **end** of `~/.gitconfig`, so its values win:

   ```ini
   [includeIf "gitdir:~/work/"]
       path = ~/.gitconfig-work
   ```

   The trailing slash matters: a `gitdir` pattern ending in `/` matches everything under that directory.

3. Verify from inside a work repository and a personal one:

   ```bash
   cd ~/work/some-project
   git config user.email
   # you@company.example

   cd ~/personal/some-project
   git config user.email
   # your personal email
   ```

4. When you are unsure which file a value came from, ask Git:

   ```bash
   git config --show-origin --get user.email
   ```

   ```text
   file:/home/you/.gitconfig-work	you@company.example
   ```

### Other conditions

```ini
# Case-insensitive directory match (useful on Windows/macOS)
[includeIf "gitdir/i:~/Work/"]
    path = ~/.gitconfig-work

# Only on release branches
[includeIf "onbranch:release/**"]
    path = ~/.gitconfig-release

# Only when the repository has a remote matching this URL pattern
[includeIf "hasconfig:remote.*.url:https://github.com/company/**"]
    path = ~/.gitconfig-company
```

## Conditions at a Glance

| Condition | Matches when |
|---|---|
| `gitdir:<pattern>` | The repository's `.git` directory is under the pattern |
| `gitdir/i:<pattern>` | Same, case-insensitively |
| `onbranch:<pattern>` | The current branch name matches the pattern |
| `hasconfig:remote.*.url:<pattern>` | A remote URL matches the pattern |

Pattern details worth knowing:

- `~/` expands to your home directory.
- A pattern ending in `/` automatically gets `**` appended, so `gitdir:~/work/` covers all repositories below `~/work/`.
- A pattern not starting with `~/`, `./`, or `/` is treated as `**/<pattern>`, matching at any depth.
- The `path` of the included file may start with `~/`, or be relative to the file containing the include.

## Commands

```bash
# Which identity applies here?
git config user.name
git config user.email

# Where did that value come from?
git config --show-origin --get user.email

# Show every value and its origin
git config --list --show-origin

# Add an unconditional include (always loaded)
git config --global include.path ~/.gitconfig-aliases
```

## Common Mistakes

- **Missing trailing slash:** `gitdir:~/work` without the slash does not mean "everything under work" the way most people expect. End directory patterns with `/`.
- **Putting the include before the values it should override:** includes are expanded where they appear. Place conditional includes at the end of `~/.gitconfig` so the conditional file wins.
- **Testing outside a repository:** `gitdir` and `onbranch` conditions need a repository context. Run your checks inside an actual project folder.
- **Expecting `onbranch` to work before the first commit or on a detached HEAD:** there is no branch name to match yet, so the include simply does not apply.
- **Committing identity files to a project:** `~/.gitconfig-work` is personal machine configuration. It belongs in your home directory, never in a repository.
- **Forgetting that local config still wins:** a `user.email` set with plain `git config` inside one repository overrides every include. Check `--show-origin` when a value surprises you.

## Exercise

1. Create `~/work/demo` and `~/personal/demo`, initialize a repository in each, and set your personal identity globally.
2. Create `~/.gitconfig-work` with a different email and add the `includeIf "gitdir:~/work/"` block to `~/.gitconfig`.
3. In both repositories, run `git config user.email` and `git config --show-origin --get user.email`; confirm each folder resolves to the right identity and file.
4. Add an `onbranch:release/**` include that changes `user.name`, create a `release/1.0` branch in one repository, and watch the name change when you switch branches.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-config (conditional includes)](https://git-scm.com/docs/git-config)

---

[Previous: Git Aliases](59-git-aliases.md) · [Index](README.md) · [Next: Signing Commits and Tags](61-signing-commits-and-tags.md)
