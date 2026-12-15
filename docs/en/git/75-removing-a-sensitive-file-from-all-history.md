# Lesson 75: Removing a Sensitive File from All History — `git filter-repo`

[النسخة العربية](../../ar/git/75-removing-a-sensitive-file-from-all-history.md)

## What it is

Deleting a file in a new commit does **not** remove it from history: anyone can still open the old commit and read it. If a secret — an API key, a password, a `.env` file — was ever committed, removing it requires rewriting **every** commit that contains it.

The recommended tool is `git filter-repo`. It is not bundled with Git, but the official Git documentation for the older `git filter-branch` explicitly recommends it instead, because it is much faster and safer. It rewrites the whole repository: every affected commit gets a new hash.

```mermaid
flowchart LR
    A["History with .env<br/>in old commits"] -->|"git filter-repo<br/>--invert-paths --path .env"| B["History without .env<br/>(all hashes changed)"]
    A -.->|"first!"| C["Rotate / revoke<br/>the secret"]
```

## Why you need it

- A secret was committed and pushed, even briefly.
- A huge file was committed by mistake and bloats every clone.
- Personal data must be purged from a repository's history.

## Step 0: Rotate the secret first

> **Rewriting history does not un-leak a secret.** Once pushed, assume it was copied: bots scan public pushes within seconds, and every existing clone still contains it.

Before anything else, revoke or rotate the exposed credential at its provider, then clean the history. Cleaning without rotating leaves a valid secret in unknown hands.

## Installing `git filter-repo`

`filter-repo` is a Python tool. The official installation methods include:

```bash
# With pip (Python 3.6 or newer)
pip install git-filter-repo

# Or with your system package manager, where available
# e.g. apt install git-filter-repo, brew install git-filter-repo
```

Verify the installation:

```bash
git filter-repo --version
```

## Practical Example

Work in a **fresh clone**, not your everyday working copy — `filter-repo` refuses to run in a repository that is not a fresh clone unless you pass `--force`, and it removes the `origin` remote when it finishes, to prevent accidental pushes of half-cleaned history.

1. Clone a fresh copy:

   ```bash
   git clone https://github.com/you/your-repo.git cleaned-repo
   cd cleaned-repo
   ```

2. Remove the sensitive file from every commit:

   ```bash
   git filter-repo --invert-paths --path .env
   ```

   `--path .env` selects the file; `--invert-paths` means "keep everything *except* the selected paths". To remove several files, repeat `--path`. To remove a folder, use `--path folder/`.

   To scrub a secret *string* from file contents instead, prepare a replacements file and use `--replace-text replacements.txt`, where each line is the literal secret to replace (optionally followed by `==>replacement`).

3. Verify the file is gone from all history:

   ```bash
   git log --all --oneline -- .env
   ```

   This must print nothing. Also search the contents for the secret value itself:

   ```bash
   git log --all -p -S "the-secret-value" --oneline
   ```

4. Re-add the remote and force-push the cleaned history:

   ```bash
   git remote add origin https://github.com/you/your-repo.git
   git push --force --all
   git push --force --tags
   ```

5. Tell every collaborator to **delete their old clone and re-clone**. If anyone pushes from an old clone, the secret comes straight back. Merging old and new history reintroduces everything you removed.

## Warnings

- **All hashes change.** Open pull requests, forks, and references to old commits break or keep the old data. On GitHub, pull request refs and cached views can retain removed content; GitHub's documentation (below) explains when to contact GitHub Support to purge cached views and references.
- **Forks keep their own copies.** Cleaning your repository does nothing to forks — another reason rotation comes first.
- **Do not use `git filter-branch`:** it is deprecated, slow, and has many pitfalls; the Git documentation itself directs you to `filter-repo`.
- **Add the file to `.gitignore`** and consider a secret-scanning hook or GitHub secret scanning so it does not happen again (Lesson 90).

## Commands

| Command | What it does |
|---|---|
| `pip install git-filter-repo` | Install the tool |
| `git filter-repo --invert-paths --path .env` | Remove `.env` from every commit |
| `git filter-repo --replace-text replacements.txt` | Scrub secret strings from contents |
| `git log --all --oneline -- .env` | Verify the file is gone from history |
| `git push --force --all` / `--tags` | Publish the cleaned history |
| `git filter-repo --analyze` | Report which files bloat the repository |

## Common Mistakes

- **Only deleting the file in a new commit:** the secret remains readable in old commits. `git rm --cached` (Lesson 12) stops future tracking; it does not purge history.
- **Cleaning history but not rotating the secret:** the most dangerous mistake. Treat the secret as compromised.
- **Running `filter-repo` in your main working copy:** use a fresh clone, as the tool expects; `--force` bypasses its safety checks.
- **Forgetting tags and other branches:** push with `--all` and `--tags`, or old refs will keep the secret reachable on the remote.
- **Letting collaborators keep old clones:** one push from an old clone restores the secret. Everyone re-clones.

## Exercise

1. In a practice repository (never a real secret), commit a fake `.env` file, then remove it in a later commit. Confirm `git log --all -p -- .env` still shows its contents.
2. Install `git filter-repo`, clone your practice repository fresh, and purge `.env` with `--invert-paths`.
3. Verify `git log --all --oneline -- .env` prints nothing, and note how the commit hashes changed.
4. Add `.env` to `.gitignore` in the cleaned repository.

## Official References

This lesson follows the official Git and GitHub documentation:

- [Git documentation: git-filter-branch](https://git-scm.com/docs/git-filter-branch) — recommends `git filter-repo` instead
- [git-filter-repo project](https://github.com/newren/git-filter-repo)
- [GitHub Docs: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

---

[Previous: Splitting a Large Commit](74-splitting-a-large-commit.md) · [Index](README.md) · [Next: Replacing a Commit Temporarily — `git replace`](76-replacing-a-commit-temporarily.md)
