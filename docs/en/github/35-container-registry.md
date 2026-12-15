# Lesson 35: Container Registry

[النسخة العربية](../../ar/github/35-container-registry.md)

## What it is

The GitHub Container Registry (GHCR) stores Docker/OCI container images at `ghcr.io`. You push images with normal Docker commands and pull them anywhere, with visibility and permissions managed like other GitHub Packages.

## Why you need it

- Your images sit next to the code and workflows that build them.
- Public images can be pulled anonymously; private ones use GitHub tokens.
- Actions can build and push with `GITHUB_TOKEN` — no separate registry credentials.

## Practical Example

### Step 1: Log in

Authenticate Docker to `ghcr.io` with a token that has package permissions.

### Step 2: Tag and push

Tag the image as `ghcr.io/OWNER/IMAGE:TAG` and push it.

### Step 3: Set visibility

Open the package page and choose public or private; link it to the repository if needed.

## Commands

```bash
echo "$TOKEN" | docker login ghcr.io -u USERNAME --password-stdin
docker build -t ghcr.io/OWNER/IMAGE:v1.0.0 .
docker push ghcr.io/OWNER/IMAGE:v1.0.0
docker pull ghcr.io/OWNER/IMAGE:v1.0.0
```

In Actions, use `docker/login-action` with `registry: ghcr.io`, username `${{ github.actor }}`, and password `${{ secrets.GITHUB_TOKEN }}`, plus `packages: write` permission. Adding the label `org.opencontainers.image.source` pointing at the repository links the image to it.

## Try it on GitHub

[Packages of the repository owner](https://github.com/mubarak-saeed?tab=packages)

## Common Mistakes

- Pushing with an uppercase owner or image name — registry paths must be lowercase.
- Expecting a newly pushed image to be public; new packages start private until you change visibility.
- Using a personal token in CI when `GITHUB_TOKEN` would do.

## Exercise

1. Build a small image and push it to `ghcr.io` under your account.
2. Pull it on another machine (or after `docker rmi`) to verify access.

## Official References

- [Working with the Container registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)
- [Publishing Docker images (Actions)](https://docs.github.com/en/actions/publishing-packages/publishing-docker-images)

---

[⬅ Previous: GitHub Packages](34-github-packages.md) · [Index](README.md) · [Next: Deployments ➡](36-deployments.md)
