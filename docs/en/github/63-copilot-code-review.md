# Lesson 63: Copilot Code Review

[النسخة العربية](../../ar/github/63-copilot-code-review.md)

## What it is

**Copilot code review** reviews a pull request like a teammate: it reads the diff, leaves comments, and often proposes suggested changes you can apply with a click. You request it by adding Copilot as a reviewer.

## Why you need it

- It catches obvious bugs, style issues, and missing edge cases before a human looks.
- It gives solo developers a second pair of eyes on every pull request.
- Automatic review can be configured per user, repository, or organization.

## Practical Example

1. Open a pull request (or create one from a small branch).
2. In the **Reviewers** section, request a review from **Copilot**.
3. Read its comments; apply suggested changes you agree with, and resolve or reply to the rest.
4. Push fixes and request a re-review if needed — by default Copilot does not re-review new pushes unless automatic review with that option is configured.

## Commands

```bash
# Request Copilot review when creating a pull request
gh pr create --reviewer @copilot

# Or add Copilot to an existing pull request
gh pr edit PR-NUMBER --add-reviewer @copilot
```

Copilot's review does not approve the pull request and does not replace required human approvals.

## Try it on GitHub

➡ [Open this guide repository's pull requests to try requesting Copilot as a reviewer](https://github.com/mubarak-saeed/git-github-guide-ar-en/pulls)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Treating Copilot's review as an approval | It never approves; required human review still applies. |
| Applying every suggestion blindly | Suggestions can be wrong or incomplete. Understand each change before committing it. |
| Expecting automatic re-review after each push | Request a re-review manually, or configure automatic review to include new pushes. |

## Exercise

1. Open a small pull request in a test repository.
2. Request a Copilot review and read every comment.
3. Apply one suggestion, push, and request a re-review.

## Official References

- [Using GitHub Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review?tool=webui)
- [Configuring code review by GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/configure-code-review)
- [Getting feedback on your code from GitHub Copilot](https://docs.github.com/en/get-started/learning-to-code/getting-feedback-on-your-code-from-github-copilot)

---

[⬅ Previous: Copilot](62-copilot.md) · [Index](README.md) · [Next: Copilot Coding Agent ➡](64-copilot-coding-agent.md)
