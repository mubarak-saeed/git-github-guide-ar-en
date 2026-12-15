# Lesson 37: README.md

[النسخة العربية](../../ar/github/37-readme-file.md)

## What it is

The `README.md` is the front page of your repository. GitHub renders it below the file list, and it is usually the first thing a visitor, employer, or future you will read. A good README says what the project is, how to run it, and where to go next — in the first screen.

## Why you need it

- Visitors decide in seconds whether the project is alive and useful.
- Setup instructions in the README prevent repeated questions.
- It is rendered Markdown, so links, images, and tables work.

## Practical Example

### Step 1: Create the file

Add `README.md` in the repository root (GitHub also recognizes it in `docs/` and `.github/`).

### Step 2: Write the essentials

Title, one-line description, screenshot or demo link, installation, usage, and license.

### Step 3: Check the rendering

Open the repository home page and read it as a stranger would.

## Commands / Markdown

````markdown
# Project Name

One sentence: what it does and who it is for.

## Quick start

```bash
git clone https://github.com/OWNER/REPO.git
cd REPO
npm install && npm start
```

## License

MIT — see [LICENSE](../../../LICENSE).
````

## Try it on GitHub

[README of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/blob/main/README.md)

## Common Mistakes

- A README that only repeats the project name, with no install or usage steps.
- Absolute links to your own repository that break in forks; prefer relative paths.
- Instructions that no longer match the code. Update the README in the same pull request that changes behavior.

## Exercise

1. Write a README with a description, quick start, and license section.
2. Ask someone unfamiliar with the project to follow it and note where they get stuck.

## Official References

- [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)

---

[⬅ Previous: Deployments](36-deployments.md) · [Index](README.md) · [Next: Wiki ➡](38-wiki.md)
