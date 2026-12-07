# mattherman.info

Source for my personal site, [mattherman.info](https://mattherman.info).

The site is hand-written static HTML with no build step. Netlify serves the `site/` folder as is.

## Layout

| Path | What it is |
|---|---|
| `site/` | Everything that is served |
| `site/style.css` | The one stylesheet |
| `site/blog/<slug>/` | Old blog posts (2018–2020), generated |
| `archive/blog-src/` | Original blogdown sources for the posts, not served |
| `scripts/wrap-posts.py` | Wraps the posts in the site header and footer; writes the writing index and `sitemap.xml` |
| `netlify.toml` | Publish folder and redirects from old URLs |

## Editing

- Home and work pages: edit `site/index.html` and `site/work/index.html` directly.
- Header, nav, or footer: change them in each page, plus `HEAD` and `FOOT` in `scripts/wrap-posts.py`, then run `python scripts/wrap-posts.py` to regenerate the posts and the writing index.
- Resume: replace `site/resume.pdf`.

## Preview

```sh
python -m http.server 8000 --directory site
```

Then open <http://localhost:8000>.
