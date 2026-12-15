# Lesson 24: Reusable Workflows

[النسخة العربية](../../ar/github/24-reusable-workflows.md)

## What it is

A reusable workflow is a workflow that other workflows can call, instead of copying the same jobs into many files. The called workflow declares the `workflow_call` trigger and can accept inputs and secrets; the caller invokes it as a whole job with `uses:`.

## Why you need it

- One fix in the shared workflow fixes every caller.
- Teams standardize build, test, and deploy steps across repositories.
- Callers stay short and readable.

## Practical Example

### Step 1: Write the reusable workflow

Create `.github/workflows/reusable-test.yml` with a `workflow_call` trigger and typed inputs.

### Step 2: Call it from another workflow

In the caller, add a job whose `uses:` points to that file and pass inputs with `with:`.

### Step 3: Pass secrets explicitly

Secrets are not shared automatically; pass them by name or use `secrets: inherit`.

## Commands / YAML

```yaml
# .github/workflows/reusable-test.yml
name: Reusable test
on:
  workflow_call:
    inputs:
      node-version:
        required: true
        type: string
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: ${{ inputs.node-version }}
      - run: npm test
```

```yaml
# caller workflow
jobs:
  call-test:
    uses: ./.github/workflows/reusable-test.yml
    with:
      node-version: "20"
```

A workflow in another repository is called as `OWNER/REPO/.github/workflows/FILE.yml@REF`, where `REF` is a branch, tag, or commit SHA.

## Try it on GitHub

[Actions tab of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions)

## Common Mistakes

- Using `uses:` inside `steps:` — a reusable workflow is called at job level, not as a step.
- Forgetting that inputs must be declared under `workflow_call` before the caller can pass them.
- Calling another repository's workflow without a `@REF` at the end of the path.
- Assuming secrets flow automatically; they must be passed or inherited.

## Exercise

1. Extract your test job into a reusable workflow with one input.
2. Call it from two different caller workflows with different input values.

## Official References

- [Reusing workflows](https://docs.github.com/en/actions/using-workflows/reusing-workflows)
- [Workflow syntax: `on.workflow_call`](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions#onworkflow_call)

---

[⬅ Previous: Workflows](23-workflows.md) · [Index](README.md) · [Next: Matrix Jobs ➡](25-matrix-jobs.md)
