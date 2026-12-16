# Lesson 64: Copilot Coding Agent

[النسخة العربية](../../ar/github/64-copilot-coding-agent.md)

## What it is

The **Copilot coding agent** (Copilot in the cloud) works on tasks autonomously: assign it an issue or describe work in a prompt, and it creates a branch, writes code in a cloud environment, runs checks, and opens a pull request for your review.

## Why you need it

- It handles well-scoped chores — bug fixes, tests, small features — while you do other work.
- Work arrives as a normal pull request, so your existing review and CI gates apply.
- You can iterate by commenting `@copilot` on the pull request.

## Practical Example

1. Write a clear issue: the goal, acceptance criteria, and pointers to relevant files. Vague issues produce vague pull requests.
2. In the issue's **Assignees**, select **Copilot**, add optional instructions, and assign it. Alternatively, start from a prompt at github.com/copilot and choose the repository.
3. Follow the session log while it works; when it finishes, it opens a pull request and requests your review.
4. Review the diff and CI results as you would any contributor's work. Request changes with an `@copilot` comment, or push your own fixes, then approve and merge when satisfied.

## UI Steps

1. Issue → **Assignees** → **Copilot** → optional prompt → **Assign**.
2. Watch the session from the issue or pull request; steer with follow-up comments on the pull request.
3. Review the resulting pull request, request changes via `@copilot`, and merge only after human review.

Note: Copilot reads the issue as it was at assignment time, so put follow-up information on the pull request, not in later issue comments. Availability depends on your Copilot plan and organization settings.

## Try it on GitHub

➡ [Open this guide repository's issues to see where Copilot would be assigned](https://github.com/mubarak-saeed/git-github-guide-ar-en/issues)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Assigning a huge, ambiguous task | Split work into small issues with acceptance criteria; the agent does best with a bounded scope. |
| Merging its pull request without review | Treat it as an external contributor: read the diff, check CI, and test. |
| Adding requirements in issue comments after assignment | It may not see them. Comment on the pull request instead. |
| Giving it secrets it does not need | The agent's environment should have only the access the task requires. |

## Exercise

1. Write a small, well-scoped issue with acceptance criteria in a test repository.
2. Assign it to Copilot if your plan allows, or simulate the workflow by reading the session of a public example.
3. Review the resulting pull request and leave one specific change request.

## Official References

- [Kick off a task with Copilot agents on GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/kick-off-a-task)
- [Get started with Copilot agents on GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/overview)
- [Using Copilot in the cloud on GitHub](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github)

---

[⬅ Previous: Copilot Code Review](63-copilot-code-review.md) · [Index](README.md) · [Next: Insights ➡](65-insights.md)
