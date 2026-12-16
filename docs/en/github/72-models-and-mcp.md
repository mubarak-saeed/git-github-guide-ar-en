# Lesson 72: Models & MCP

[النسخة العربية](../../ar/github/72-models-and-mcp.md)

## What it is

**GitHub Models** was a catalog and playground for trying AI models through GitHub; GitHub retired it on July 30, 2026, so its playground and inference API are no longer available — use Copilot for model access inside GitHub, or an external provider such as Azure AI Foundry for building your own AI features. **MCP (Model Context Protocol)** is different and current: an open standard that lets AI tools such as Copilot connect to external **MCP servers** that expose tools and data. The GitHub MCP server, for example, lets an AI assistant read issues and pull requests or create branches through structured tool calls.

## Why you need it

- Understand why older tutorials mentioning GitHub Models no longer work.
- Give an AI assistant controlled access to GitHub or your own systems through MCP.
- Reuse one MCP server across editors and AI clients instead of custom glue code.

## Practical Example

1. Check the GitHub Models documentation page and confirm the retirement notice before following any old tutorial.
2. Choose an MCP-capable client you already use, such as VS Code with Copilot.
3. Add the GitHub MCP server using the client's MCP configuration, authenticating with the least-privilege token or sign-in it requests.
4. Ask the assistant a read-only question first, such as listing open issues in this repository, and review the tool call it proposes.
5. Only then allow write tools, and keep human approval for actions that change code or settings.

## Commands and UI Steps

MCP servers are configured in your client (exact file and keys depend on the client). A typical entry names the server and how to reach it:

```json
{
  "servers": {
    "github": { "type": "http", "url": "https://api.githubcopilot.com/mcp/" }
  }
}
```

Treat any token in MCP configuration as a secret: scope it narrowly and never commit it.

## Try it on GitHub

Read the retirement notice at [docs.github.com/en/github-models](https://docs.github.com/en/github-models), then explore the official [GitHub MCP server repository](https://github.com/github/github-mcp-server) and try a read-only query about [this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en).

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Building on GitHub Models today | It is retired. Plan new work on Copilot or an external model provider instead. |
| Granting an MCP server broad write access | Tool calls run with your credentials. Start read-only and approve writes case by case. |
| Trusting content the model reads | Issues and web pages can contain instructions aimed at the AI (prompt injection). Review proposed actions, especially shell commands and merges. |

## Exercise

Configure the GitHub MCP server in your editor, ask it to summarize this repository's open issues, and write down which tool it called and what permission that needed.

## Official References

- [GitHub Docs: GitHub Models (retirement notice)](https://docs.github.com/en/github-models)
- [GitHub Docs: Model Context Protocol (MCP)](https://docs.github.com/en/copilot/concepts/customizations/mcp)
- [GitHub Docs: Configure MCP servers for your repository](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)

---

[⬅ Previous: OAuth Apps](71-oauth-apps.md) · [Index](README.md) · [Next: Organizations ➡](73-organizations.md)
