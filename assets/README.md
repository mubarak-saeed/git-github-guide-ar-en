# Images and Diagrams

This folder holds the images, screenshots, and diagrams used inside the Git and GitHub lessons.

[Back to the home page](../README.md) · [النسخة العربية](../README.ar.md)

## Suggested organization

```text
assets/
├── git/
├── github/
└── diagrams/
```

- `git/` — images and diagrams for Git lessons.
- `github/` — screenshots and images for GitHub lessons.
- `diagrams/` — general diagrams that serve both paths.

These folders will be created when the first image for each section is added, so the Repository contains no empty folders.

## Naming rules

- Use clear English names in kebab-case.
- Make the name describe the content, for example:
  - `git-branch-merge-diagram.png`
  - `github-actions-workflow-runs.png`
  - `github-pull-request-review.png`
- Avoid generic names such as `image1.png` or `screenshot.png`.

## Usage rules

- Prefer PNG for screenshots and diagrams, and SVG for scalable diagrams when possible.
- Crop screenshots to the relevant part only, and keep the text inside them readable.
- Hide any personal data, secrets, or access keys before saving an image.
- Add descriptive alt text in Markdown. From a lesson file inside `docs/en/git/` or `docs/ar/git/`, for example:

```markdown
![Diagram showing a feature Branch merging into the main Branch](path-to-image.png)
```

- Do not use copyrighted images or logos without a clear license, and cite the source when needed.
- Keep file sizes reasonable so browsing the Repository stays fast.
