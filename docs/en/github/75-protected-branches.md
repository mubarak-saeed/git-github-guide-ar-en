# Lesson 75: Protected Branches

[النسخة العربية](../../ar/github/75-protected-branches.md)

## What it is

Branch protection adds rules to important branches, usually `main`: require a pull request before merging, require approving reviews, require status checks to pass, require signed commits or linear history, and block force pushes and branch deletion. The rule matches a branch name pattern, so one rule can cover `main` or a family such as `release/*`.

## Why you need it

- Stop direct pushes and force pushes from breaking the main branch.
- Make review and CI mandatory instead of relying on habit.
- Protect release branches with the same discipline as `main`.

## Practical Example

1. Open **Settings → Branches** and add a branch protection rule for `main`.
2. Enable **Require a pull request before merging** and set the number of required approvals.
3. Enable **Require status checks to pass** and select your CI checks (lesson 77).
4. Decide whether administrators are also bound by the rule; for real protection, include them.
5. Save, then test: try pushing directly to `main` and confirm GitHub rejects it, and open a pull request to see the requirements listed.

## Commands and UI Steps

UI steps: `Repository → Settings → Branches → Add branch protection rule → Branch name pattern: main`. Typical settings:

```text
Require a pull request before merging        ✓  (1 approval)
Require status checks to pass                ✓  (your CI jobs)
Require conversation resolution              ✓
Block force pushes / branch deletion         ✓ (on by default)
Do not allow bypassing the above settings    ✓ (include admins)
```

## Try it on GitHub

Open [this repository's branch settings](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/branches) (admin access required), or use `https://github.com/OWNER/REPO/settings/branches` in a repository you own.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Protecting the branch but exempting admins | Then the rule is advice, not protection, for the people most able to break it. |
| A pattern that matches nothing | `Main` or `main/` will not protect `main`. Test with a direct push after saving. |
| Requiring approvals nobody can give | On a solo project, required approvals can lock you out of merging your own work. Adjust the count or use rulesets with bypass actors deliberately. |

## Exercise

In a test repository, protect `main` with a required pull request and one approval. Push directly to `main`, record the rejection, then merge through a pull request instead.

## Official References

- [GitHub Docs: About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [GitHub Docs: Managing a branch protection rule](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule)

---

[⬅ Previous: Teams](74-teams.md) · [Index](README.md) · [Next: Rulesets ➡](76-rulesets.md)
