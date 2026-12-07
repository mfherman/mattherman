# mattherman.info

Source for my personal site, [mattherman.info](https://mattherman.info).

The site is static HTML. A small Python script (standard library only) writes every page into `site/`, and the output is committed. Netlify serves `site/` as is, with no build step.

## Layout

| Path | What it is |
|---|---|
| `site/` | Everything that is served; HTML pages, `blog/index.xml`, and `sitemap.xml` are generated |
| `site/style.css` | The one stylesheet |
| `site/blog/<slug>/` | Old blog posts (2018–2020), generated |
| `src/pages/` | Body content of the home (`index.html`), work (`work.html`), and 404 (`404.html`) pages |
| `archive/blog-src/` | Original blogdown sources for the posts, not served |
| `scripts/build.py` | Shared head, masthead, and footer; writes all pages, the blog index, the RSS feed, and `sitemap.xml` |
| `netlify.toml` | Publish folder and redirects from old URLs |

## Editing

Don't edit HTML in `site/` by hand; the next build overwrites it.

- Home, work, or 404 page: edit the body in `src/pages/`. The front matter sets `title`, `description`, and `layout` (`home`, `inner`, or `bare`).
- Head, masthead, nav, footer, or GA: edit the constants and `render()` in `scripts/build.py`.
- Post text or post metadata: edit `archive/blog-src/*.html`. An optional `description:` overrides the one taken from the first paragraph.
- Then run `python scripts/build.py` and commit the changes in `site/`.
- Resume: replace `site/resume.pdf`.

## Preview

```sh
python -m http.server 8000 --directory site
```

Then open <http://localhost:8000>.
