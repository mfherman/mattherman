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
| `scripts/check_site.py` | Fails on broken local links and on `<img>` without `alt` |
| `.github/workflows/check.yml` | CI: rebuilds, fails if `site/` differs from the build, runs the check |
| `netlify.toml` | Publish folder and redirects from old URLs |

## Editing

Don't edit HTML in `site/` by hand; the next build overwrites it.

- Home, work, or 404 page: edit the body in `src/pages/`. The front matter needs `title` and `layout` (`home`, `inner`, or `bare`), plus `description` unless the layout is `bare`.
- Head, masthead, nav, footer, or GA: edit the constants and `render()` in `scripts/build.py`.
- Post text or post metadata: edit `archive/blog-src/*.html`. An optional `description:` overrides the one taken from the first paragraph. Give every image `alt` text.
- Then run `python scripts/build.py` and `python scripts/check_site.py`, and commit the changes in `site/`.
- Resume: replace `site/resume.pdf`.

## Old URLs

The site replaced a blogdown/Hugo site, and the old posts still get search traffic.

- Posts keep their old addresses, `/blog/<slug>/`, set by `slug:` in each post's front matter. Never change a slug.
- `netlify.toml` sends other old addresses (`/home/`, `/projects/*`, `/tags/*`, `/categories/*`, old feeds, the old resume PDF) to their new homes with 301s.
- The RSS feed `/blog/index.xml` uses the same `<guid>` values as the old feed, so subscribers don't see duplicates.

## Checks

CI (`.github/workflows/check.yml`) runs on every pull request and every push to `main`. It fails if:

- `site/` differs from a fresh `python scripts/build.py`
- any local `href` or `src` in `site/` points at a missing file
- any `<img>` has no `alt` (use `alt=""` for decorative images)

Redirects only run on Netlify, so check them on the deploy preview.

## Preview

```sh
python -m http.server 8000 --directory site
```

Then open <http://localhost:8000>.
