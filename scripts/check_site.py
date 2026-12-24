from pathlib import Path
import sys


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


def main() -> int:
    missing = [path for path in REQUIRED if not (ROOT / path).is_file()]
    if missing:
        print("Missing expected routes:", ", ".join(missing), file=sys.stderr)
        return 1

    problems = []
    for path in ROOT.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        for phrase in FORBIDDEN_TEXT:
            if phrase in text:
                problems.append(f"{path}: contains theme demo text {phrase!r}")

    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1

    print(f"Checked {len(REQUIRED)} required routes and found no theme demo text.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
