# Lesson 53: SBOM

[النسخة العربية](../../ar/github/53-sbom.md)

## What it is

An **SBOM** (software bill of materials) is a machine-readable inventory of your project's dependencies and their versions. GitHub exports it in SPDX JSON format from the dependency graph.

## Why you need it

- Customers and auditors increasingly ask for an SBOM to assess supply-chain risk.
- It gives a snapshot you can diff between releases to see what changed.
- Security tools can ingest it to match components against vulnerability databases.

## Practical Example

1. Open **Insights → Dependency graph** in your repository.
2. Click **Export SBOM** to download the SPDX JSON file.
3. Alternatively, fetch it through the API with the GitHub CLI (below) and save it with your release artifacts.
4. Regenerate it per release; an SBOM describes one snapshot, not your project forever.

## Commands

```bash
# Export the SBOM as SPDX JSON using the GitHub CLI
gh api repos/OWNER/REPO/dependency-graph/sbom > sbom.spdx.json

# Quick sanity check: count listed packages
python3 -c "import json; d=json.load(open('sbom.spdx.json')); print(len(d['sbom']['packages']))"
```

## Try it on GitHub

➡ [Open this guide repository's dependency graph to find Export SBOM](https://github.com/mubarak-saeed/git-github-guide-ar-en/network/dependencies)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Treating the SBOM as a vulnerability report | It lists components; matching them to vulnerabilities is a separate step (Dependabot or a scanner). |
| Exporting once and reusing it for every release | Dependencies change; export a fresh SBOM for each release. |
| Expecting components the graph cannot see | Vendored code or unsupported ecosystems will not appear; know the graph's limits (previous lesson). |

## Exercise

1. Export the SBOM of a repository you maintain.
2. Open the JSON and find one direct and one transitive dependency.
3. Attach the SBOM to a draft release as an asset.

## Official References

- [Exporting a software bill of materials for your repository](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/exporting-a-software-bill-of-materials-for-your-repository)
- [About the dependency graph](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-the-dependency-graph)

---

[⬅ Previous: Dependency Graph](52-dependency-graph.md) · [Index](README.md) · [Next: Private Vulnerability Reporting ➡](54-private-vulnerability-reporting.md)
