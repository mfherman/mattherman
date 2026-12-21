"""Check site/ for broken local links and images without alt text.

Every local href or src in site/**/*.html must point to a file in site/
(a folder counts if it has index.html). Every <img> needs an alt attribute;
use alt="" for decorative images. Run:

    python scripts/check_site.py
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

ATTR = re.compile(r'\b(?:href|src)="([^"]*)"')
IMG = re.compile(r"<img\b[^>]*>", re.I)
ALT = re.compile(r"\balt=", re.I)


def page_url(path):
    rel = path.relative_to(SITE).as_posix()
    return "/" + rel


def exists(url_path):
    target = SITE / unquote(url_path).lstrip("/")
    if url_path.endswith("/") or target.is_dir():
        target = target / "index.html"
    return target.is_file()


problems = []
for page in sorted(SITE.rglob("*.html")):
    if "rmarkdown-libs" in page.parts:
        continue
    text = page.read_text(encoding="utf-8")
    base = page_url(page)
    for link in ATTR.findall(text):
        parts = urlsplit(link)
        if parts.scheme or parts.netloc or link.startswith(("#", "mailto:", "data:")):
            continue
        path = urlsplit(urljoin(base, link)).path
        if path and not exists(path):
            problems.append(f"{base}: broken link {link}")
    for tag in IMG.findall(text):
        if not ALT.search(tag):
            problems.append(f"{base}: <img> without alt: {tag[:80]}")

print("\n".join(problems) or "site/ OK: no broken local links, every <img> has alt")
sys.exit(1 if problems else 0)
