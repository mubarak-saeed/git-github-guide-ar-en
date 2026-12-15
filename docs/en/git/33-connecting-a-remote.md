# Lesson 33: Connecting a Remote — `git remote`

[النسخة العربية](../../ar/git/33-connecting-a-remote.md)

## What it is

A **remote** is a named link from your local repository to another copy of the same repository, usually on GitHub. The name is a short nickname — most often `origin` — so you do not have to type the full URL every time you fetch or push.

`git remote` manages these links: listing them, adding a new one, renaming, changing the URL, and removing one.

When you clone a repository (Lesson 3), Git creates the `origin` remote for you automatically. You add a remote yourself when you started locally with `git init` and later created an empty repository on GitHub, or when you need a second link — for example, to the original project you forked (Lesson 40).

```mermaid
flowchart LR
    A[Local repository] -->|"origin<br/>https://github.com/username/repository.git"| B[Remote repository<br/>on GitHub]
    A -.->|"upstream (optional second remote)"| C[Original project]
```

## Why you need it

- To publish a project you started on your computer: create an empty repository on GitHub, connect it as `origin`, then push (Lesson 36).
- To check where your repository will fetch from and push to before you sync — a wrong URL means pushing to the wrong place.
- To fix the link after a repository is renamed or moved on GitHub, instead of cloning again.
- To connect a second remote, such as `upstream` for a fork, without disturbing `origin`.

## Practical Example

### Step 1: See the current remotes

```bash
git remote -v
```

In a fresh `git init` project this prints nothing — there is no remote yet. In a cloned project you will see two lines:

```text
origin  https://github.com/username/repository.git (fetch)
origin  https://github.com/username/repository.git (push)
```

One line is the URL Git fetches from, the other is the URL it pushes to. They are normally the same.

### Step 2: Add a remote

Create an empty repository on GitHub first (without a README, so the first push is clean), copy its URL, then connect it:

```bash
git remote add origin https://github.com/username/repository.git
```

Adding a remote only saves the link in your local configuration. Nothing is uploaded or downloaded yet.

### Step 3: Verify the link

```bash
git remote -v
git remote show origin
```

`git remote show origin` prints more detail: the fetch and push URLs, the remote's default branch (`HEAD branch`), which remote branches are tracked, and which local branch pulls from and pushes to which remote branch. Note that it contacts the remote, so it needs a network connection when the URL is on GitHub.

### Step 4: Change the URL when the repository moves

If the repository is renamed or transferred on GitHub, update the saved URL instead of re-cloning:

```bash
git remote set-url origin https://github.com/username/new-name.git
git remote get-url origin
```

### Step 5: Rename or remove a remote

```bash
git remote rename origin upstream
git remote remove upstream
```

Renaming also updates the tracking configuration of branches that pointed at the old name. Removing a remote deletes only the link and its remote-tracking branches (such as `origin/main`) — your local branches and commits are untouched.

## Commands

| Command | What it does |
|---|---|
| `git remote` | List remote names only |
| `git remote -v` | List remotes with their fetch and push URLs |
| `git remote add origin <url>` | Connect a new remote named `origin` |
| `git remote show origin` | Show details of one remote, including tracked branches |
| `git remote set-url origin <new-url>` | Change the URL of an existing remote |
| `git remote get-url origin` | Print the saved URL of a remote |
| `git remote rename origin upstream` | Rename a remote and update branch tracking |
| `git remote remove origin` | Remove the link (local work is not deleted) |

## Common Mistakes

- **Adding a remote that already exists:** `git remote add origin ...` fails with `error: remote origin already exists.` Check with `git remote -v` first; to change the address, use `git remote set-url` instead.
- **Expecting `git remote add` to upload or download:** it only saves the link. You still need `git push` to publish and `git fetch` or `git pull` to receive.
- **Pasting the browser URL of a file or branch page:** use the repository URL from the green **Code** button on GitHub, ending in `.git`.
- **Confusing the remote name with a branch:** `origin` is the link; `origin/main` is the remote-tracking branch — your local record of where `main` was on that remote at the last fetch.
- **Removing a remote out of fear of losing work:** `git remote remove` never deletes local commits. It only forgets the address.

## Exercise

1. In a practice project created with `git init`, run `git remote -v` and confirm it prints nothing.
2. Create an empty repository on GitHub (or use a second local folder as the URL, for example `git remote add origin ../backup.git`), add it as `origin`, and verify with `git remote -v` and `git remote show origin`.
3. Add a second remote named `backup` with the same URL, list the remotes, then remove `backup`.
4. Rename `origin` to `upstream`, check `git remote -v`, then rename it back to `origin`.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-remote](https://git-scm.com/docs/git-remote)
- [Pro Git: Working with Remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)

---

[Previous: Seeing Who Last Changed Each Line — `git blame`](32-seeing-who-last-changed-each-line.md) · [Index](README.md) · [Next: Fetching Without Merging — `git fetch`](34-fetching-without-merging.md)
