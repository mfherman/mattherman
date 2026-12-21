"""Build every page in site/ from the sources.

Writes:

- site/index.html, site/work/index.html, site/404.html from src/pages/*.html
- site/blog/<slug>/index.html from archive/blog-src/*.html
- site/blog/index.html, site/blog/index.xml (RSS), site/sitemap.xml

The head, masthead, footer, and GA snippet live only in this file. Run:

    python scripts/build.py
"""

import html
import re
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "src" / "pages"
POSTS = ROOT / "archive" / "blog-src"
SITE = ROOT / "site"
SITE_URL = "https://mattherman.info"
OG_IMAGE = f"{SITE_URL}/img/mh.png"
BLOG_LEDE = "Old posts from 2018–2020, mostly about R, census data, maps, and tables."

# GitHub links into static/ break once static/ is gone, so pin them to the
# last commit of the old site.

OLD_SITE_COMMIT = "d4e9bfe"

GA = """
<!-- GA4, production only -->
<script>
  if (location.hostname === "mattherman.info") {
    const s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=G-C7ZE7DTWZW";
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag("js", new Date());
    gtag("config", "G-C7ZE7DTWZW");
  }
</script>
"""

PRELOADS = """<link rel="preload" href="/fonts/atkinson-next.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin>
"""

NAV = '<nav><a href="/work/">Work</a> <span aria-hidden="true">|</span> <a href="/blog/">Blog</a></nav>'

MASTHEAD_HOME = f"""<header class="masthead masthead-home">
<a class="photo" href="/" tabindex="-1" aria-hidden="true"><img src="/img/mh.png" alt="" width="120" height="120"></a>
<div>
<h1>Matt Herman</h1>
{NAV}
</div>
</header>
"""

MASTHEAD_INNER = f"""<header class="masthead">
<a class="photo" href="/" tabindex="-1" aria-hidden="true"><img src="/img/mh.png" alt="" width="64" height="64"></a>
<div>
<p class="site-name"><a href="/">Matt Herman</a></p>
{NAV}
</div>
</header>
"""

SKIP_LINK = '<a class="skip" href="#content">Skip to content</a>'

FOOTER = """
<hr>
<footer><a href="mailto:mfherman@gmail.com">email</a> · <a href="https://github.com/mfherman">github</a> · <a href="https://www.linkedin.com/in/matt-herman-data/">linkedin</a></footer>
"""

# Loaded only on posts with \[ or \( math.

MATHJAX = """<script>window.MathJax = { tex: { inlineMath: [["\\\\(", "\\\\)"]] } };</script>
<script async src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js" integrity="sha384-AHAnt9ZhGeHIrydA1Kp1L7FN+2UosbF7RQg6C+9Is/a7kDpQ1684C2iH2VWil6r4" crossorigin="anonymous"></script>
"""


def render(body, *, title, path, description=None, layout="inner", og_type="website", page_class=""):
    """Wrap body HTML in the shared head, masthead, and footer.

    layout is "home" (large masthead), "inner" (small masthead), or "bare"
    (small masthead; no preloads, feed link, Open Graph, or footer).
    Every layout but "bare" needs a description.
    """
    bare = layout == "bare"
    if not bare and not description:
        raise ValueError(f"{path}: needs a description (layout {layout!r})")
    head = (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{title}</title>\n"
    )
    if description:
        head += f'<meta name="description" content="{html.escape(description)}">\n'
    if not bare:
        url = SITE_URL + path
        head += (
            f'<link rel="canonical" href="{url}">\n'
            f'<meta property="og:title" content="{html.escape(html.unescape(title))}">\n'
            f'<meta property="og:description" content="{html.escape(description)}">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta property="og:type" content="{og_type}">\n'
            f'<meta property="og:image" content="{OG_IMAGE}">\n'
        )
    head += '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
    if not bare:
        head += '<link rel="alternate" type="application/rss+xml" title="Matt Herman — Blog" href="/blog/index.xml">\n'
        head += PRELOADS
    head += '<link rel="stylesheet" href="/style.css">\n'
    head += GA
    cls = f"page {page_class}".strip()
    masthead = MASTHEAD_HOME if layout == "home" else MASTHEAD_INNER
    return (
        f'{head}</head>\n<body>\n{SKIP_LINK}\n<div class="{cls}">\n\n{masthead}<hr>\n\n'
        '<main id="content">\n'
        + body.strip("\n")
        + "\n</main>\n"
        + ("" if bare else FOOTER)
        + "\n</div>\n</body>\n</html>\n"
    )


def front_matter(path, required=()):
    """Split a file into (meta, body). Meta keeps top-level scalar keys only."""
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError(f"{path}: no front matter (a --- block at the top)")
    meta = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith((" ", "-")):
            meta[key.strip()] = value.strip().strip("'\"")
    missing = [key for key in required if not meta.get(key)]
    if missing:
        raise ValueError(f"{path}: front matter is missing {', '.join(missing)}")
    return meta, text[m.end():]


def summarize(body, limit=150):
    """First paragraph with real text, tags stripped, cut at a word boundary."""
    for para in re.findall(r"<p>(.*?)</p>", body, re.S):
        text = " ".join(html.unescape(re.sub(r"<[^>]+>", "", para)).split())
        if len(text) >= 40:
            break
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def long_date(date):
    """2018-02-28 -> February 28, 2018"""
    d = datetime.fromisoformat(date)
    return f"{d:%B} {d.day}, {d.year}"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


# Hand-written pages: src/pages/<name>.html -> /, /404.html, or /<name>/

for src in sorted(PAGES.glob("*.html")):
    meta, body = front_matter(src, required=("title", "layout"))
    name = src.stem
    path = {"index": "/", "404": "/404.html"}.get(name, f"/{name}/")
    out = SITE / path.lstrip("/")
    if path.endswith("/"):
        out = out / "index.html"
    write(
        out,
        render(
            body,
            title=meta["title"],
            path=path,
            description=meta.get("description"),
            layout=meta["layout"],
        ),
    )

# Posts

posts = []
for src in sorted(POSTS.glob("*.html")):
    meta, body = front_matter(src, required=("title", "date", "slug"))
    if meta.get("draft") == "true":
        continue
    body = body.replace(
        "github.com/mfherman/mattherman/blob/master/static/",
        f"github.com/mfherman/mattherman/blob/{OLD_SITE_COMMIT}/static/",
    )
    title = html.escape(meta["title"], quote=False)
    description = meta.get("description") or meta.get("summary") or summarize(body)
    if "\\[" in body or "\\(" in body:
        body = MATHJAX + body
    content = (
        f'<h1 class="post-title">{title}</h1>\n'
        f'<p class="post-meta"><time class="date" datetime="{meta["date"]}">{long_date(meta["date"])}</time></p>\n\n'
        + body.strip()
        + '\n\n<p class="back"><a href="/blog/">← All posts</a></p>\n'
    )
    write(
        SITE / "blog" / meta["slug"] / "index.html",
        render(
            content,
            title=f"{title} — Matt Herman",
            path=f"/blog/{meta['slug']}/",
            description=description,
            og_type="article",
            page_class="post",
        ),
    )
    posts.append((meta["date"], meta["slug"], title, description))

posts.sort(reverse=True)

# Blog index, grouped by year

years = []
for year in sorted({date[:4] for date, *_ in posts}, reverse=True):
    items = "\n".join(
        f'    <li><a href="/blog/{slug}/">{title}</a></li>'
        for date, slug, title, _ in posts
        if date.startswith(year)
    )
    years.append(f"  <h2>{year}</h2>\n  <ul>\n{items}\n  </ul>")

index = (
    '<h1 class="page-title">Blog</h1>\n'
    f'<p class="lede">{BLOG_LEDE}</p>\n\n'
    '<section class="year-list">\n' + "\n".join(years) + "\n</section>\n"
)
write(
    SITE / "blog" / "index.html",
    render(index, title="Blog — Matt Herman", path="/blog/", description=BLOG_LEDE),
)

# RSS feed

def pub_date(date):
    return format_datetime(datetime.fromisoformat(date).replace(tzinfo=timezone.utc), usegmt=True)


items = "\n".join(
    f"""  <item>
    <title>{title}</title>
    <link>{SITE_URL}/blog/{slug}/</link>
    <guid>{SITE_URL}/blog/{slug}/</guid>
    <pubDate>{pub_date(date)}</pubDate>
    <description>{html.escape(description, quote=False)}</description>
  </item>"""
    for date, slug, title, description in posts
)
feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Matt Herman — Blog</title>
  <link>{SITE_URL}/blog/</link>
  <description>{BLOG_LEDE}</description>
  <language>en-us</language>
  <atom:link href="{SITE_URL}/blog/index.xml" rel="self" type="application/rss+xml"/>
{items}
</channel>
</rss>
"""
write(SITE / "blog" / "index.xml", feed)

# Sitemap: fixed pages plus every post

urls = [f"  <url><loc>{SITE_URL}{path}</loc></url>" for path in ["/", "/work/", "/blog/"]]
urls += [
    f"  <url><loc>{SITE_URL}/blog/{slug}/</loc><lastmod>{date}</lastmod></url>"
    for date, slug, *_ in posts
]
sitemap = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(urls)
    + "\n</urlset>\n"
)
write(SITE / "sitemap.xml", sitemap)

print(f"wrote 3 pages, {len(posts)} posts, the blog index, index.xml, and sitemap.xml")
