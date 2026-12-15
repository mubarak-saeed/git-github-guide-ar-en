# Lesson 15: Code Review

[النسخة العربية](../../ar/github/15-code-review.md)

## What it is

**Code review** is the practice of having one or more people examine a pull request's changes before they merge. On GitHub, reviewers read the diff in the **Files changed** tab, leave comments on specific lines or ranges, suggest exact code changes the author can apply with one click, and finish with a verdict: **Approve**, **Request changes**, or **Comment**. Conversations must typically be resolved before merging.

## Why you need it

- A second pair of eyes catches bugs, security issues, and unclear code before they ship.
- Review spreads knowledge of the codebase across the team.
- It enforces shared standards — style, tests, documentation — consistently.

## Practical Example

1. The author opens a pull request and requests review from specific people or teams.
2. A reviewer opens **Files changed**, reads the diff file by file, and marks files as viewed as they go.
3. On a questionable line, the reviewer clicks the **+** to comment, or uses the suggestion feature to propose replacement code.
4. The reviewer clicks **Review changes**, summarizes their feedback, and submits **Request changes** or **Approve**.
5. The author pushes fixes to the same branch, replies to threads, and resolves conversations that are addressed.
6. Once approvals are in and checks pass, the pull request merges.

## Commands / UI Steps

```bash
# Request reviewers when creating a pull request (GitHub CLI)
gh pr create --title "feat: add login page" --reviewer teammate-username

# Check out a pull request locally to test it during review
gh pr checkout 57

# Approve or request changes from the terminal
gh pr review 57 --approve --body "Looks good; tested locally."
gh pr review 57 --request-changes --body "Please handle the empty-input case."
```

A suggested change in a review comment looks like this and can be committed by the author directly from the UI:

````markdown
```suggestion
if (!email) return showError("Email is required");
```
````

## Try it on GitHub

Open any merged pull request in this guide's repository and read its review conversation and **Files changed** tab: [Pull requests](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls).

## Common Mistakes

- **Reviewing only the title:** read the actual diff, and run or test the change when it is risky.
- **Rubber-stamp approvals:** approving without reading defeats the purpose and hides accountability.
- **Vague comments** like "this is wrong": explain why and suggest what to do instead.
- **Nitpicking style that a formatter should enforce:** automate formatting and linting; spend review attention on logic and design.
- **Huge pull requests:** review quality collapses; ask the author to split, or review commit by commit.
- **Letting reviews sit for days:** slow review blocks teammates; aim to respond within one working day.

## Exercise

1. In a practice repository, open a pull request and review it yourself in the **Files changed** tab, leaving at least one line comment and one suggestion.
2. Apply your own suggestion from the UI and watch a new commit appear on the branch.
3. Submit an **Approve** review, resolve the conversation, and merge.

## Official References

- [GitHub Docs: About pull request reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)
- [GitHub Docs: Reviewing proposed changes in a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request)
- [GitHub Docs: Requesting a pull request review](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/requesting-a-pull-request-review)

---

[Previous: Discussions](14-discussions.md) · [Index](README.md) · [Next: CODEOWNERS](16-codeowners.md)
