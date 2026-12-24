from pathlib import Path
from html.parser import HTMLParser
import sys
from urllib.parse import unquote, urljoin, urlsplit

from check_catalog import load_catalog


ROOT = Path("public")
REQUIRED = (
    "index.html",
    "projects/index.html",
    "research/index.html",
    "docs/index.html",
    "about/index.html",
    "en/index.html",
    "en/projects/index.html",
    "en/research/index.html",
    "en/docs/index.html",
    "en/about/index.html",
)
FORBIDDEN_TEXT = (
    "This is a demo of the theme",
    "Hello, World!",
    "Demo Page",
    "A simple demo page.",
    "Pages can be organized into folders.",
    "This page is under a folder.",
)


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.lang = ""
        self.ids = set()
        self.links = set()
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang", "").split("-")[0]
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.add(attrs["href"])


def main() -> int:
    projects = load_catalog()
    required = set(REQUIRED)
    for prefix in ("", "en/"):
        expected = {f"{prefix}projects/{p['slug']}/index.html" for p in projects}
        actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / prefix / "projects").glob("*/index.html")}
        if actual != expected:
            sys.exit(f"Project pages differ from catalog: {actual ^ expected}")
        required.update(expected)
    missing = [path for path in required if not (ROOT / path).is_file()]
    if missing:
        print("Missing expected routes:", ", ".join(missing), file=sys.stderr)
        return 1

    problems = []
    pages = {}
    for path in ROOT.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        pages[path.relative_to(ROOT).as_posix()] = Page(text)
        for phrase in FORBIDDEN_TEXT:
            if phrase in text:
                problems.append(f"{path}: contains theme demo text {phrase!r}")

    for name in required:
        page = pages[name]
        en = name.startswith("en/")
        other = name[3:] if en else "en/" + name
        if page.lang != ("en" if en else "ru") or "/" + other[:-10] not in page.links:
            problems.append(f"{name}: wrong language or missing translation link")
    for name, page in pages.items():
        for href in page.links:
            url = urlsplit(urljoin("https://example.invalid/" + name, href))
            if url.hostname not in {"example.invalid", "letenkov.io"}:
                continue
            target = unquote(url.path).lstrip("/")
            if (ROOT / target).is_dir():
                target = target.rstrip("/") + "/index.html" if target else "index.html"
            if not (ROOT / target).is_file():
                problems.append(f"{name}: missing target {href}")
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                problems.append(f"{name}: missing anchor {href}")

    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1

    print(f"Checked {len(required)} bilingual routes and internal links in {len(pages)} HTML files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
