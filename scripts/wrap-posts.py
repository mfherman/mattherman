"""Wrap the frozen blogdown posts in the site's header and footer.

Reads archive/blog-src/*.html (Hugo front matter + rendered HTML body) and
writes site/blog/<slug>/index.html for each post, the site/blog/ index, and
site/sitemap.xml.

Re-run after changing the header, footer, or nav:

    python scripts/wrap-posts.py
"""

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "archive" / "blog-src"
OUT = ROOT / "site" / "blog"

# GitHub links into static/ break once static/ is gone, so pin them to the
# last commit of the old site.
OLD_SITE_COMMIT = "d4e9bfe"

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/atkinson-next.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">

<!-- GA4, production only -->
<script>
  if (location.hostname === "mattherman.info") {{
    const s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=G-C7ZE7DTWZW";
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () {{ dataLayer.push(arguments); }};
    gtag("js", new Date());
    gtag("config", "G-C7ZE7DTWZW");
  }}
</script>
</head>
<body>
<main{main_class}>

<p class="site-name"><a href="/">Matt Herman</a></p>
<nav><a href="/work/">Work</a> | <a href="/blog/">Writing</a> | <a href="/resume.pdf">Resume</a> | <a href="mailto:mfherman@gmail.com">Email</a></nav>
<hr>
"""

FOOT = """
<hr>
<footer>Last modified: December 7, 2026 · <a href="https://github.com/mfherman">github</a> · <a href="https://www.linkedin.com/in/matt-herman-research/">linkedin</a> · <span class="score" title="server score, receiver score, server number">0–0–2</span></footer>

</main>
</body>
</html>
"""


# Loaded only on posts with \[ or \( math.
MATHJAX = """<script>window.MathJax = { tex: { inlineMath: [["\\\\(", "\\\\)"]] } };</script>
<script async src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js" integrity="sha384-AHAnt9ZhGeHIrydA1Kp1L7FN+2UosbF7RQg6C+9Is/a7kDpQ1684C2iH2VWil6r4" crossorigin="anonymous"></script>
"""


def parse(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith((" ", "-")):
            meta[key.strip()] = value.strip().strip("'\"")
    body = text[m.end():].replace(
        "github.com/mfherman/mattherman/blob/master/static/",
        f"github.com/mfherman/mattherman/blob/{OLD_SITE_COMMIT}/static/",
    )
    return meta, body


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


posts = []
for src in sorted(SRC.glob("*.html")):
    meta, body = parse(src)
    if meta.get("draft") == "true":
        continue
    title = html.escape(meta["title"], quote=False)
    if "\\[" in body or "\\(" in body:
        body = MATHJAX + body
    page = (
        HEAD.format(title=f"{title} — Matt Herman", main_class=' class="post"')
        + f'\n<h1 class="post-title">{title}</h1>\n'
        + f'<p class="post-meta"><span class="date">{meta["date"]}</span></p>\n\n'
        + body.strip()
        + '\n\n<p class="back"><a href="/blog/">← All posts</a></p>\n'
        + FOOT
    )
    write(OUT / meta["slug"] / "index.html", page)
    posts.append((meta["date"], meta["slug"], title))

items = "\n".join(
    f'  <li><span class="date">{date}</span> <span><a href="/blog/{slug}/">{title}</a></span></li>'
    for date, slug, title in sorted(posts, reverse=True)
)

index = (
    HEAD.format(title="Writing — Matt Herman", main_class="")
    + '\n<h1 class="page-title">Writing</h1>\n'
    + '<p class="lede">Old posts from 2018–2020, mostly about R, census data, maps, and tables.</p>\n\n'
    + f'<ul class="post-list">\n{items}\n</ul>\n'
    + FOOT
)
write(OUT / "index.html", index)

# sitemap: fixed pages plus every post

SITE_URL = "https://mattherman.info"
urls = [f"  <url><loc>{SITE_URL}{path}</loc></url>" for path in ["/", "/work/", "/blog/"]]
urls += [
    f"  <url><loc>{SITE_URL}/blog/{slug}/</loc><lastmod>{date}</lastmod></url>"
    for date, slug, _ in sorted(posts, reverse=True)
]
sitemap = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(urls)
    + "\n</urlset>\n"
)
write(ROOT / "site" / "sitemap.xml", sitemap)

print(f"wrote {len(posts)} posts, the index, and sitemap.xml")
