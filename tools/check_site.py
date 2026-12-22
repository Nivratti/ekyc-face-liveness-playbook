#!/usr/bin/env python3
"""Check the built site for problems that a strict build does not report.

    zensical build --clean --strict
    python tools/check_site.py

Standard library only. It checks that
  * every internal link, anchor, image, script and style sheet exists, also inside raw HTML
  * every old address redirects to a page and section that exist
  * every page is in the navigation, and every asset is used
  * every image has a text alternative
  * no page loads anything from another server
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS, SITE = ROOT / "docs", ROOT / "site"
REDIRECT = re.compile(r'http-equiv="refresh" content="0; url=([^"]+)"')


class Page(HTMLParser):
    def __init__(self, html: str):
        super().__init__()
        self.ids, self.links, self.assets, self.no_alt = {""}, [], [], []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "link" and "stylesheet" in (a.get("rel") or ""):
            self.assets.append(a.get("href", ""))
        if tag in ("img", "script", "iframe", "video", "source") and a.get("src"):
            self.assets.append(a["src"])
        if tag == "img" and not a.get("alt"):
            self.no_alt.append(a.get("src", "?"))


def external(url: str) -> bool:
    return bool(urlsplit(url).scheme or url.startswith("//"))


def resolve(page: Path, url: str) -> Path:
    """The file that a relative address on `page` points to."""
    path = unquote(urlsplit(url).path)
    target = page if not path else (page.parent / path).resolve()
    return target / "index.html" if target.is_dir() else target


def main() -> int:
    if not (SITE / "index.html").exists():
        print("No built site. Run: zensical build --clean --strict")
        return 1
    problems: list[str] = []
    pages: dict[Path, Page] = {}
    redirects: dict[Path, str] = {}
    for file in sorted(SITE.rglob("*.html")):
        html = file.read_text(encoding="utf-8")
        moved = REDIRECT.search(html)
        if moved:
            redirects[file] = moved.group(1)
        elif file.name != "404.html":
            pages[file] = Page(html)

    def check(source: Path, url: str, what: str):
        target, anchor = resolve(source, url), unquote(urlsplit(url).fragment)
        name = source.relative_to(SITE)
        if not target.exists():
            problems.append(f"{name}: {what} not found: {url}")
        elif target in redirects and source in pages:
            problems.append(f"{name}: {what} uses an old address: {url}")
        elif anchor and target in pages and anchor not in pages[target].ids:
            problems.append(f"{name}: section not found: {url}")

    used: set[Path] = set()
    for file, page in pages.items():
        for url in page.links:
            if not external(url):
                check(file, url, "link")
        for url in page.assets:
            if external(url):
                problems.append(f"{file.relative_to(SITE)}: loads from another server: {url}")
            else:
                check(file, url, "file")
                used.add(resolve(file, url))
        problems += [f"{file.relative_to(SITE)}: image without a text alternative: {src}" for src in page.no_alt]
    for file, url in redirects.items():
        check(file, url, "redirect target")

    config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    nav = config[config.index("\nnav:"):]
    text = config + "".join(p.read_text(encoding="utf-8") for p in DOCS.rglob("*.md"))
    for md in sorted(DOCS.rglob("*.md")):
        if str(md.relative_to(DOCS)) not in nav:
            problems.append(f"docs/{md.relative_to(DOCS)}: not in the navigation")
    for asset in sorted((DOCS / "assets").rglob("*")):
        if asset.is_file() and asset.name not in text and SITE / asset.relative_to(DOCS) not in used:
            problems.append(f"docs/{asset.relative_to(DOCS)}: not used on any page")

    for line in problems:
        print(line)
    print(f"{len(pages)} pages, {len(redirects)} redirects, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
