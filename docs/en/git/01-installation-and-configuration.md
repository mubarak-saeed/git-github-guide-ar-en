# Lesson 1: Installation and Configuration — `git config`

[النسخة العربية](../../ar/git/01-installation-and-configuration.md)

## What it is

Git tracks how your project files change over time: who changed what, and when.
Before you can use it, you need two things:

1. **Install Git** on your computer.
2. **Configure it** with your name and email address, so Git knows who made each change.

## Why you need it

- Without installing Git, there are no Git commands on your computer at all.
- Without a name and email, Git cannot record who authored each commit.
- You configure it once, and that setup applies to every project on your computer.

```mermaid
flowchart LR
    A[Install Git] --> B[Check the version]
    B --> C[Set your name and email]
    C --> D[Ready to create your first repository]
```

## Practical Example

### Step 1: Install Git for your operating system

**Windows** — download it from [git-scm.com](https://git-scm.com/download/win) and install it with the default options, or install it from a terminal:

```powershell
winget install --id Git.Git -e
```

**macOS**:

```bash
brew install git
```

Or, without Homebrew:

```bash
xcode-select --install
```

**Linux** — Debian and Ubuntu:

```bash
sudo apt update
sudo apt install git
```

Fedora:

```bash
sudo dnf install git
```

### Step 2: Verify the installation

Open a new terminal (Terminal, PowerShell, or Git Bash) and run:

```bash
git --version
```

If you see a line such as `git version 2.43.0`, the installation worked. Your version number may be different — that is normal.

### Step 3: Tell Git who you are

Replace the name and email with your real details. Ideally, use the same email address as your GitHub account:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

The `--global` flag means: apply this setting to every project on this computer.

### Step 4: Make `main` the default branch

```bash
git config --global init.defaultBranch main
```

Every new repository will now start with a branch named `main`, which is the common convention today.

### Step 5 (optional): Set your text editor

If you use VS Code:

```bash
git config --global core.editor "code --wait"
```

### Step 6: Review your configuration

```bash
git config --global --list
```

You should see lines like these:

```text
user.name=Your Name
user.email=you@example.com
init.defaultbranch=main
```

## Commands

```bash
# Verify the installation
git --version

# Basic setup (run once)
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main

# List all settings
git config --global --list

# Show a single setting
git config user.name
git config user.email

# Project-only setting (no --global; run it inside the project folder)
git config user.email "work@example.com"
```

> Note: A project-only setting (without `--global`) overrides the global setting inside that project only. This is useful when your work email differs from your personal email.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| `git: command not found`, or Git is "not recognized" | Git is not installed, or the terminal was already open before installation. Close the terminal and open a new one; if the error persists, reinstall Git. |
| Forgetting the quotes around your name | Your name contains a space, so wrap it in quotes: `"Your Name"`. Otherwise Git takes only the first word or reports an error. |
| Using a different email from your GitHub account | Your commits will not be linked to your GitHub account. Use the same email address registered on that account. |
| Using `--global` inside a project that needs its own setting | A global setting applies to every project. For a project-only setting, drop `--global` and run the command inside the project folder. |

## Exercise

1. Install Git on your computer if it is not already installed.
2. Run `git --version` and note your version number.
3. Set your name, email, and the default branch `main`.
4. Run `git config --global --list` and confirm all three values are correct.

## Official References

This lesson follows the official Git documentation:

- [Git documentation: git-config](https://git-scm.com/docs/git-config)
- [Pro Git: First-Time Git Setup](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup)

---

[⬅ Previous: Git Path Index](README.md) · [Index](README.md) · [Next: Creating a Repository ➡](02-creating-a-repository.md)
