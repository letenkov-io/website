# Project catalog

## Source policies
Only explicitly approved public repositories within the source owners `letenkov-io` and `letenkov` are eligible. Source owner configuration is not permission to publish every repository. Exclude private and internal visibility; verify visibility on each refresh. Public forks are opt-in and separate from original work. Do not treat fork count, stars or timestamps as maturity.

## Data ownership

1. `data/projects.yaml` (human curated, see [current records](../../data/projects.yaml) for the MVP schema): stable slug, repository key, description, category, source kind, maturity, featured, docs URL and review date.
2. `data/repositories.json` (generated, v0.2): minimal public GitHub observations keyed by full repository name; schema version and successful refresh timestamp.
3. Hugo combines records by full_name. A missing/unverified repo must not be presented as verified; private/removed repos must be removed from candidate publication and flagged for maintainer review. Never publish raw API output.

### Example (illustrative, not an approved inventory)

```yaml
schema_version: 1
projects:
  - slug: website
    repository: letenkov-io/website
    category: developer-experience
    source_kind: original
    maturity: stable
    featured: false
    description:
      ru: Технический сайт Letenkov I/O.
      en: Static technical site for Letenkov I/O.
    reviewed_on: "2026-12-24"
```

The example maturity is illustrative; the owner must explicitly approve the actual list and labels. Do not infer editorial status from GitHub.

Categories: ai-mcp, platform-engineering, data-engineering, devsecops, observability, developer-experience, research, other.
Source kinds: original, maintained-fork, reference-upstream.
Maturity: planned, experimental, preview, stable, archived.

For v0.1 the README link comes from the repository name. Optional `release` and `demo` fields are reviewed manually. The validator accepts only the categories, source kind and maturity labels currently translated. The expanded vocabulary and generated release metadata are planned for v0.2 and v0.3.

### Generated schema

```json
{
  "schema_version": 1,
  "refreshed_at": "2026-12-24T00:00:00Z",
  "repositories": [
    {
      "full_name": "example-owner/example-repository",
      "html_url": "https://github.com/example-owner/example-repository",
      "visibility": "public",
      "fork": false,
      "upstream_url": null,
      "archived": false,
      "language": null,
      "license_spdx": null,
      "stars": null,
      "updated_at": null,
      "latest_release": null
    }
  ]
}
```

Illustrative only. Optional latest_release object: tag_name, name, html_url, published_at, prerelease. Do not publish draft releases. Unknown fields are null; no invented release or zero counts.

## Sync workflow (v0.2)
- Read curated allow-list; validate schema and reject unknown keys, duplicate slugs, malformed repository identifiers and unapproved owners.
- Retrieve only selected public repository metadata; follow bounded pagination where a collection is required. Fetch latest relevant non-draft release; handle no release as null. Explicitly label prerelease when selected.
- Use public API with least-privilege CI token only when needed; no client-side API or broad PAT by default. Account for request budget and rate-limit headers, timeouts, retry/backoff only for transient failures, and bound total calls.
- Project only required fields; validate URLs (HTTPS, expected GitHub origin and repo path for repository/release links); escape untrusted strings. Avoid author emails, collaborator lists, private URLs and raw logs.
- Validate and deterministically sort keys/records, compute candidate diff, write atomically. Do not update last-good snapshot if incomplete.
- Produce a reviewable PR when approved, or artifact until write permission is granted; no automatic merge. Set refresh timestamp only for successful full refresh.
- If a repo becomes private or access is uncertain, fail closed: do not publish its metadata, flag for removal, keep existing production deployment unchanged pending expedited review/removal; do not publish an invalid replacement. The site owner should promptly remove already-published stale metadata.

## Tests
Fixtures for public original, fork/upstream, archived, missing release, prerelease, rate limit, 404/private, malformed metadata, pagination, invalid URL, duplicate slug, forbidden owner, injected markup, no token in output, deterministic serialization and unchanged snapshot after failure.

## UI
Only curated verified records are listed as projects. Group by category and source kind as appropriate. Show maturity explicitly; optional stars/version only from validated snapshot; provide source links. Radar is a separate editorial view, not an automatic list of all forks.
