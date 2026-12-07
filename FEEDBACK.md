# Site feedback

Feedback on the redesign, logged before implementing.

## Navigation

### "Writing" label

- "Writing" suggests narrative prose, not technical posts
- Rename to "Blog" (matches `/blog/` URLs)
- Keep the "Old posts" heading on the homepage
- "Writing" also appears in:
  - Nav on every page (home, work, blog, 404)
  - Blog index `<title>` and heading (`site/blog/index.html`)

### Nav items

- Nav becomes Work | Blog only; drop Resume and Email
- End the homepage bio with a line linking the resume and email (wording TBD with the bio rewrite)
- Add email to every footer, next to GitHub and LinkedIn
- Resume stays linked from the work page intro

### Header on inner pages

- Work and blog pages lose the homepage header (photo, large name), so the site feels like it changes identity
- Decision: option C from `mockups/header-options.html` on every page
  - Photo on the left, name and nav stacked to its right
  - Inner pages: 64px photo; name links home and is not the `<h1>`, so the page title is the only `<h1>`
  - Homepage: same layout, larger (photo moves from right to left)
- Applies to home, work, blog index, all posts, and 404

## Photo

- Remove the "Stay out of the kitchen." hover text (`title` on `.photo` in `site/index.html`)

## Footer

- Remove the hover text on the "0–0–2" score ("server score, receiver score, server number")
- Keep the score itself
- Applies to every footer: home, work, blog index, and all 11 posts (404 has none)
- Update LinkedIn URL to `https://www.linkedin.com/in/matt-herman-data/`
  - Old `matt-herman-research` URL is in 14 files: home, work, blog index, and all 11 posts

## Homepage lists

### "Old posts" link

- Change "All eleven…" to "More…", matching "Some things I've worked on"

### Post dates

- Drop the red boxed date stamp (`.date`); used on the homepage list, blog index, and each post's meta line
- Homepage "Old posts": drop dates
- Blog index: group posts under year headings, no date on each post (option C in `mockups/date-options.html`)
- Post pages: date as plain gray text in the meta line

## Work page

### "Earlier and on the side" additions

- Add StoryCorps, Ends Meat, and WKCR
- Format: full entries, same as the others in the section (heading, gray label, short paragraph)
- StoryCorps (from resume): Development Associate 2007–08, Door-to-Door Facilitator 2008–11; recorded 500+ interviews, some aired on NPR's Morning Edition; Library of Congress archiving
- Ends Meat: 2015–18; title "A little bit of everything"; link `https://www.endsmeatnyc.com/`
- WKCR: 2002–06; DJ and station manager; link `https://www.wkcr.org` (redirects to a Columbia page)
- Hunter subway study: add back (PLAN.md lists it as dropped; update that)
  - Paper: "The subway as fourth place: anomie, flânerie and the 'crush of persons'," *Applied Mobilities*
  - Hunter College research practicum; mixed methods; 4,000+ observations of rider behavior, subway diaries from 18 participants, logistic regression on gaze and posture
  - Link the existing PDF at `/pdf/subway.pdf`
  - Practicum was Fall 2015 (old project text wrongly said 2016)

## Bio

### Justice Center paragraph (`site/index.html`, first bio paragraph)

- Expand it and add detail about the work
- Drop or downplay prison population forecasts and code review
- Lead with:
  - Advancing Data in Corrections
  - Analyzing criminal justice data to inform policy recommendations
  - Working with state corrections departments
- Possibly mention Justice Counts and other public-facing projects

### Highlighting

- Keep the highlighter style
- Current marks have no clear logic (data scientist, StoryCorps, Ends Meat; not ACS)
- Rule: highlight every employer (Justice Center, ACS, StoryCorps, Ends Meat); drop the mark on "data scientist"
- Colors: a different color for each employer, for now (variant B in `mockups/highlight-employers.html`)
