# mattherman.info redesign plan

Branch: `site-redesign`

## Goals

- Professional profile: current role, short bio, resume, contact
- Short descriptions of projects, with links out
- Keep all 12 old blog posts live at their current URLs
- Simple, plain-text look with some personality, nothing generic
- Near-zero maintenance, edited about once a year

## Decisions

| Area | Decision |
|---|---|
| Platform | Hand-written static HTML + one CSS file, no build step |
| Hosting | Netlify, `mattherman.info` |
| Design | Plain text / README style, narrow single column |
| Old posts | Frozen rendered HTML, no R re-run |
| Comments | Drop Disqus |
| Analytics | Google Analytics 4 (`G-C7ZE7DTWZW`) on every page, replacing the dead UA tag |
| RSS | None; old feed URLs redirect to `/blog/` |
| Links | Email, GitHub, LinkedIn |
| Content source | `~/r-projects/mh-resume/resume.qmd` |

## Site map

| Path | Page |
|---|---|
| `/` | Bio, current role, links |
| `/work/` | Project list with blurbs and links |
| `/blog/` | Writing index, dated list |
| `/blog/<slug>/` | 12 frozen posts, slugs unchanged |
| `/resume.pdf` | Current resume |
| `/404.html` | Not-found page |

## Repo layout

```
site/                 # Netlify publish dir
  index.html
  work/index.html
  blog/index.html
  blog/<slug>/index.html
  style.css
  resume.pdf
  rmarkdown-libs/     # widget JS/CSS, paths unchanged
  img/ pdf/ ppt/ csv/ # assets old posts link to
scripts/
  wrap-posts.*        # wraps old post HTML in the new header/footer
archive/blog-src/     # original .Rmd sources, not deployed
netlify.toml
```

Removed: `config.toml`, `themes/`, `index.Rmd`, `content/`, `static/`, `.Rproj`.

## Design

- Early-web personal homepage, one column, about 36em wide, white background
- Newsreader headings, Atkinson Hyperlegible Next body, both self-hosted in `site/fonts/`
- Highlighter theme
  - Phrase highlights: yellow, pink, green
  - Heading underline: blue
  - Links: ink-blue text, thin orange marker stroke, full orange on hover
- Dates as small red stamp boxes
- Round photo floated right, no frame
- Pipe-separated nav: Work | Writing | Resume | Email
- Hidden pickleball references: favicon, "0–0–2" in footer, "Stay out of the kitchen." photo tooltip
- Light mode only
- Code blocks in plain monospace, no syntax highlighter
- Old posts share the same header and footer

## Content

### Bio (`/`)

- Current role: Data Scientist IV, CSG Justice Center, team lead
- Earlier work: ACS ChildStat, CIDI, StoryCorps, Ends Meat
- tidycensus co-author
- One short personal line

### Projects (`/work/`)

| Project | Org | Links |
|---|---|---|
| Justice Counts | CSG | Project site |
| Justice Data Snapshots | CSG | Project site |
| Advancing Data in Corrections | CSG | Project site |
| ChildStat pipeline, dashboards, and Early Alert Dashboard (one entry) | ACS | None (internal) |
| tidycensus, plus a one-line mention of `nycgeo` | Open source | Package sites |
| Homebase shelter-entry NLP | CIDI | None |
| Westchester Covid tracker, labeled "archived, 2020–21" | Personal | Live site + GitHub repo |

Dropped: subway study (the PDF stays at `/pdf/subway.pdf` so old links work).

## Migration of old posts

1. Strip Hugo front matter from `content/blog/*.html`, keep title and date
2. Wrap the body in the new header/footer via `scripts/wrap-posts`
3. Write each one to `site/blog/<slug>/index.html`
4. Copy `rmarkdown-libs/` and assets to the same root paths
5. Check every widget post (leaflet, DT) renders
6. Drop the stray `ppt-patchwork` duplicate (2019-12-26 files)

The script stays in the repo so the header can be re-applied to all posts later.

## Redirects (`netlify.toml`)

| From | To |
|---|---|
| `/projects/` | `/work/` |
| `/pdf/mh-resume.pdf` | `/resume.pdf` |
| `/blog/oh-hello/` | `/blog/` |
| `/index.xml`, `/blog/index.xml` | `/blog/` |

## Phases

1. Scaffold `site/`, `style.css`, home page with bio draft
2. Design pass on the home page until the look is settled
3. Work page with project blurbs
4. Migrate posts and assets, build the writing index, add the GA4 tag to every page
5. Redirects, 404, `netlify.toml`, delete Hugo files
6. Open a PR and review the Netlify deploy preview
7. Change Netlify build settings (no build command, publish `site/`), then merge

