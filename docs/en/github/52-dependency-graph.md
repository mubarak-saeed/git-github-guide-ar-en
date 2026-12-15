# Lesson 52: Dependency Graph

[النسخة العربية](../../ar/github/52-dependency-graph.md)

## What it is

The **dependency graph** lists the packages your project depends on, parsed from supported manifest and lock files (such as `package.json`, `composer.json`, or `requirements.txt`), including transitive dependencies.

## Why you need it

- It powers Dependabot alerts: GitHub can warn you when a dependency has a known vulnerability.
- It shows dependents — projects that depend on yours — for public repositories.
- It is the data source for exporting an SBOM (next lesson).

## Practical Example

1. Open a repository with a supported manifest and go to **Insights → Dependency graph** (or the **Dependency graph** under the repository's network area).
2. Browse **Dependencies** to see direct and transitive packages, and **Dependents** if the repository is public.
3. If the graph is empty, check that a supported manifest/lock file is committed, and enable the dependency graph under **Settings → Code security** for private repositories.
4. Review any Dependabot alerts that the graph enables under **Security**.

## UI Steps

1. Repository → **Insights → Dependency graph** → **Dependencies** / **Dependents**.
2. Repository **Settings → Code security** → **Dependency graph** to enable it where needed.
3. **Security → Dependabot** to act on vulnerability alerts for those dependencies.

## Try it on GitHub

➡ [Open this guide repository's dependency graph](https://github.com/mubarak-saeed/git-github-guide-ar-en/network/dependencies)

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Committing a manifest without its lock file | Without a lock file, exact resolved versions may be unknown; commit both where your ecosystem expects it. |
| Assuming an empty graph means no dependencies | It may mean the ecosystem or file is unsupported, or the graph is disabled. |
| Ignoring transitive dependencies | Most vulnerabilities hide in packages you did not choose directly; the graph makes them visible. |

## Exercise

1. Open the dependency graph of a project you maintain.
2. Identify one transitive dependency you did not know about.
3. Check for Dependabot alerts linked to those dependencies.

## Official References

- [About the dependency graph](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-the-dependency-graph)
- [Exploring the dependencies of a repository](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/exploring-the-dependencies-of-a-repository)
- [Configuring the dependency graph](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/configuring-the-dependency-graph)

---

[⬅ Previous: Push Protection](51-push-protection.md) · [Index](README.md) · [Next: SBOM ➡](53-sbom.md)
