# Lesson 46: Profile README

[النسخة العربية](../../ar/github/46-profile-readme.md)

## What it is

A **profile README** is a Markdown file shown at the top of your GitHub profile. It lives in a special public repository whose name exactly matches your username, in a `README.md` file at its root.

## Why you need it

- It introduces you to visitors: who you are, what you build, and where to reach you.
- It can highlight featured projects, skills, and current work in one place.
- It turns your profile from a list of repositories into a short portfolio page.

## Practical Example

1. Create a new **public** repository named exactly your username (for example `mubarak-saeed/mubarak-saeed`). GitHub shows a hint that it is a special repository.
2. Initialize it with a `README.md`.
3. Edit the README: a one-line introduction, your main technologies, links to featured projects, and contact links.
4. Commit the change and open your profile to see the README rendered at the top.

## Commands

```markdown
# Hi, I'm Your Name

Full-stack developer building web and mobile products.

- Working with: Laravel, Flutter, Next.js
- Featured project: [Project name](https://example.com)
- Reach me: [LinkedIn](https://www.linkedin.com/)
```

You can also clone and edit it locally:

```bash
git clone https://github.com/OWNER/OWNER.git
cd OWNER
# edit README.md, then commit and push
git add README.md
git commit -m "Update profile README"
git push
```

## Try it on GitHub

➡ [Create the special repository named after your username](https://github.com/new)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Naming the repository differently from your username | It must match your username exactly, or GitHub will not show it on your profile. |
| Making the repository private | The profile README repository must be public to appear. |
| Writing a long autobiography | Keep it scannable: a few lines, featured work, and links beat a wall of text. |
| Claiming skills or stats you cannot support | Only publish what you can demonstrate; visitors may check your repositories. |

## Exercise

1. Create your username repository with a README.
2. Add an introduction, three technologies, and one featured project link.
3. Open your profile in a private/incognito window to see what visitors see.

## Official References

- [Managing your profile README](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme)
- [About your profile](https://docs.github.com/en/account-and-profile/concepts/personal-profile)

---

[⬅ Previous: Sponsors](45-sponsors.md) · [Index](README.md) · [Next: Achievements ➡](47-achievements.md)
