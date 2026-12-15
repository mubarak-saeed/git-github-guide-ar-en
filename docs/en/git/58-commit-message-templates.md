# Lesson 58: Commit Message Templates

[النسخة العربية](../../ar/git/58-commit-message-templates.md)

## What it is

A commit message template is a text file Git loads into your editor every time you run `git commit` without `-m`. Instead of an empty editor, you start from a skeleton with prompts for the subject, the reason for the change, and anything your team always wants recorded.

Lines starting with `#` are comments: Git strips them from the final message, so the template can explain itself without polluting the history.

```mermaid
flowchart LR
    A["git commit<br/>(no -m)"] --> B["Editor opens with<br/>the template loaded"]
    B --> C["You fill in the blanks<br/>and delete what you do not need"]
    C --> D["Comment lines are stripped"]
    D --> E["Commit created with<br/>the remaining text"]
```

## Why you need it

- **Consistent messages:** every commit follows the same shape (for example Conventional Commits, Lesson 7) without memorizing the format.
- **Better explanations:** prompts like "Why is this change needed?" produce messages your future self can actually use.
- **Faster writing:** filling in blanks beats staring at an empty editor.

## Practical Example

1. Create the template file, for example `~/.gitmessage`:

   ```text
   # type(scope): short summary, 50 characters or fewer

   # Why is this change needed?

   # What changed, and how was it tested?

   # Related issue: #
   ```

2. Tell Git to use it:

   ```bash
   git config --global commit.template ~/.gitmessage
   ```

3. Stage a change and commit **without** `-m`:

   ```bash
   git add notes.txt
   git commit
   ```

   The editor opens with the template already loaded, followed by Git's usual commented status summary. Replace the comment prompts with real text, for example:

   ```text
   docs: explain the setup steps

   New contributors kept asking how to run the project,
   so the README now lists the exact commands.

   Tested by following the steps in a clean folder.
   ```

4. Save and close the editor. The commit message contains only your text; every `#` line is gone. Verify with:

   ```bash
   git log -1
   ```

### Sharing a template with a project

The template file itself can be committed to the repository (often named `.gitmessage`), but Git will not pick it up automatically after cloning — configuration is never cloned. Each developer opts in once:

```bash
git config commit.template .gitmessage
```

Run inside the repository, this stores the setting locally for that project only. Document the command in the project's contributing guide.

## Related Settings

| Setting | Effect |
|---|---|
| `commit.template` | Path of the template file loaded into the editor |
| `commit.cleanup=strip` | Default: remove comment lines and trailing whitespace |
| `commit.cleanup=scissors` | Cut everything below a scissors line; useful with `git commit -v` |
| `commit.cleanup=verbatim` | Keep the message exactly as written, comments included |
| `commit.verbose=true` | Always show the diff in the editor, like `git commit -v` |

Note that `git commit -m "..."` and `git commit -F file` bypass the template completely — it only applies when the editor opens.

## Commands

```bash
# Create and register a personal template
git config --global commit.template ~/.gitmessage

# Register a project template (inside the repository)
git config commit.template .gitmessage

# Check which template is configured
git config --get commit.template

# Remove the setting again
git config --global --unset commit.template

# Commit using the template (editor opens)
git commit

# See the resulting message
git log -1
```

## Common Mistakes

- **Leaving the prompt comments in place and expecting them in the message:** comment lines are stripped by design. Write your real text on non-comment lines.
- **Leaving placeholder text uncommented:** if the template contains a real line like `type(scope): summary` without `#`, it will end up in commits whenever someone forgets to edit it. Keep prompts as comments, or make them obviously editable.
- **Expecting `-m` to use the template:** it does not. The template appears only when the editor opens.
- **Assuming the team shares your template automatically:** committing `.gitmessage` is not enough; each developer must set `commit.template` once.
- **Wrong path after moving the file:** Git then fails to load the template. Check with `git config --get commit.template` and confirm the file exists.
- **Setting `commit.cleanup=verbatim` and keeping comments:** with verbatim cleanup, every `#` prompt line lands in the history. Leave cleanup at its default unless you have a specific reason.

## Exercise

1. Create `~/.gitmessage` with a subject prompt, a "why" prompt, and a "how was it tested" prompt, all as comment lines.
2. Register it with `git config --global commit.template ~/.gitmessage`.
3. In a practice project, make a change and commit without `-m`; fill in the template and confirm with `git log -1` that no comment lines survived.
4. Commit once with `-m` and notice the template does not appear.
5. Move the template into the practice repository as `.gitmessage`, commit it, and register it locally with `git config commit.template .gitmessage`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Git documentation: git-config (`commit.template`, `commit.cleanup`)](https://git-scm.com/docs/git-config)

---

[Previous: Git Hooks](57-git-hooks.md) · [Index](README.md) · [Next: Git Aliases](59-git-aliases.md)
