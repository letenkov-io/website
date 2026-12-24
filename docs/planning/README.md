# Letenkov I/O Engineering Lab — planning package

The MVP scope was approved with Russian as the default. Release acceptance is pending. Prepared 2026-12-24. This directory is internal repository planning documentation, not public Hugo content. See the implementation journal for current progress.

| Document | Purpose |
| --- | --- |
| [PRODUCT_VISION.md](PRODUCT_VISION.md) | Audience, positioning, value and non-goals |
| [REQUIREMENTS.md](REQUIREMENTS.md) | Functional and non-functional requirements |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Static-first architecture, workflows, decisions |
| [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md) | Visual and accessible UI principles |
| [CONTENT_STRATEGY.md](CONTENT_STRATEGY.md) | Editorial rules and publishing model |
| [PROJECT_CATALOG.md](PROJECT_CATALOG.md) | Curated project inventory and GitHub synchronization |
| [ROADMAP.md](ROADMAP.md) | Iterations and exit criteria |
| [FEATURE_ENGINEERING_LAB.md](FEATURE_ENGINEERING_LAB.md) | First implementation task for Codex |
| [Implementation state](../IMPLEMENTATION-STATE.md) | MVP checks and remaining decisions |

## Observed baseline
- Website repository: https://github.com/letenkov-io/website
- Default branch: main; inspected commit b87aa72804743a236e20251d3ef3b964e25c.
- Existing Go module imports Hextra v0.9.7 (see [go.mod](../../go.mod)); Pages workflow pins Hugo extended 0.145.0 and Go 1.24.
- [hugo.yaml](../../hugo.yaml) configures Docs, About, search, GitHub, and an edit URL. [content](../../content) contains a technical-notes landing page and theme demonstration documentation.
- Existing domain and deployment: [CNAME](../../CNAME), [Pages workflow](../../.github/workflows/pages.yaml).
- [Dependabot](../../.github/dependabot.yml) targets npm and Bundler; investigate failures and align ecosystems with actual dependencies as a separate task.
- Organization search returned 223 repositories on 2026-12-24, 222 public and 217 forks. These are point-in-time observations, not static website metrics or proof of ownership.
- The separate https://letenkov.ru/ site serves professional services and business positioning; the lab should complement it.

## Review gates
1. Agree on vision and scope before implementation.
2. Approve core navigation, curated first project list and design direction.
3. Review the feature branch and preview before merging.
4. Production deployment remains the owner's decision.
