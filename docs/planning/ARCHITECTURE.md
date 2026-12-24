# Architecture

Status: proposed. Static-first evolution of the existing site; verify pinned-version features before implementation.

## Baseline and decisions

| ADR | Decision | Rationale / revisit condition |
| --- | --- | --- |
| ADR-001 | Keep Hugo + Hextra | Existing site, docs and deployment are small; reconsider Astro/Starlight only if verified requirements cannot be satisfied reasonably. |
| ADR-002 | Keep GitHub Pages + existing custom domain | No runtime operations or new infrastructure. |
| ADR-003 | Markdown and structured YAML/JSON | Reviewable, portable content and deterministic builds; no CMS/DB. |
| ADR-004 | Separate curated project metadata and generated GitHub snapshot | Editorial intent is owned by maintainer; counts and releases are observations. |
| ADR-005 | Sync only in CI/manual tool, not in browsers | No leaked credentials, runtime rate limits, visitor data or API dependency. |
| ADR-006 | Review-first updates | A scheduled inventory job may propose a PR; no automatic production merge. |
| ADR-007 | Russian default | Owner decision for v0.1.0. English translations use `/en/` and paired `.en.md` files. |

## Building blocks

```mermaid
flowchart TD
  A[Public GitHub sources] --> B[Scheduled or manual sync]
  C[Curated allow-list and metadata] --> B
  B --> D[Validated candidate snapshot]
  D --> E[Review / merge]
  C --> F[Hugo build]
  E --> F
  G[Markdown content and layouts] --> F
  F --> H[Static artifact]
  H --> I[GitHub Pages / letenkov.io]
```

- Content/templates use Hugo capabilities first. Custom templates are narrow and theme-aware.
- Data: `data/projects.yaml` is hand-maintained; `data/repositories.json` is generated once synchronization is implemented. Both are versioned.
- Build is reproducible with checked-in data, no mandatory live public API.
- Project page keys are stable slugs independent of display name. Changing slug requires redirect or documented migration.
- Sync failure leaves the last approved snapshot untouched; display last successful refresh time or unknown when absent.

## Target structure

```text
.github/workflows/
  pages.yaml                   existing production workflow
  ci.yaml                      non-deploying pull request validation
  repository-sync.yaml         optional v0.2 scheduled/manual refresh
assets/                        theme override and design tokens, only as needed
content/
  projects/                    index and canonical details
  docs/                        real project guides
  research/                    study index and reports
  architecture/                ADRs and reference architectures
  notes/                       engineering writing
  radar/                       technology decisions
data/
  projects.yaml                editorial allow-list, maturity and descriptions
  repositories.json            sanitized snapshot (v0.2)
layouts/                       small overrides where required
scripts/                       sync and validation utilities
docs/planning/                 development docs (not Hugo-published)
```

## CI/CD
- v0.1: add PR build/validation with read-only permissions. Existing Pages deploy is still main push/manual only; feature branch is not production.
- Verify pinned versions: existing Pages workflow sets Hugo extended 0.145.0 and Go 1.24, go.mod imports Hextra v0.9.7. Local commands: inspect `hugo version`, run `hugo server` for preview and `hugo --gc --minify` for build. Use a valid base URL for each environment.
- v0.2: scheduled/manual sync reads allow-listed public GitHub repos, validates data and produces candidate snapshot. A dedicated PR bot may commit the snapshot only with approved write permissions; otherwise emit a candidate artifact for review. Never expect a GITHUB_TOKEN-created push/PR to trigger all ordinary workflows; explicitly validate the candidate in the sync job and verify PR/build trigger behavior before enabling automation.
- Merge approved changes through normal repository governance to trigger Pages. Fail closed if data/build validation fails. Keep existing CNAME and Pages deployment permissions.
- Separate Dependabot fix from feature; inspect actual dependency ecosystems and failing logs before altering configuration.

## Threats and safeguards
Untrusted upstream names/descriptions -> render as text with escaping; avoid raw HTML interpolation. Private repository leaks -> explicit allow-list + public check + minimal field projection. Token exposure -> no secrets in generated files/logs/artifacts; least privilege and no PAT by default. Broken or compromised API response -> schema/size bounds, URL allow-list, tests/validation, no deploy on incomplete sync. Maintenance -> pin dependencies and review changes.

## Rollback
Keep main/history intact; review changes in feature branch. After approved deployment, revert the release commit and rebuild with previous approved data. Do not change DNS to troubleshoot an application regression.
