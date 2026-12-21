# mattherman.info

Personal site: a professional profile plus 11 frozen blog posts from 2018–2020. Read `README.md` for the layout, the editing workflow, and the checks.

## Workflow

- Edit sources, then rebuild: `src/pages/` for pages, `archive/blog-src/` for posts, `scripts/build.py` for the shared head, masthead, footer, and GA, `site/style.css` for styles.
- After any source change, run `python scripts/build.py` then `python scripts/check_site.py`, and commit the regenerated `site/` in the same commit. CI goes red when `site/` drifts from the build.
- Keep the scripts on the Python standard library. Netlify runs no build, so the site stays plain static HTML.

## Constraints

- Old post URLs carry search traffic. Keep every `slug:` as it is, and give any removed or moved URL a 301 in `netlify.toml`.
- Posts are frozen archives. Change them only for broken links, accessibility, or build patches.
- Every content image gets descriptive alt text that states the chart's main finding. Look at the image before writing it.
- Accessibility bar is WCAG AA: 4.5:1 text contrast, 3:1 for UI, one `h1` per page, header and footer outside `<main>`.

## Design

- Early-web look: Newsreader for headings, Atkinson Hyperlegible Next for body, highlighter marks, orange thin-stroke links, light mode only.
- The owner dislikes programmer-flavored styling (man pages, terminal or R console motifs) and the Inter font.
- Pickleball references are hidden on purpose, such as the `0–0–2` score in the footer. Keep them subtle.
- The owner likes to choose among several mockups before committing to a design change. Offer options for visual changes.
