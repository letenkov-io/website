# Letenkov I/O Engineering Lab

Static technical site for selected open-source projects, research, documentation, and engineering notes. Russian is available at the root URLs; English translations use `/en/`. It is built with Hugo and Hextra and published through the existing GitHub Pages workflow.

## Local development

Use the Hugo extended and Go versions pinned in `.github/workflows/pages.yaml` (Hugo 0.145.0 and Go 1.24). With those tools installed:

```sh
hugo server
```

Build the static site:

```sh
hugo --gc --minify
```

The output is written to `public/`. Hugo may need network access the first time it downloads the Hextra module.

## Content

- `content/projects/` contains the selected project catalog landing page.
- `data/projects.yaml` is the curated project source. Add entries only after verifying public visibility, provenance, description, and maturity and obtaining maintainer approval.
- `content/research/` contains reproducible engineering investigations. Do not publish planned work as completed results.
- `content/docs/` documents site conventions and links to project-specific canonical documentation.
- Russian source files use the default unsuffixed names; English translations use Hugo's `.en.md` suffix (for example, `page.en.md` and `_index.en.md`).
- `docs/planning/` contains the proposed development plan and is not published as website content.

## Review and publishing

Pull requests run a static build and output checks. That workflow does not deploy. The existing Pages workflow deploys changes merged to `main`; merging and production publication remain subject to normal maintainer review.
