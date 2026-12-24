# PDF design system

The printed edition (`scripts/build_pdf.py`, styled by `scripts/pdf-style.css`) is set like a public annual report: white paper, well-set text and black type doing the structural work, with the district's orange as a quiet accent. Every value is a token, a CSS custom property defined once in the `:root` block at the top of `pdf-style.css`. The rest of the stylesheet uses only `var(--token)`. To change the look, change a token; to add an element, build it from existing tokens. Add a new token only when no existing one fits, and document it here.

The stylesheet is filled in with Python %-formatting, so every literal percent sign in it, comments included, is written `%%`.

## Principles

- **Orange is an accent, not a fill.** It appears in five places only: the title-page bar, the chapter label and its rule, heading section numbers (h2, h3), contents chapter numbers, and footnote reference numbers. Its light tint marks the caption rule and link underlines. Nothing else is orange. Never use it for a background, a whole heading or body text.
- **Serif for words, sans for data.** The serif (Charter) carries everything a reader reads as prose or as a title: body text, the title page, chapter and section titles (h1-h3), the contents entries and footnotes. The sans (Avenir Next) is kept for what is data or apparatus: the chapter label, section and page numbers, h4 run-in headings, chart captions, tables, the title-page version and date, and the footer. A mono (Menlo) for code and file names. A heading is serif even when its number beside it is sans.
- **One element, one look.** The same markdown produces the same rendering in every chapter. Style by element and by the classes `build_pdf.py` emits, never by chapter.
- **Readability over style.** Body text 10.5pt; tables no smaller than 8pt; all text passes WCAG AA on white and on the table fills. Nothing hides content, and the charts keep their own palette (set in `reports/charts/charts.ipynb`, governed by `.claude/review-guide.md`), without frames.

## Typography

| Token | Font | Size / line height | Weight | Used for |
|---|---|---|---|---|
| `--size-title` | serif (`--font-display`) | 30pt / 1.12 | regular | Title-page title |
| `--size-chapter` | serif | 22pt / 1.18 | regular | Chapter and front-matter title (h1), "Contents" heading |
| `--size-h2` | serif | 14pt / 1.25 | bold | Section heading; also the title-page author line (regular) |
| `--size-h3` | serif | 11.5pt / 1.3 | bold | Subsection |
| `--size-h4` | sans | 10.5pt / 1.3 | semibold | Minor heading |
| `--size-body` | text | 10.5pt / 1.45 | regular; bold for key sentences | Paragraphs, lists, blockquotes |
| `--size-front` | serif | 9.5pt / 1.5 (`--lh-front`) | regular | Front-matter prose (the Preface), a step below body text |
| `--size-subtitle` | text | 12.5pt / 1.4 | regular | Title-page subtitle (`div.sub`) |
| `--size-toc-ch` | serif; numbers sans | 10pt / 1.35 (`--lh-toc`) | bold; numbers medium, page number semibold | Contents chapter and front-matter rows |
| `--size-toc-sec` | serif; numbers sans | 9pt / 1.35 | regular; numbers medium | Contents section rows |
| `--size-caption` | sans | 8.8pt / 1.4 | regular; opening sentence semibold | Chart captions; title-page version and date |
| `--size-table` | sans | 8.4pt / 1.3 | regular; header semibold | Tables |
| `--size-table-dense` | sans | 8pt / 1.3 | as tables | Tables with 8 or more columns |
| `--size-footnote` | text | 8.5pt / 1.4 | regular | Footnotes |
| `--size-code` | mono | 8.2pt | regular | Inline code, file names, code blocks |
| `--size-label` | sans | 8pt / 1.2 | semibold, uppercase, tracking `--track-label` (0.14em) | Chapter label ("Chapter 3") |
| `--size-footer` | sans | 7.5pt | regular; page number semibold | Page footer |

- **Families:** `--font-text` Charter, then Iowan Old Style, Georgia, Times New Roman. `--font-display` is the face for titles and h1-h3; it is set to `--font-text`, so one change swaps all titles to another serif. `--font-sans` Avenir Next, then Helvetica Neue, Helvetica, Arial. `--font-mono` Menlo, then SF Mono, Monaco, Consolas. All ship with macOS, so Chrome finds them.
- **Weights:** `--weight-regular` 400, `--weight-medium` 500, `--weight-semibold` 600 (Avenir Next Demi Bold), `--weight-bold` 700 (Charter Bold: h2, h3, contents chapter rows and bold key sentences). Charter has no semibold, so serif text uses only regular and bold. Large serif titles (title page, h1, Contents) are regular: at that size weight comes from the size, and regular reads more refined.
- **Figures:** tables, captions, contents and section numbers use `tabular-nums`, so columns of numbers line up.
- **Measure:** 6.5in at 10.5pt Charter, about 90-95 characters a line. That is longer than the ideal 65-80. Each extra 0.1in of side margin adds about 1% more pages (before the preface, 0.8in margins gave 246 pages, 1in 249, 1.1in 252); 1in was chosen as the balance between line length and page count.

## Color

| Token | Hex | Contrast on white | Used for |
|---|---|---|---|
| `--orange` | `#b84a0c` | 5.2:1 (AA) | Title-page bar, chapter label and its rule, h2/h3 section numbers, contents chapter numbers, footnote reference numbers |
| `--orange-tint` | `#efc8ad` | 1.6:1 (non-text only) | Hairline above chart captions, link underlines |
| `--ink` | `#1c1a19` | 17.3:1 | Body text, headings, link text, caption opening sentence, contents chapter page numbers |
| `--ink-2` | `#45403c` | 10.2:1 | Subtitle, captions, blockquotes, table header text, file names, contents section rows |
| `--ink-3` | `#6b655f` | 5.8:1 (AA) | Footer, contents section numbers and page numbers, h4 numbers, footnote markers and back links, title-page version line |
| `--rule` | `#d6d0ca` | non-text | Standard rules: h2 underline, table header and foot rules, footnote divider, contents chapter rows, title-page author rule, blockquote and code-block left rules |
| `--rule-light` | `#e7e3df` | non-text | Table body row hairlines |
| `--fill-head` | `#f5f2ef` | background | Table header row, code blocks. `--orange` on it is 4.7:1, `--ink-3` 5.2:1 |
| `--fill-stripe` | `#faf8f6` | background | Alternate table body rows |
| `--link` | = `--ink` | | Link text |
| `--link-line` | = `--orange-tint` | | Link underline |

The chart orange in `.claude/review-guide.md` (`#f47230`) is only 2.9:1 on white, too light for text, so the PDF uses the deeper `--orange` for type and rules. The two read as the same family. Greys are warm (slightly red-brown) to sit with the orange.

## Rules

| Token | Weight | Used for |
|---|---|---|
| `--rule-hair` | 0.5pt | Table body rows (`--rule-light`), caption rule (`--orange-tint`), title-page author rule and contents chapter rows (`--rule`) |
| `--rule-std` | 0.75pt | h2 underline, table header bottom and table foot (`--rule`), table header top (`--ink`), footnote divider, blockquote left rule, link underline |
| `--rule-accent` | 2pt | Chapter-label rule (`--orange`), code-block left rule (`--rule`) |
| `--rule-bar` | 4pt | Title-page bar (`--orange`, `--bar-width` 36pt wide) |

No vertical lines in tables, no boxes around text or charts.

## Spacing

`--space-1` 3pt, `--space-2` 6pt, `--space-3` 9pt, `--space-4` 12pt, `--space-5` 18pt, `--space-6` 24pt, `--space-7` 36pt, `--space-8` 54pt (spare). All margins and padding use these.

- Paragraphs and lists: `--space-3` below. List items `--space-1` apart; list indent `--indent-list` 16pt.
- h2: `--space-6` above, `--space-3` below. h3: `--space-5` above, `--space-2` below. h4: `--space-4` above, `--space-1` below. h1: `--space-5` below.
- Captions: `--space-5` above, `--space-2` to the image; `--space-5` below the image.
- Tables: `--space-3` above, `--space-4` below; cells `--space-1` by `--space-2` (dense tables `--space-1` all round).

## Page

- US Letter. Margins `--page-top` 0.8in, `--page-side` 1in, `--page-bottom` 0.85in.
- Footer, every page but the title page: short title, a middle dot and the version at bottom left; the page number at bottom right. Sans, `--size-footer`, `--ink-3`.
- Breaks: chapters, front matter and the contents start on a new page. Headings avoid a break after them. Captions don't split and stay with their image; images don't split. Table rows don't split, and the header row repeats on each page. Paragraphs keep at least 3 lines at the foot or head of a page.
- No element may be wider than the measure. If one is, Chrome shrinks every page of the PDF to fit it, which silently makes all the text smaller. Tables let headers hyphenate and long words wrap, and code wraps, for that reason. After a change, check that body text still spans exactly 72 to 540pt on the page (`pdftotext -bbox`).

## Components

- **Title page** (`section.title-page`): a 9in-tall block centred vertically. An orange bar (`--rule-bar`, `--bar-width`), `--space-6` of space, the title (serif regular `--size-title`), the subtitle (`div.sub`, serif `--size-subtitle`, `--ink-2`, at most `--subtitle-measure` 32em wide), then after `--space-7` a hairline and the author (`div.author`, serif regular `--size-h2`). The version line and the bold date (`div.meta`) follow in sans `--size-caption`, version in `--ink-3`, date in `--ink` semibold.
- **Contents** (`nav.toc`): starts a page, `--space-7` from the top, heading as a chapter title. Entries are serif; their numbers and page numbers are sans medium with tabular figures. Chapter rows (`li.ch`) are serif bold `--size-toc-ch`, with a `--rule-hair` `--rule` line above, the number in `--orange` and the page number in `--ink` semibold. Front matter (the Preface) is a `li.ch` row with no number; its title is indented by `--toc-num` so it lines up with the chapter titles. Section rows (`li.sec`) are `--size-toc-sec` in `--ink-2`, indented so their numbers align with the chapter titles, numbers and page numbers in `--ink-3`. Numbers sit in a `--toc-num` column; page numbers right-aligned in a `--toc-pg` column, no leader dots.
- **Chapter opening** (`section.chapter`): new page, `--space-7` padding above. The label (`div.chapter-label`) is sans `--size-label`, uppercase, tracked, `--orange`, with a `--rule-accent` orange rule above it as wide as the label. Then the h1, serif regular `--size-chapter`. The h1's own number stays hidden (the label carries it).
- **Front matter** (`section.front`, placed after the contents and before Chapter 1; the Preface is the first): new page, no label and no section numbers. Its h1 is the chapter title style. Its top padding is `--space-7` plus `--label-block` (29pt, the height the chapter label, its rule and gap take up), so front-matter titles sit at the same height as chapter titles. Its prose is set a step smaller than chapter text (`--size-front`); footnotes and every other element inside it follow the same components as in chapters.
- **Section headings:** h2 and h3 serif bold, near-black; h4 sans semibold, as a small run-in level that stays distinct from h3. The number (`span.header-section-number`) is always sans semibold with tabular figures, in `--orange` for h2 and h3 and in `--ink-3` for h4. h2 has a `--rule-std` `--rule` underline.
- **Bold key sentences:** Charter Bold at body size, in `--ink`. No extra color or rule, so they read as part of the text.
- **Chart caption** (`p.caption`): `build_pdf.py` gives this class to every paragraph that opens with a bold "**Chart N.**". The caption comes before its chart. Sans `--size-caption`, `--ink-2`, with the bold opening sentence semibold in `--ink`; a `--rule-hair` `--orange-tint` rule above it. Kept whole (`break-inside: avoid`) and with the image paragraph after it (`break-after: avoid` on the caption, `break-before: avoid` on `p:has(> img)`). Images are centred, at most the measure wide and `--img-max-h` 5.6in tall, unframed.
- **Table:** sans `--size-table`, tabular figures, full measure. Header row on `--fill-head`, `--ink-2` semibold, with a `--rule-std` `--ink` rule above and `--rule` below. Body rows separated by `--rule-hair` `--rule-light`, even rows on `--fill-stripe`, a `--rule-std` `--rule` rule under the last row. Text is left-aligned (the HTML carries no column alignment). Tables with 8 or more columns (`table:has(tr > :nth-child(8))`) drop to `--size-table-dense` with tighter cells.
- **Footnotes** (`section.footnotes`): serif `--size-footnote`, `--space-6` above with a `--rule-std` `--rule` divider (pandoc's `<hr>` is hidden in favour of it). Markers sans `--ink-3`; reference numbers in the text in `--orange`; back links in `--ink-3`.
- **Blockquote:** `--ink-2`, indented `--space-4` with a `--rule-std` `--rule` left rule.
- **Code and file names:** mono `--size-code`. Plain-text file names (`span.file`) in `--ink-2`. Code blocks (`pre`) on `--fill-head` with a `--rule-accent` `--rule` left rule, wrapped rather than overflowing, kept whole.
- **Links:** `--ink` text with a `--rule-std` `--orange-tint` underline, offset `--underline-offset`. Contents entries are not underlined.

## Checking a change

Build with `.venv/bin/python scripts/build_pdf.py`, then render and look at: the title page, the contents, the Preface, a chapter opening, a chart and its caption, a wide table (the college-admissions table in the courses chapter has 9 columns), a footnotes page, a code block (courses chapter, "Reproduce") and the claims catalog. Check that the page count hasn't jumped (it was 251 with the 2-page Preface when this system was set) and that nothing is wider than the measure.

## Utilities

- `.nobreak`: keeps a hyphenated word (such as "fact-checking" on the title page) on one line.
- **Appendix** (`section.chapter.appendix`, last in the PDF): the chapter component with the label "Appendix" and no numbers. `build_pdf.py` moves each chapter's file and reproduction sections here, one h2 per chapter ("Chapter N. Title"), their own headings demoted one level.
