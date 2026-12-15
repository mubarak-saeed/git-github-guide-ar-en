# Lesson 59: Git Aliases

[النسخة العربية](../../ar/git/59-git-aliases.md)

## What it is

An alias is a shortcut you define in your Git configuration: a short name that expands to a longer Git command. After defining `st` as `status -sb`, typing `git st` runs `git status -sb`.

Aliases live in your config under the `alias` section. They are personal: they are not committed, not cloned, and not shared with teammates unless you tell them.

```mermaid
flowchart LR
    A["git lg -5"] --> B{"Is lg a built-in<br/>Git command?"}
    B -->|"Yes"| C["Run the built-in"]
    B -->|"No"| D{"Is lg defined<br/>as an alias?"}
    D -->|"Yes"| E["Expand to the alias value<br/>and append extra arguments"]
    D -->|"No"| F["Error: not a git command"]
```

## Why you need it

- **Speed:** the commands you run dozens of times a day become two or three letters.
- **Your preferred defaults:** bake in the flags you always want, such as a graph view for `git log`.
- **Readable habits:** a named alias like `git unstage` is easier to remember than the exact flags.

## Practical Example

1. Define a few everyday aliases:

   ```bash
   git config --global alias.st "status -sb"
   git config --global alias.co "switch"
   git config --global alias.br "branch"
   git config --global alias.lg "log --oneline --graph --decorate"
   git config --global alias.last "log -1 --stat"
   git config --global alias.unstage "restore --staged"
   ```

2. Use them exactly like built-in commands. Extra arguments are appended to the expansion:

   ```bash
   git st
   git lg -5
   git unstage notes.txt
   ```

   `git lg -5` runs `git log --oneline --graph --decorate -5`, showing the last five commits as a graph.

3. List what you have defined:

   ```bash
   git config --global --get-regexp '^alias\.'
   ```

   ```text
   alias.st status -sb
   alias.co switch
   alias.br branch
   alias.lg log --oneline --graph --decorate
   alias.last log -1 --stat
   alias.unstage restore --staged
   ```

4. Remove one you no longer want:

   ```bash
   git config --global --unset alias.co
   ```

### Shell aliases

If the value starts with `!`, Git runs it as a shell command instead of a Git command, from the top-level directory of the repository:

```bash
git config --global alias.hello '!echo hello from a shell alias'
git hello
```

This is the escape hatch for multi-step shortcuts, for example `!git add -A && git status -sb`. Keep shell aliases short; anything complex belongs in a real script.

## Rules and Limits

| Rule | Detail |
|---|---|
| Aliases cannot override built-ins | `alias.status` is ignored; `git status` always runs the real command |
| Arguments are appended | `git lg -5` adds `-5` to the end of the expansion |
| Aliases can call aliases | `alias.lg` may expand to another alias name |
| `!` means shell | The rest runs in the shell, from the repository root |
| Aliases are personal | They live in `~/.gitconfig`, never in the repository |

## Commands

```bash
# Define aliases
git config --global alias.st "status -sb"
git config --global alias.lg "log --oneline --graph --decorate"
git config --global alias.unstage "restore --staged"

# Shell alias
git config --global alias.hello '!echo hello'

# List all aliases
git config --global --get-regexp '^alias\.'

# Remove one alias
git config --global --unset alias.st

# Edit the config file directly (aliases are under [alias])
git config --global --edit
```

## Common Mistakes

- **Trying to redefine a built-in:** `git config --global alias.status "log"` does nothing; Git ignores aliases that shadow real commands. Pick a different name.
- **Forgetting the quotes:** without them, the shell splits the value and only the first word is saved. Always quote the expansion.
- **Hiding dangerous operations behind friendly names:** an alias like `git undo` that runs `reset --hard` will eventually destroy work. Name destructive aliases so their danger is obvious, or do not create them.
- **Depending on aliases in documentation or scripts:** teammates and CI machines do not have your aliases. Write the full command in anything shared.
- **Over-abbreviating:** if you cannot remember what `git xq` does, it saves nothing. Alias the commands you truly run daily.
- **Expecting aliases to work outside Git:** `git st` works, plain `st` does not, unless you also define a shell alias in your shell profile.

## Exercise

1. Define `st`, `lg`, `last`, and `unstage` as shown above, then list them with `git config --global --get-regexp '^alias\.'`.
2. Run `git lg -3` and confirm the extra argument reached `git log`.
3. Create one shell alias with `!` and run it from a subfolder of a repository; notice it executes from the repository root.
4. Try defining `alias.status` and confirm `git status` still runs the built-in command; then remove the useless alias.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-config (aliases)](https://git-scm.com/docs/git-config)

---

[Previous: Commit Message Templates](58-commit-message-templates.md) · [Index](README.md) · [Next: Directory-Specific Configuration — Conditional Includes](60-directory-specific-configuration.md)
