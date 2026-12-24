# Requirements

Status: proposed. P0 = first feature (unless assigned to v0.2); P1/P2 later. Acceptance is evidence-based.

## Functional requirements

| ID | Priority / release | Requirement | Acceptance |
| --- | --- | --- | --- |
| FR-01 | P0 / v0.1 | Homepage communicates Engineering Lab identity, projects, research and docs | Clear purpose and links to real destinations; no demo text |
| FR-02 | P0 / v0.1 | Projects index and project details from curated structured metadata | At least one owner-approved, verified public project; explicit ownership/maturity; repo link |
| FR-03 | P0 / v0.1 | Preserve Docs, About, site search and light/dark mode | Existing meaningful pages preserved; menu, mobile nav and search work; no broken links |
| FR-04 | P0 / v0.1 | Research index supports planned and published work | Real material or truthful empty state; no fabricated study results |
| FR-05 | P0 / v0.2 | GitHub inventory sync with allow-list, pagination, schema and privacy checks | Deterministic sanitized JSON; no private data; reproducible with fixtures |
| FR-06 | P0 / v0.2 | Project categories and client-side or static category navigation | Users can locate selected projects by area and maturity without JS for basic navigation |
| FR-07 | P1 / v0.3 | MCP project docs and compatibility | Link to verified source, tagged release and supported transports/clients only if confirmed |
| FR-08 | P1 / v0.3 | Release summary | Match public, non-draft release metadata; prerelease clearly marked; no invented versions |
| FR-09 | P1 / v0.4 | Research, ADR and engineering note templates | Sources, method, results/limitations and review status visible |
| FR-10 | P1 / v0.5 | Technology Radar | Date, status, rationale, evidence and upstream link; explicitly distinguishes forks |
| FR-11 | P0 / v0.1 | Russian default and English localization | No machine-invented or placeholder translation; English intact; correct language URLs |
| FR-12 | P2 / v1.0 | Metadata and discovery | Titles, descriptions, canonical URLs, sitemap and RSS where supported; no private paths |

## Non-functional requirements
- NFR-01: no server-side runtime in production; static output served through GitHub Pages.
- NFR-02: build on pinned Hugo extended version using existing Go modules; document local exact commands and any necessary changes.
- NFR-03: keyboard-friendly navigation, visible focus, meaningful labels, semantic HTML, WCAG 2.2 AA contrast target; verify mobile and desktop layout.
- NFR-04: avoid needless client dependencies, large imagery and heavy framework migration; content remains usable without optional JS.
- NFR-05: do not embed API tokens, private URLs or raw responses in static assets; validate public visibility at sync and render.
- NFR-06: preserve custom domain; keep /docs/ and /about/ or provide redirects for deliberately changed meaningful paths.
- NFR-07: generated catalog should be deterministic (stable sort and schema); no network call during the browser's page rendering.
- NFR-08: CI rejects invalid content and stale/broken internal links; external transient failures reported separately.
- NFR-09: failed refresh must not overwrite approved last-known-good inventory or trigger an incomplete deploy.
- NFR-10: no analytics, cookies, data collection, or paid hosting introduced without a signed-off decision.
- NFR-11: report release provenance, unknown field values and timestamps honestly. No misleading “production-ready” badge.

## Out of scope
Accounts, dashboard authentication, API endpoints, payment, user-generated content, cloud runtime, centralized secret store, organization-wide repo cleanup, automatic production merge.
