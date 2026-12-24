# Letenkov I/O Engineering Lab

Static technical site for selected open-source projects, research, documentation, and engineering notes. Russian is available at the root URLs; English translations use `/en/`. It is built with Hugo and Hextra and published through the existing GitHub Pages workflow.

## Local development

Use the Hugo extended and Go versions pinned in `.github/workflows/pages.yaml` (Hugo 0.145.0 and Go 1.24). With those tools installed:

```sh
hugo server
```

Build the static site:

```sh
python3 -m pip install PyYAML==6.0.2
python3 scripts/check_catalog.py
hugo --gc --minify --cleanDestinationDir --baseURL https://example.invalid/
python3 scripts/check_site.py
```

Use a Python virtual environment (CI uses Python 3.12). The build cleans the generated `public/` directory. Hugo may need network access the first time it downloads the Hextra module. The checks cover the curated schema, paired routes, internal links and anchors. Public visibility and release links require manual review.

## Content

- Each `data/projects.yaml` slug needs matching `content/projects/<slug>.md` and `<slug>.en.md` pages. Keep titles identical and include `{{< projects >}}` before the localized use case and limitations.
- The same shortcode renders the full catalog on the section index and only featured records on the homepage. Supply both description languages, add labels in `i18n/` and omit the release tag until a public release exists. The README link is derived from the repository name.
- `data/projects.yaml` is the curated project source. Add entries only after verifying public visibility, provenance, description, and maturity and obtaining maintainer approval.
- `content/research/` contains reproducible engineering investigations. Do not publish planned work as completed results.
- `content/docs/` documents site conventions and links to project-specific canonical documentation.
- Russian source files use the default unsuffixed names; English translations use Hugo's `.en.md` suffix (for example, `page.en.md` and `_index.en.md`).
- [Planning](docs/planning/README.md) and [implementation notes](docs/IMPLEMENTATION-STATE.md) are internal repository documents outside Hugo content.
- The [search partial](layouts/partials/scripts/search.html) adapts Hextra 0.9.7 to wait for the local index and handle pasted queries. Recheck the loader and browser search when upgrading Hextra.

## Review and publishing

Pull requests run a static build and output checks. That workflow does not deploy. The existing Pages workflow deploys changes merged to `main`; merging and production publication remain subject to normal maintainer review.
