# Lesson 18: Milestones

[النسخة العربية](../../ar/github/18-milestones.md)

## What it is

A **milestone** groups issues and pull requests in a repository toward a shared target, usually a release or a deadline, such as `v1.0` or `Q3 launch`. Each milestone has a title, an optional description and due date, and a progress bar showing the percentage of its items that are closed. Milestones live inside a single repository.

## Why you need it

- They answer "are we ready to release?" with a number instead of a guess.
- They scope a release: what must be done now versus what can wait for the next version.
- Filtering by milestone focuses triage on the work that blocks the target.

## Practical Example

1. Open the repository's **Issues** tab and click **Milestones**, then **New milestone**.
2. Name it after the target, for example `v1.0.0`, add a description of the release goal, and set a due date.
3. Assign issues and pull requests to the milestone from their sidebar, or in bulk from the issues list.
4. Watch the progress bar as items close; filter the issues list by the milestone to see what remains.
5. When everything is done, close the milestone and publish the matching release (Lesson 8).

## Commands / UI Steps

```bash
# Create an issue already assigned to a milestone (GitHub CLI)
gh issue create --title "Finalize onboarding flow" --milestone "v1.0.0"

# List open items in a milestone
gh issue list --milestone "v1.0.0" --state open
gh pr list --search "milestone:v1.0.0"
```

Useful issue searches:

```text
is:open milestone:"v1.0.0"
is:open milestone:"v1.0.0" label:bug
is:open no:milestone
```

## Try it on GitHub

See how this guide's work is grouped into milestones: [Milestones](https://github.com/mubarak-saeed/git-github-guide-ar-en/milestones).

## Common Mistakes

- **Milestones with no due date or goal:** without a target they become vague buckets nobody trusts.
- **Assigning everything to the next milestone:** if it all must ship, nothing is prioritized; be selective.
- **Never closing finished milestones:** stale open milestones hide the current target.
- **Using milestones as labels:** milestones are for time- or release-bound groups; use labels (Lesson 19) for categories like `bug` or `docs`.
- **Expecting cross-repository milestones:** they are per-repository; use Projects (Lesson 17) to plan across repositories.

## Exercise

1. In a practice repository, create a milestone named `v0.1.0` with a due date two weeks out.
2. Assign three issues to it, then close one and check the progress percentage.
3. Filter the issues list to open items in the milestone and confirm only the remaining work shows.

## Official References

- [GitHub Docs: About milestones](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones)
- [GitHub Docs: Creating and editing milestones for issues and pull requests](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/creating-and-editing-milestones-for-issues-and-pull-requests)

---

[Previous: Projects](17-projects.md) · [Index](README.md) · [Next: Labels](19-labels.md)
