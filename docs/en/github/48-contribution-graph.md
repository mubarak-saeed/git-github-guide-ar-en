# Lesson 48: Contribution Graph

[النسخة العربية](../../ar/github/48-contribution-graph.md)

## What it is

The **contribution graph** is the calendar of squares on your profile showing your activity over the past year. Darker squares mean more contributions that day; below it, a timeline lists your recent work.

## Why you need it

- It shows consistency and recent activity at a glance.
- It helps you reflect on your own habits over time.
- With private contributions enabled, it can reflect work in private repositories without revealing details.

## Practical Example

1. Open your profile and find the contribution calendar.
2. Hover a square to see the date and contribution count; use the year links to view earlier years.
3. Click **Contribution settings** above the calendar to show or hide private contributions.
4. If a commit is missing, check the usual causes below before assuming data loss.

## UI Steps

1. Your profile → contribution calendar → hover a day for details.
2. **Contribution settings** → **Private contributions** to include anonymized private activity.
3. Scroll to the activity timeline, or click a year, to review older work.

Contributions that count include commits to a repository's default (or `gh-pages`) branch, opened issues and pull requests, reviews, and discussions — when the commit email is associated with your account.

## Try it on GitHub

➡ [View a profile contribution graph](https://github.com/mubarak-saeed)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Committing with an email not linked to your account | Add that email to your GitHub account, or set `git config user.email` to your account email; past commits count once the email is associated. |
| Committing only to a feature branch | Commits count when they land on the default or `gh-pages` branch. |
| Chasing a perfect streak | The graph is a record, not a grade. Rest days are normal and healthy. |
| Expecting private repository names to appear | Private contributions are anonymized; only counts are shown. |

## Exercise

1. Find your most active day this year on the graph.
2. Verify your local `git config user.email` matches an email on your account.
3. Decide whether to show private contributions, and set it deliberately.

## Official References

- [Contributions on your profile](https://docs.github.com/en/account-and-profile/concepts/contributions-on-your-profile)
- [Why are my contributions not showing up on my profile?](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/managing-contribution-settings-on-your-profile/why-are-my-contributions-not-showing-up-on-your-profile)

---

[⬅ Previous: Achievements](47-achievements.md) · [Index](README.md) · [Next: Security Tab ➡](49-security-tab.md)
