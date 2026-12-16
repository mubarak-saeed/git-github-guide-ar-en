# Lesson 65: Insights

[النسخة العربية](../../ar/github/65-insights.md)

## What it is

Insights is the repository area that summarizes activity and health: **Pulse** (recent pull requests, issues, and commits), **Contributors**, **Traffic** (views and clones), **Commits**, **Code frequency**, **Dependency graph**, **Network**, and **Forks**. What you see depends on your permission; traffic, for example, is only visible to people with push access and covers a limited recent window.

## Why you need it

- See whether a project is active without reading every pull request.
- Find the most changed areas and the people doing the work.
- Check whether documentation or a release actually attracted visitors and clones.

## Practical Example

1. Open this repository and select **Insights**.
2. Start with **Pulse** and choose a period such as the last week or month.
3. Open **Contributors** to compare additions, deletions, and commits per person.
4. If you have push access, open **Traffic** and note views, unique visitors, clones, and popular referrers.
5. Use **Code frequency** and **Network** to spot large churn or diverging forks, then verify the details in the actual commits.

## Commands and UI Steps

UI steps: `Repository → Insights → Pulse / Contributors / Traffic / Commits / Code frequency / Network / Forks`. There is no Git command for these graphs; the REST API exposes some traffic and contributor data for automation.

## Try it on GitHub

Open [Insights (Pulse) for this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulse), then compare it with [Contributors](https://github.com/mubarak-saeed/git-github-guide-ar-en/graphs/contributors) and, if you have push access, [Traffic](https://github.com/mubarak-saeed/git-github-guide-ar-en/graphs/traffic).

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Treating views as users | Views count page loads; use unique visitors, and remember bots and your own visits can distort small numbers. |
| Judging people only by lines added | Generated files and formatting changes inflate counts. Read the pull requests behind the numbers. |
| Expecting permanent traffic history | Traffic is a recent-window report, not an analytics archive. Export or record it if you need long-term trends. |

## Exercise

Open Pulse for the last month and write down: merged pull requests, open issues, and the top contributor. Then open one merged pull request and check that the summary matches reality.

## Official References

- [GitHub Docs: About repository graphs](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/about-repository-graphs)
- [GitHub Docs: Viewing traffic to a repository](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)

---

[⬅ Previous: Copilot Coding Agent](64-copilot-coding-agent.md) · [Index](README.md) · [Next: Gists ➡](66-gists.md)
