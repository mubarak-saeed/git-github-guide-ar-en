# Lesson 33: GitHub Pages

[النسخة العربية](../../ar/github/33-github-pages.md)

## What it is

GitHub Pages publishes a static website — HTML, CSS, and JavaScript — directly from a repository. It is ideal for documentation, project sites, and personal pages. The site is served from a branch and folder you choose, or built and deployed by a GitHub Actions workflow.

## Why you need it

- Free hosting that updates itself on every push.
- Documentation lives next to the code it describes.
- A custom domain can be attached when you are ready.

## Practical Example

### Step 1: Prepare the content

Put an `index.html` (or Markdown, if you use Jekyll) in the repository root or a `docs/` folder.

### Step 2: Choose the source

Go to **Settings → Pages** and pick the branch and folder, or select **GitHub Actions** as the source.

### Step 3: Visit the site

GitHub shows the published URL, typically `https://OWNER.github.io/REPO/` for a project site.

## UI steps

```text
Repository → Settings → Pages
  → Build and deployment → Source: Deploy from a branch
  → Branch: main, Folder: /docs → Save
```

A user or organization site uses a repository named `OWNER.github.io` and is served at `https://OWNER.github.io/`. Pages serves static files only — no server-side code or databases.

## Try it on GitHub

[Pages settings of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/pages)

## Common Mistakes

- Expecting Pages to run PHP, Node, or a database — it serves static files only.
- Publishing from the wrong branch or folder, then wondering why the site is a 404.
- Using absolute paths like `/style.css` on a project site; the site lives under `/REPO/`, so prefer relative paths.

## Exercise

1. Publish a one-page site from a `docs/` folder.
2. Change the page, push, and confirm the live site updates.

## Official References

- [About GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages)
- [Creating a GitHub Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)
- [Configuring a publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

---

[⬅ Previous: CodeQL](32-codeql.md) · [Index](README.md) · [Next: GitHub Packages ➡](34-github-packages.md)
