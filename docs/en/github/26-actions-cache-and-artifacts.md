# Lesson 26: Actions Cache & Artifacts

[النسخة العربية](../../ar/github/26-actions-cache-and-artifacts.md)

## What it is

Both features store files between runs, but for different purposes. A **cache** holds dependencies (such as `node_modules`) so later runs skip re-downloading them. An **artifact** is an output of a run — a built binary, a test report, a coverage file — that you download or pass to another job.

## Why you need it

- Caching makes workflows noticeably faster and cheaper.
- Artifacts let you inspect exactly what a run produced.
- Artifacts are the safe way to hand files from one job to the next.

## Practical Example

### Step 1: Cache dependencies

Use `actions/cache` with a key built from your lock file's hash, so the cache refreshes when dependencies change.

### Step 2: Upload an artifact

After building, upload the output folder with `actions/upload-artifact`.

### Step 3: Download it

Open the finished run in the Actions tab and download the artifact, or fetch it in a later job with `actions/download-artifact`.

## Commands / YAML

```yaml
steps:
  - uses: actions/checkout@v4
  - uses: actions/cache@v4
    with:
      path: ~/.npm
      key: ${{ runner.os }}-npm-${{ hashFiles('package-lock.json') }}
      restore-keys: |
        ${{ runner.os }}-npm-
  - run: npm ci && npm run build
  - uses: actions/upload-artifact@v4
    with:
      name: build-output
      path: dist/
      retention-days: 7
```

## Try it on GitHub

[Actions tab of this repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/actions)

## Common Mistakes

- Using the cache for build outputs you need to keep — caches can be evicted; artifacts are the record of a run.
- A cache key that never changes, so stale dependencies are restored forever. Include the lock file hash.
- Uploading secrets or huge folders as artifacts. Anyone with access to the run can download them.

## Exercise

1. Add dependency caching to a workflow and compare the duration of two runs.
2. Upload a test report as an artifact and download it from the run page.

## Official References

- [Caching dependencies to speed up workflows](https://docs.github.com/en/actions/using-workflows/caching-dependencies-to-speed-up-workflows)
- [Storing workflow data as artifacts](https://docs.github.com/en/actions/using-workflows/storing-workflow-data-as-artifacts)

---

[⬅ Previous: Matrix Jobs](25-matrix-jobs.md) · [Index](README.md) · [Next: Self-hosted Runners ➡](27-self-hosted-runners.md)
