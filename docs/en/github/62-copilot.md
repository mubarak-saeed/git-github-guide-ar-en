# Lesson 62: Copilot

[النسخة العربية](../../ar/github/62-copilot.md)

## What it is

**GitHub Copilot** is an AI assistant built into GitHub and popular editors. It suggests code completions as you type, answers questions in chat about your codebase, and — in agent modes — can carry out multi-step tasks (lessons 63–64).

## Why you need it

- It speeds up boilerplate, tests, and unfamiliar APIs.
- Chat can explain code and help plan changes in context.
- Custom instructions can teach it your project's conventions.

## Practical Example

1. Check your plan and enable Copilot in your editor (for example the Copilot extension in VS Code) or open Copilot Chat on GitHub.
2. Start typing a function and accept, reject, or cycle through suggestions; write a clear comment first to steer them.
3. Ask chat a question about the open file, such as how a function handles errors, and verify the answer against the code.
4. Add `.github/muse-instructions.md` with your project's conventions so responses fit your codebase.

## UI Steps

1. Editor: install the Copilot extension and sign in with your GitHub account.
2. Type code or a descriptive comment; press Tab to accept a suggestion, Esc to dismiss it.
3. Open Copilot Chat and ask about selected code or the repository.
4. Review every suggestion before committing — you own the code you ship.

## Try it on GitHub

➡ [Open Copilot on GitHub](https://github.com/copilot)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Accepting suggestions without reading them | Copilot can be confidently wrong. Review, test, and understand code before merging it. |
| Pasting secrets or private data into chat | Treat prompts as data leaving your machine; follow your organization's policy. |
| Expecting it to know your private conventions | Provide context: open relevant files and add custom instructions to the repository. |

## Exercise

1. Enable Copilot in your editor or open it on GitHub.
2. Generate a small function from a comment, then write a test for it yourself.
3. Ask chat to explain a file in this guide and verify one claim.

## Official References

- [What is GitHub Copilot?](https://docs.github.com/en/copilot/get-started/what-is-github-copilot)
- [Copilot quickstart](https://docs.github.com/en/copilot/get-started/quickstart)
- [Copilot plans](https://docs.github.com/en/copilot/get-started/plans)

---

[⬅ Previous: Dev Containers](61-dev-containers.md) · [Index](README.md) · [Next: Copilot Code Review ➡](63-copilot-code-review.md)
