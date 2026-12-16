# Lesson 9: Release Assets

[النسخة العربية](../../ar/github/09-release-assets.md)

## What it is

**Release assets** are files you attach to a GitHub release for users to download: compiled binaries, installers (`.exe`, `.dmg`, `.deb`), mobile packages, documentation bundles, or checksum files. They sit alongside the automatic source-code archives GitHub generates from the tag. Each asset gets a stable download URL, and GitHub shows how many times it was downloaded.

## Why you need it

- Most users want a ready-to-run program, not source code they must build.
- A stable URL per version lets scripts, installers, and documentation link directly to downloads.
- Checksums published with the assets let users verify downloads were not corrupted or tampered with.

## Practical Example

1. Build your distributable files locally or in CI, for example `app-v1.0.0-windows.zip` and `app-v1.0.0-linux.tar.gz`.
2. Generate a checksum file, for example with `sha256sum app-v1.0.0-* > checksums.txt`.
3. Draft a release as in Lesson 8; before publishing, drag the built files and `checksums.txt` into the **Attach binaries** area.
4. Mention in the release notes which asset each platform should download.
5. Publish the release and test each download link.
6. To add or replace an asset later, edit the release and upload again — but prefer publishing a new version if the binary itself changed.

## Commands / UI Steps

```bash
# Create a release with assets attached, using the GitHub CLI
gh release create v1.0.0 ./dist/app-v1.0.0-windows.zip ./dist/checksums.txt \
  --title "Version 1.0.0" --notes "First stable release."

# Upload more assets to an existing release
gh release upload v1.0.0 ./dist/app-v1.0.0-linux.tar.gz

# Download assets of a release (for testing or automation)
gh release download v1.0.0 --pattern "*.zip"
```

Asset download URLs follow this pattern, which automation can rely on:

```text
https://github.com/OWNER/REPO/releases/download/v1.0.0/app-v1.0.0-windows.zip
https://github.com/OWNER/REPO/releases/latest          newest stable release page
```

## Try it on GitHub

Open this guide's releases page and look at what each release offers for download: [Releases](https://github.com/mubarak-saeed/git-github-guide-ar-en/releases). In your own repository, the same page is `https://github.com/OWNER/REPO/releases`.

## Common Mistakes

- **Uploading build output from an untested machine:** build release assets from the tagged commit, ideally in CI, so they match the source.
- **Vague file names** like `app.zip` or `final2.exe`: include the product, version, and platform in every asset name.
- **Silently replacing an asset:** users who downloaded earlier now have a different file under the same version; publish a patch release instead.
- **No checksums:** users have no way to verify integrity, which matters for installers.
- **Huge assets or using releases as file storage:** releases are for versioned downloads, not a general file host; very large files belong in dedicated storage or Git LFS workflows.

## Exercise

1. In a practice repository, create a small text file, zip it, and compute its SHA-256 checksum.
2. Publish a release with both the zip and the checksum file attached.
3. Download the zip from the release page and verify its checksum matches.

## Official References

- [GitHub Docs: About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
- [GitHub Docs: Managing releases in a repository](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)
- [GitHub Docs: Linking to releases](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases)

---

[Previous: Tags & Releases](08-tags-and-releases.md) · [Index](README.md) · [Next: Repository Visibility](10-repository-visibility.md)
