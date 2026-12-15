# Lesson 39: LICENSE

[النسخة العربية](../../ar/github/39-license.md)

## What it is

A license file states what others may legally do with your code: use it, modify it, sell it, or none of these. Without a license, default copyright applies and others have no permission to reuse your work — even if the repository is public. GitHub detects common licenses and shows them on the repository page.

## Why you need it

- It turns “publicly visible” into “legally reusable” — or deliberately not.
- Contributors and companies check the license before adopting a project.
- Choosing a standard license avoids writing legal text yourself.

## Practical Example

### Step 1: Choose a license

Compare options at choosealicense.com: MIT is short and permissive; Apache-2.0 adds patent terms; GPL requires derivatives to stay open.

### Step 2: Add the file

Create `LICENSE` (or `LICENSE.md`) in the root with the full license text and your name and year where required.

### Step 3: Verify detection

GitHub shows the license name on the repository home page when it recognizes the file.

## UI steps

```text
Repository → Add file → Create new file → name it LICENSE
→ GitHub offers “Choose a license template”
```

Keep the license text unchanged except for the copyright line; edited license text may no longer be detected — or valid.

## Try it on GitHub

[LICENSE of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/blob/main/LICENSE)

## Common Mistakes

- Assuming public means free to use. Without a license, it is not.
- Picking a license whose conditions you do not understand, especially copyleft (GPL) obligations.
- Adding a license to code you do not own, or that includes others' work under different terms.

## Exercise

1. Read the summaries of MIT, Apache-2.0, and GPL-3.0 and note one difference between each pair.
2. Add the license that fits your project and confirm GitHub detects it.

## Official References

- [Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
- [Choose an open source license](https://choosealicense.com/)

---

[⬅ Previous: Wiki](38-wiki.md) · [Index](README.md) · [Next: CONTRIBUTING.md ➡](40-contributing-file.md)
