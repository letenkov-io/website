"""Validate the owner-reviewed v1 catalog before rendering it."""
from datetime import date
from pathlib import Path
import re

import yaml


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(data):
    require(isinstance(data, dict) and set(data) == {"schema_version", "projects"}
            and type(data["schema_version"]) is int and data["schema_version"] == 1,
            "Expected catalog schema v1")
    projects = data["projects"]
    require(isinstance(projects, list) and projects, "Expected a non-empty project list")
    required = set("slug repository category source_kind maturity featured reviewed_on description".split())
    slugs, repositories = set(), set()
    for i, item in enumerate(projects):
        require(isinstance(item, dict) and required <= item.keys() <= required | {"release", "demo"},
                f"Project {i}: invalid fields")
        for key in item.keys() - {"featured", "description"}:
            require(isinstance(item[key], str), f"Project {i}: expected text for {key}")
        slug, repo = item["slug"], item["repository"]
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) and slug not in slugs,
                f"Invalid or duplicate slug {slug}")
        require(re.fullmatch(r"(letenkov|letenkov-io)/[a-zA-Z0-9][a-zA-Z0-9._-]*", repo)
                and repo.lower() not in repositories, f"{slug}: invalid or duplicate repository")
        slugs.add(slug)
        repositories.add(repo.lower())
        require(item["source_kind"] == "original", f"{slug}: MVP supports approved originals only")
        require(item["category"] in {"ai-mcp", "developer-experience", "data-engineering"},
                f"{slug}: unsupported category")
        require(item["maturity"] in {"preview", "stable", "experimental"}, f"{slug}: invalid maturity")
        require(type(item["featured"]) is bool, f"{slug}: invalid featured flag")
        date.fromisoformat(item["reviewed_on"])
        desc = item["description"]
        require(isinstance(desc, dict) and set(desc) == {"ru", "en"}
                and all(isinstance(s, str) and s.strip() for s in desc.values()),
                f"{slug}: missing translated description")
        if "release" in item:
            require(re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", item["release"]), f"{slug}: invalid tag")
        if "demo" in item:
            require(repo == "letenkov/ai-business-ui" and
                    item["demo"] == "https://letenkov.github.io/ai-business-ui-demo-crm/",
                    f"{slug}: unapproved demo")
    return projects


def load_catalog():
    return validate(yaml.safe_load(Path("data/projects.yaml").read_text(encoding="utf-8")))


if __name__ == "__main__":
    print(f"Validated {len(load_catalog())} projects")
