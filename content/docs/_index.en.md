---
title: Documentation
---

Open a project's README in the [project catalog]({{< relref "/projects" >}}) for installation and setup instructions.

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
