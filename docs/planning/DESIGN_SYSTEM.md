# Design system — Engineering Lab

Status: direction for review; do not introduce a second UI framework. Verify actual contrast and behavior in the supported Hextra version.

## Visual identity
Professional, minimal, technical, editorial. Favor legibility and real content over pseudo-terminal decoration, fake KPIs, gradients, generic stock illustrations or empty cards. A consistent light/dark design inherits Hextra's accessibility baseline.

Primary brand: Letenkov I/O. Descriptor: Independent Engineering Lab. Russian default with English under `/en/`.

## Suggested color tokens

| Token | Light | Dark | Purpose |
| --- | --- | --- | --- |
| background | #FFFFFF | #0B1220 | Page |
| surface | #F8FAFC | #111827 | Cards, sidebar |
| text | #0F172A | #F1F5F9 | Main copy |
| muted | #475569 | #94A3B8 | Supporting copy |
| accent | #1D4ED8 | #93C5FD | Links, CTA, focus |
| border | #CBD5E1 | #334155 | Dividers |
| success | #166534 | #86EFAC | Verified status |
| warning | #92400E | #FCD34D | Experimental / caution |

These are proposed tokens, not mandatory if Hextra already provides equivalent accessible values. Test contrast for all states; text status labels must not rely on color alone.

## Layout
- Navigation: Projects, Research, Docs, About; add Architecture, Radar and Changelog when useful content exists. Include search, GitHub link and theme control.
- Homepage: clear headline, short purpose, two CTA links; selected real projects; research/notes paths; optional link to letenkov.ru. Avoid duplicated sections and promotional filler.
- Projects: readable list/cards with name, description, area, maturity, source kind and links; optionally filter by area/status. Use static category links as fallback.
- Detail: problem and use case, project provenance, verified installation docs, supported platform/version where known, release and repo links, limitations.
- Research: title, status/date, abstract, method, evidence, limitations.
- Docs: existing sidebar, breadcrumbs or equivalent clear navigation, code blocks with copy capability where supported.
- Responsive layout: 1 column mobile, 2–3 columns where sufficient room; content width allows long URLs and code without horizontal page scroll. Do not add a separate mobile experience.

## Components and states
Project card, source-kind label, maturity label, release summary, research entry, author note, accessible callout, navigation links, honest empty-state copy. Maturity: Planned, Experimental, Preview, Stable, Archived (explicit editorial judgment, not inferred from tags). Source: Original, Maintained fork, Reference/Upstream. For a project with unverified data, omit value or state Unknown. Never fake badges or downloads.

## Review checklist
Desktop and mobile screenshot/inspection; keyboard traversal; visible focus; light/dark; contrast; 200% zoom; working search; no clipped text, overlapping cards or broken inline code; no demo/template copy. Use real project content, not fake metrics.
