# Engineering Lab v0.1.0

Review checkpoint, 2026-12-24. Branch `feature/engineering-lab`, baseline `b87aa72`. See [scope](planning/FEATURE_ENGINEERING_LAB.md) and [catalog review](CATALOG-REVIEW.md).

## Decisions

- Russian is the default at the root. English uses `/en/`. Each locale has five main routes and three project pages.
- The owner approved Threads MCP Spring AI (Preview), AI Business UI (Stable) and AI Revenue Recovery (Experimental) as original projects. CRM is a demo linked from AI Business UI.
- GitHub metadata was reviewed manually. The site uses checked-in YAML. Research has no published studies yet. Repository sync, fork inventory and Technology Radar are outside this release.
- The existing domain and Pages workflow are preserved. A merge to main triggers production deployment. Obtain owner approval before merging, deploying or tagging.

## Local checks

Hugo Extended 0.145.0, Hextra 0.9.7 and Go 1.27.5 locally. CI uses Go 1.24. The installed Hugo 0.172.4 is incompatible with this theme version.

- Built an isolated archive of the baseline using `hugo --gc --minify --baseURL https://example.invalid/` (15 EN pages). The [README](../README.md) build produced 19 RU and 18 EN pages including generated outputs.
- Catalog validation passed for three records. Manual negative checks rejected duplicate slugs, foreign owners, unsupported maturity and provenance, invalid flags, incomplete translations, unapproved demo URLs, invalid tags and extra fields.
- Static checks passed for 16 routes and internal links and anchors in 23 HTML files.
- Local Playwright Chromium review covered both languages at 320, 390, 720 and 1440 CSS pixels. No horizontal overflow on the 16 routes. Navigation from the menu and keyboard activation of a project link passed at 390 and 1440. Language switching preserved the catalog route.
- Hextra initially missed pasted queries and could search before the index loaded. Retested with a 300 ms index delay. Queries `расхождения` and `discrepancies` opened Revenue Recovery in all eight viewport and language combinations.
- Both themes switched successfully. Card text, metadata and link contrast against the page background measured at least 6.70 to 1 in light mode and 10.47 to 1 in dark mode.

## Review boundaries

Browser checks used emulation. Physical phones, Safari, native 200% zoom and a full accessibility audit remain unverified. External projects and the CRM demo were not run as part of this site review. See the pull request for remote CI status. Release acceptance is pending.
