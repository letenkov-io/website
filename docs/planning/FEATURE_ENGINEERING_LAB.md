# Feature: Letenkov I/O Engineering Lab — MVP v0.1.0

## Context
Modernize https://letenkov.io in the existing https://github.com/letenkov-io/website repository. Current Hugo/Hextra site uses demo documentation and technical-notes content. The goal is to make it an independent engineering lab, without turning it into another services site or introducing a backend.

Read [vision](PRODUCT_VISION.md), [requirements](REQUIREMENTS.md), [architecture](ARCHITECTURE.md), [design system](DESIGN_SYSTEM.md), [content strategy](CONTENT_STRATEGY.md), [catalog](PROJECT_CATALOG.md), and [roadmap](ROADMAP.md) before implementing.

## Deliverables
1. Inspect current tree, Hugo/Hextra capabilities, pinned toolchain and baseline build; report blockers. Preserve current domain, existing meaningful URLs and Go module setup.
2. Propose initial nav/layout and obtain maintainer approval for actual first project entries. Do not publish all forks. Verify public repo provenance and descriptions. Use curated YAML; if approval pending, show truthful empty state in preview, do not claim catalog complete.
3. Develop a responsive Russian-first homepage and navigation: Projects, Research, Docs, About, search, GitHub, theme switch. Preserve meaningful technical notes in an appropriate path.
4. Implement project index and details using minimal Hugo templates/shortcodes and curated metadata; show source kind, maturity and canonical URL. Initial catalog should use only verified approved records.
5. Replace demo documentation with meaningful content or a clearly labeled coming/empty state. Research index should distinguish planned from completed work. Keep About and cross-link letenkov.ru for services.
6. Add non-deploying CI validation for PRs; align build with pinned Hugo extended and Go setup; validate internal links, content/catalog schema and generated routes. Inspect responsive layout, keyboard access, dark/light themes and search.
7. Update contributor README with local build, preview, content conventions, and deployment boundaries. Record intentional decisions and any prerequisites.
8. Present preview/commit diff for maintainer review; do not merge or deploy.

## Acceptance checklist
- [ ] Baseline and final build commands/results documented; final build succeeds.
- [ ] Home identifies Independent Engineering Lab; no demo filler or false claims.
- [ ] Projects, Research, Docs and About have working navigation; meaningful existing URLs retained or redirected.
- [ ] Catalog displays verified, approved public project(s), distinguishes original from fork, and never leaks secrets or private repos.
- [ ] Russian-first; no fake translations or metrics. Accessible labels, keyboard navigation, focus, contrast and mobile layouts checked.
- [ ] No mandatory live API calls in browser, no backend, no database, no extra hosting or analytics.
- [ ] GitHub Pages workflow and CNAME preserved; PR build does not deploy.
- [ ] Documentation and tests updated; limitations and review decisions reported.
- [ ] No merge to main, release tag or production deploy without explicit owner approval.

## Boundaries
Work on `feature/engineering-lab` or maintainer-designated branch. Do not disable signing. Use framework-first design. Automated GitHub sync, release ingestion, Radar, and detailed architecture are later iterations, not requirements for this MVP. If a blocking dependency fix is necessary, explain it and separate the change. Do not add or transfer unrelated Git repositories.

## Agent execution prompt

Implement only MVP v0.1.0 according to this feature and repository instructions. Start by inspecting the baseline and build. Present a short implementation plan and any decisions requiring approval before making irreversible changes. Prefer existing framework capabilities. Work in small, reviewable increments, verify the running preview and final static output, and report exact tests run and remaining risks. Do not merge or deploy production.
