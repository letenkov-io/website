# Roadmap

v0.1.0 is under review. See the [implementation journal](../IMPLEMENTATION-STATE.md). Future releases remain proposals.

| Release | Scope | Exit criteria |
| --- | --- | --- |
| v0.1.0 | MVP site and curated catalog | New homepage, Projects/Research/Docs/About; meaningful content or labeled empty states; real approved project metadata; PR build and mobile review; no production deployment before approval |
| v0.2.0 | GitHub catalog sync | Allow-list schema, sanitized deterministic JSON, safe retries/limits, validated candidate refresh, categories and filters, no secrets/private records |
| v0.3.0 | Documentation and releases | Verified MCP docs and compatibility; canonical links; release summaries for selected projects |
| v0.4.0 | Research and Architecture | Reproducible study and ADR templates; at least one approved, substantive entry; no fictitious results |
| v0.5.0 | Technology Radar | Curated Adopt/Trial/Assess/Hold entries with rationale and dates |
| v1.0.0 | Quality and localization | Stable navigation/design, broken-link checks, semantic/SEO metadata, reviewed translations where approved, operational ownership |

## Dependencies
The owner approved positioning, the first three projects, static delivery and Russian as the default for v0.1.0. Use existing Hugo setup; validate it before adding features. Separate CI dependency repair from feature implementation unless it blocks a reproducible build.

## Operational milestones
- Gate A: approve planning package.
- Gate B: review MVP preview and tests; decide whether to merge/deploy.
- Gate C: approve automated repo read/write scopes and refresh cadence before enabling sync jobs.
- Gate D: decide whether richer frontend is needed only after real requirements emerge.

## Explicitly deferred
Backend, CMS, paid hosting, marketplace, logins, GitHub organization migration, production AI services, generalized dashboard, unapproved analytics, automated merge.

Planning estimates are indicative only, not commitments; refine after inspection/testing.
