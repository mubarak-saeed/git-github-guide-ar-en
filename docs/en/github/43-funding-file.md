# Lesson 43: FUNDING.yml

[النسخة العربية](../../ar/github/43-funding-file.md)

## What it is

`FUNDING.yml` adds a **Sponsor** button to your repository, linking to the ways people can financially support the project: GitHub Sponsors, Patreon, Open Collective, Ko-fi, and other platforms, plus up to four custom URLs. The file lives in the `.github/` folder.

## Why you need it

- Users who benefit from your work can support it in one click.
- All funding links are declared in one small, reviewable file.
- The button appears on the repository page and in the sponsor listings.

## Practical Example

### Step 1: Join a funding platform

For GitHub Sponsors, enroll your account first; other platforms just need your username or URL.

### Step 2: Create the file

Add `.github/FUNDING.yml` with one key per platform you use.

### Step 3: Check the button

Open the repository page and confirm the **Sponsor** button appears.

## YAML

```yaml
# .github/FUNDING.yml
github: [OWNER]
patreon: your-username
ko_fi: your-username
custom: ["https://example.com/donate"]
```

Only include platforms where you actually have an account; remove the keys you do not use.

## Try it on GitHub

[Expected FUNDING.yml location in this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/blob/main/.github/FUNDING.yml)

## Common Mistakes

- Placing the file in the repository root instead of `.github/`, so no button appears.
- Listing a GitHub Sponsors username that is not enrolled in the program.
- Linking to funding pages that are empty or abandoned.

## Exercise

1. Create `.github/FUNDING.yml` with at least one real funding link.
2. Reload the repository page and find the Sponsor button.

## Official References

- [Displaying a sponsor button in your repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository)
- [About GitHub Sponsors](https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors)

---

[⬅ Previous: SECURITY.md](42-security-policy.md) · [Index](README.md) · [Next: Stars & Watch ➡](44-stars-and-watch.md)
