# Lesson 38: Wiki

[النسخة العربية](../../ar/github/38-wiki.md)

## What it is

A wiki is a set of Markdown pages attached to a repository, separate from the code. It suits documentation that changes often and does not need code review: guides, FAQs, meeting notes, and design discussions. Under the hood it is its own Git repository, `OWNER/REPO.wiki.git`.

## Why you need it

- Non-developers can edit pages in the browser without touching code.
- Pages link to each other, forming a small documentation site.
- Because it is Git, you can also clone, edit, and push it locally.

## Practical Example

### Step 1: Enable the wiki

In **Settings → General → Features**, make sure **Wikis** is checked (it is on by default for many repositories).

### Step 2: Create the first page

Open the **Wiki** tab and create the home page.

### Step 3: Add structure

Create more pages and a custom sidebar with a page named `_Sidebar`.

## UI steps / Commands

```text
Repository → Wiki → Create the first page
```

```bash
# Edit the wiki locally like any repository
git clone https://github.com/OWNER/REPO.wiki.git
```

For a private repository, wiki access follows the repository's permissions.

## Try it on GitHub

[Wiki of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/wiki)

## Common Mistakes

- Putting documentation in the wiki that must match a specific release — versioned docs belong in the repository itself.
- A wiki with one orphaned page and no links; add a sidebar so pages are findable.
- Forgetting the wiki is a separate repository, so code pull requests never update it.

## Exercise

1. Create a wiki home page that links to two other pages.
2. Clone the wiki repository and push an edit from your computer.

## Official References

- [About wikis](https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis)
- [Adding or editing wiki pages](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages)

---

[⬅ Previous: README.md](37-readme-file.md) · [Index](README.md) · [Next: LICENSE ➡](39-license.md)
