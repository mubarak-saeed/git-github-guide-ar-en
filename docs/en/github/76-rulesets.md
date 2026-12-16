# Lesson 76: Rulesets

[النسخة العربية](../../ar/github/76-rulesets.md)

## What it is

Rulesets are the newer, more flexible way to enforce repository rules. A ruleset targets branches, tags, or pushes; can live at repository, organization, or enterprise level; supports an **evaluate** mode that reports violations without blocking; and names explicit **bypass actors**. When several rulesets apply, GitHub enforces the combined, most restrictive result. Organization rulesets can target repositories by name pattern or by custom properties (lesson 83).

## Why you need it

- Apply one policy to many repositories from the organization level.
- Test a rule in evaluate mode before it starts blocking people.
- Protect tags and pushes, not only branches.

## Practical Example

1. Open **Settings → Rules → Rulesets** and create a branch ruleset.
2. Set enforcement to **Evaluate** first, and target the default branch.
3. Add rules such as: require a pull request, require status checks, block force pushes.
4. Add bypass actors only for people or apps with a real need, and note why.
5. Watch the rule insights for violations, fix the workflow, then switch enforcement to **Active**.

## Commands and UI Steps

UI steps: `Repository → Settings → Rules → Rulesets → New ruleset → New branch ruleset`. A sensible starter set:

```text
Target: default branch
Rules: require pull request · require status checks · block force pushes
Enforcement: Evaluate → review insights → Active
Bypass: none, or a named release team with a reason
```

## Try it on GitHub

Open [this repository's rulesets](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/rules) (admin access required), or `https://github.com/OWNER/REPO/settings/rules` in your own repository.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Running branch protection and rulesets with conflicting settings | Both apply, and the stricter result wins, which confuses everyone. Consolidate deliberately. |
| Skipping evaluate mode | A rule that blocks the whole team on day one gets disabled, not fixed. |
| Silent bypass lists | Every bypass actor weakens the rule. Keep the list short and review it. |

## Exercise

Create a branch ruleset in evaluate mode on a test repository requiring a pull request for `main`. Open a pull request, check the rule insights, then activate the ruleset.

## Official References

- [GitHub Docs: About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
- [GitHub Docs: Creating rulesets for a repository](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)

---

[⬅ Previous: Protected Branches](75-protected-branches.md) · [Index](README.md) · [Next: Required Checks ➡](77-required-checks.md)
