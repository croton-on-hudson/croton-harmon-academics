# Website

The report as a website, one page per chapter, published at https://crotonschools.org/academics/. It is built with [Hugo](https://gohugo.io) straight from the write-ups where they live in the repository, so there is nothing to copy or regenerate when a write-up changes. The PDF and the website are separate editions of the same markdown.

## Preview

```sh
brew install hugo                          # once
hugo server --source site                  # http://localhost:1313/academics/, reloads as files change
hugo --source site --minify                # build into site/public/ (not committed)
```

## How it works

- `hugo.toml` mounts each write-up and its chart folders into the site at their repository paths. It also holds the report's title, subtitle, author and reading order (`params.chapters`), which `scripts/build_pdf.py` reads too, so both editions always agree. To add a chapter, add it to `params.chapters` with a `key` (its anchor prefix in the PDF), and add its folder's mounts.
- The two editions match: the same chapter and section numbers (12.3, 12.3.1), with the "Where the numbers come from" and "Files" sections unnumbered on the website because the PDF moves them to its appendix, and the same date under each chapter title. The PDF build sets each write-up's date line to the date its text last changed (`scripts/stamp_version.py --dates`).
- `layouts/` holds the templates: `home.html` (title page, where the logo links, with Start reading and a Next card in the fixed bottom bar, both going to Chapter 1), `contents.html` (contents), `page.html` (a chapter, with its previous/next chapter links as two cards in a bar fixed to the bottom, as wide as the text column, the preface's going back to the title page; the contents page has the same bar, back to the title page and on to Chapter 1) and `_partials/header.html` (the fixed header with the chapter and section pickers and the light/dark toggle).
- `layouts/_markup/` rewrites links and images: a link to another write-up goes to its page; links to notebooks, data and other repository files become plain text, as in the PDF.
- `assets/site.css` and `assets/site.js` hold the styles (mobile first; the PDF's palette, plus a dark theme) and the header behavior (section scroll spy, jumps to the top of a section, light/dark choice) and the chart viewer: clicking a chart opens it full screen, and the previous/next buttons, arrow keys and swipes flip through that page's charts, stopping at the first and last. Section headings stick under the header through CSS alone.
- The text face is Report Serif, Adobe's Source Serif 4 cut down to the characters the report uses and renamed, as its license (SIL Open Font License, `static/fonts/LICENSE-report-serif.md`) requires of modified copies. It is a variable font, so bold is set heavier and regular lighter than a two-weight font allows, and both lighter in dark mode. `assets/tiger-sad.svg` is a sad version of the logo, kept for possible later use.

## Deploying

`.github/workflows/deploy-site.yml` builds the site and copies it, with the committed PDF at https://crotonschools.org/academics/croton-harmon-academic-performance.pdf (where the footer and title page link), with rsync over SSH on every push that changes a write-up, a chart, the PDF or the site, and hourly. The hourly run catches the PDF-stamp commits marked `[skip ci]`. The secrets it needs are listed at the top of the workflow.
