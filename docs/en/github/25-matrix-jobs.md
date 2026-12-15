# Lesson 25: Matrix Jobs

[النسخة العربية](../../ar/github/25-matrix-jobs.md)

## What it is

A matrix runs the same job several times with different combinations of variables — for example, three Node.js versions on two operating systems. You define the combinations once under `strategy.matrix`, and GitHub creates one job per combination.

## Why you need it

- You test compatibility across versions and platforms without duplicating YAML.
- Failures point at the exact combination that broke.
- Combinations run in parallel, so total time stays short.

## Practical Example

### Step 1: Define the matrix

Add `strategy.matrix` with the dimensions you want to vary.

### Step 2: Use the values

Reference them as `${{ matrix.os }}` and `${{ matrix.node }}` inside the job.

### Step 3: Trim combinations

Use `exclude:` to drop a combination and `include:` to add a special one.

## Commands / YAML

```yaml
jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
        node: [18, 20, 22]
        exclude:
          - os: windows-latest
            node: 18
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node }}
      - run: npm test
```

This creates 5 jobs (2 × 3 minus the excluded one). `fail-fast: false` keeps the other combinations running when one fails.

## Try it on GitHub

[Actions tab of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions)

## Common Mistakes

- Leaving `fail-fast` at its default `true`, so one failure cancels the rest and hides other problems.
- Building a huge matrix that burns minutes; test the versions you actually support.
- Forgetting that each matrix job gets a fresh runner — files are not shared between combinations.

## Exercise

1. Build a matrix of two operating systems and two language versions.
2. Exclude one combination and confirm the job count in the Actions tab.

## Official References

- [Using a matrix for your jobs](https://docs.github.com/en/actions/using-jobs/using-a-matrix-for-your-jobs)
- [Workflow syntax: `jobs.<job_id>.strategy`](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions#jobsjob_idstrategy)

---

[⬅ Previous: Reusable Workflows](24-reusable-workflows.md) · [Index](README.md) · [Next: Actions Cache & Artifacts ➡](26-actions-cache-and-artifacts.md)
