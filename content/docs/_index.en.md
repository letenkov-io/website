---
title: Documentation
---

This documentation explains how the site is maintained and how project information is reviewed. Project-specific installation and operating guides will be linked from their verified project entries.

## Content and provenance

Project descriptions are curated and reviewed. Repository metadata, when added, will be a separate generated snapshot of selected public repositories. A repository's presence, stars, or fork count does not establish that it is original work or actively maintained.

## Local preview

Use the Hugo version documented in the repository's workflow. After dependencies are available, run:

```sh
hugo server
```

Build the static site with:

```sh
hugo --gc --minify
```

## Changes and deployment

Open a pull request for site changes. The pull request workflow builds and checks the static output without deploying it. Production publishing remains tied to the existing GitHub Pages workflow on `main` and requires the repository's normal review and merge process.
