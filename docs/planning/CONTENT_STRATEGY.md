# Content strategy

## Editorial model

| Content | Canonical source | Site treatment |
| --- | --- | --- |
| Own project overview | Maintainer-approved metadata | Curated summary and repository link |
| Installation/API docs | Project repository / release | Version-aware excerpts or links; avoid conflicting duplicate docs |
| Release | Public GitHub release | Metadata and link; prereleases labeled |
| Upstream tool | Upstream project | Original attribution and reason for interest; link rather than mirroring |
| Research | Reproducible lab experiment | Method, inputs, outputs, limitations and evidence |
| ADR/architecture | Author decision record | Context, options, choice, consequences |
| Notes | Author/editor | Insight, date, sources where needed |

## Initial topics (proposals, verify before publication)
- Platform engineering: Kubernetes lifecycle, IaC, GitOps, observability and operational trade-offs.
- Data engineering: streaming, orchestration, table formats, access control.
- AI engineering: agent architecture, retrieval, model/tool selection, evaluations.
- MCP: local/remote transports, client interoperability, setup and access boundaries.
- DevSecOps and developer tooling: secure CI, policy, trust and provenance.

The website may link to public projects under `letenkov` as well as `letenkov-io`, after explicit approval and verification. The organization is mostly forks; do not present those as original work. No new project transfers are implied.

## Entry templates
Project: title | short verified summary | use case | source/provenance | maturity | official repository URL | docs URL | license (if verified) | release link (if verified) | limitations | review date.
Research: question | status (planned/in progress/completed) | hypothesis | setup and constraints | dataset/source permissions | method | evaluation criteria | results (only if observed) | limitations | artifacts | date.
ADR: status | context | decision | alternatives | consequences | evidence | review date.
Radar: upstream project | category | decision/status | rationale | evidence | assessed date | revisit criterion.

## Language and tone
Russian is the default. Pair each Russian page with an English translation under `/en/`. Use precise, neutral technical language; avoid unsubstantiated superlatives, fake benchmarks, personal details, copied upstream text, or confidential employer/client materials. Distinguish concept, prototype and production implementation.

## Publishing
Draft in a feature branch; review accuracy, provenance, license/permission, links, screenshots, and sensitive fields. Publish through ordinary pull request/merge and static deploy. Content refresh cadence: review active projects at releases, radar decisions periodically, and research after verified result. Remove or mark obsolete content with rationale; avoid breaking stable URLs. No analytics by default.
