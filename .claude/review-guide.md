# Review guide for this repository

Shared reference for the review agents in `.claude/agents/` and the skills in `.claude/skills/`. Every reviewer reads this first.

## Who reads this work

Croton-Harmon parents, residents, trustees and journalists. Most are not statisticians. Many will read only the bold sentences. Some will look for a reason to dismiss the work, so every number has to be right, every claim has to be sourced, and the tone has to stay neutral.

## Ground rules for reviewers

- **Reviewers report. They don't edit.** Return findings and let the person decide what to change. Approved changes to the write-ups are made only by the `report-writer` agent. Never write to a report, sub-report or the catalog, even with Bash.
- **Use the project's pipenv environment.** The default `python3` has no pandas. Use `.venv/bin/python` (or `pipenv run python`) from the repository root, and `.venv/bin/jupyter` for notebooks. Plain `python3` with the `csv` module is fine for quick checks.
- **Keep shell commands simple so they don't need approval.** Avoid shell loops and `$(...)` substitutions. For anything more than one command, put the work in a short Python script (for PDFs, call `pdftotext` from Python with `subprocess`) and run it with `.venv/bin/python`. Scratch scripts go in the session scratchpad under `/private/tmp/claude-503/`.
- **Keep checks separate from the repo.** Write any scratch files, re-run notebooks or downloads outside the repository (use the session scratchpad or a `mktemp -d` folder). Never let a check change tracked files.
- **Don't name teachers.** Leaders (superintendent, principals, assistant superintendents, trustees) may be named, because their roles are public. Teachers appear only as counts or roles ("a PVC math teacher").
- **The preface is free-form.** `reports/preface.md` is the author's own discursive text. It carries no footnotes or citations and isn't held to the sourcing, verification or bold-sentence rules. Don't fact-check it, ask for sources, or flag its wording against the chapters; review it only if the person asks.
- **Separate facts from judgment.** A finding about a wrong number is different from a finding about tone. Say which one each finding is.

## Facts about the data that reviewers need

| Thing | Value |
|---|---|
| Croton-Harmon UFSD district code | `660202030000` |
| New York State | `111111111111` |
| Low-need districts (NYSED Need/Resource group) | `000000000006` |
| PNW BOCES | 18 districts: Croton plus 17 others. "17 other districts" and "18 districts" are both correct, depending on whether Croton is counted |
| Schools | CET = Carrie E. Tompkins, grades K-4 (tested 3-4). PVC = Pierre Van Cortlandt, grades 5-8. CHHS = Croton-Harmon High School |
| Years | "2026" means the 2025-26 school year (spring 2026 tests) unless the text says otherwise |
| Tenure covered | Superintendent Walker, 2022-2026 |

- **Proficient:** Level 3 or 4 on grades 3-8 tests. On Regents exams, 65 or higher. **Mastery:** the top level on Regents exams, a score of about 85 or higher (the report's definition).
- **Percentages are pooled from counts:** a group's figure is the sum of proficient students divided by the sum tested, never an average of percentages.
- **Gap** = Croton minus the comparison group, in percentage points. **Change in the gap** = Croton's change minus the group's change over the same years (difference-in-differences). Positive means Croton gained ground.
- **Small numbers:** about 100-130 students per grade, so one student is about 1 point. A single-grade, single-year change under about 6 points is within chance.
- **Grade 8 math is distorted** by how many 8th graders each district moves to the Algebra I Regents instead of the grade 8 test. Any grade 8 or grades 3-8 math comparison should account for it or say it doesn't.
- **Regents counts are annual:** every test taken that year, including 8th graders and retakes. They are not graduating-class pass rates.
- **Transcripts are AI-generated** (croton.news). Speaker names can be wrong. A quote should be confirmed against the video timestamp when it matters.

## Where things live, and which copies must agree

| What | Source of truth | Copies that must match it |
|---|---|---|
| Claims (who said what, when) | `claims/claims_v3.csv` (numbers in brackets like [31] in the report are its `#` column) | the report, `claims/positive-claims/catalog.md` |
| Verdicts on claims | `trend-adjusted/claims_verdicts.csv` | the report's claims section, `catalog.md` |
| Raw source files | `croton-data/csv/sources.csv` and `trend-adjusted/data/source_checksums.txt` (URLs, sizes, SHA-256); other sources in `sources_other.csv` | every footnote that cites NYSED |
| District slides | `claims/slides/*.pdf` (cet_nov6, pvc_dec4, jan8b = CHHS Jan 8 2026, fall2026) | footnotes citing "deck, p.N" |
| Course catalog | `courses/sources/CHHS-course-catalog-2023-24.pdf` (URL and SHA-256 in `sources_other.csv`, row `CHHS_CATALOG`) | course names, exams, prerequisites and graduation rules in `courses/README.md` |
| Charts | `reports/charts/charts.ipynb` (and `reports/current_state.ipynb` for Chart 1, `f0_current_state.png`; `reports/expected_standing.ipynb` for Charts 21-22, `f16`, `f17`, and Charts 1, 2 and 4 of `spending/spending-report.md`, `f16`-`f18`); each sub-report folder's chart notebook (`initiatives/charts/charts.ipynb` also draws `ap_results.png`, Chart 13 of the report and Chart 1 of `ap/ap-report.md`; Charts 1, 3 and 4 of `algebra/algebra-report.md` are `f4` from `reports/charts/charts.ipynb` and `algebra_pvc_by_year`, `algebra_pvc_by_income` from `initiatives/charts/charts.ipynb`, and its Chart 2 comes from `algebra/charts/charts.ipynb`; Chart 3 of `spending/spending-report.md` comes from `spending/charts/charts.ipynb`; Chart 2 of `disadvantaged/economically-disadvantaged-report.md` comes from `disadvantaged/charts/charts.ipynb`; `wealth/charts/charts.ipynb` draws Charts 1-9 of the wealth write-up; `staffing/charts/charts.ipynb` draws the staffing charts; Charts 1-5 of `high-school/high-school-report.md` are `f5a`, `f5`, `f6`, `f7` and `f8` from `reports/charts/charts.ipynb`; Charts 1-4 of `grades-3-8/grades-3-8-report.md` are `f1`, `f2`, `f3` and `f13` from the same notebook; Chart 1 of `national/README.md` is `f14`, and its Chart 2 is drawn by `national/naep_comparison.ipynb` section 5; `f15` is Chart 24 of the report; `ap/ap_all_subjects.ipynb` draws Chart 14 of the report and Charts 2-5 of `ap/ap-report.md`, `ap/charts/*.png`; `meetings/meeting_language.ipynb` draws Charts 1-4 of `meetings/meeting-language-report.md`, `meetings/charts/*.png`, of which Chart 2, `tiger_vs_test_scores.png`, is Chart 26 of the report; `arts/arts_analysis.ipynb` draws the charts of `arts/arts-report.md`, `arts/charts/*.png`) | `reports/charts/images/*.png`; each folder's chart images |
| NAEP results | `national/naep_states_2013_2024.csv` (from `national/naep_comparison.ipynb`) | `trend-adjusted/data/naep.csv` and `croton-data/csv/naep.csv`, separate pulls that must give the same New York values |
| Numbers no other notebook makes | `reports/number_checks.ipynb`, `reports/current_state.ipynb` (the 2026 snapshot), `reports/expected_standing.ipynb` (What to expect, school spending), `reports/grade8_sensitivity.ipynb` (grade 8 in and out) | the report |
| Atomic facts and claim tags for the project board | `facts/facts.csv`, `facts/claim_tags.csv` (see `facts/README.md`) | the [project board](https://github.com/orgs/croton-on-hudson/projects/3) and its issues, generated by `scripts/sync_board.py` |
| Order of the analysis | the "Notebooks" list in the root `README.md` | each folder's README |
| Summary tables and findings | the report and its notebooks | the tables and results quoted in `national/README.md`, `trend-adjusted/README.md`, `wealth/README.md`, `reappointment/README.md`, `sex/README.md` and `courses/README.md` (Regents takers by exam, PVC Algebra I takers, the Algebra II counts also in the report); the girls-and-boys overview table, which appears in both the report and `sex/girls-and-boys-report.md`; the art and music mention rates by school year, in `arts/arts-report.md` and `meetings/meeting-language-report.md` (both from `meetings/data/arts_terms_by_period.csv` and `academic_groups.csv`); the "Tiger" and test-score figures by half-year and before and after the vote, in the report's board meetings section and `meetings/meeting-language-report.md` (from `meetings/data/ratios_by_half_year.csv` and `meeting_language_summary.csv`) |
| Links into this repo | the file paths | the relative links between write-ups (no GitHub `blob/main` links and no "Part of …" opening lines in any document that goes into the PDF; notebooks and data files are named as plain code text, only in "Where the numbers come from", "Files", "Reproduce" and "How the search was done" sections); update them in any rename |

`meetings/text/` (the board meeting transcripts and captions) is not committed, because the texts may name teachers; `meetings/data/input_manifest.csv` records each file's checksum. Don't flag the folder as missing.

`claims_v1.csv` and `claims_v2.csv` are earlier stages that `claims_list.ipynb` and `claims/scripts/claims_v3.py` build from. They are kept for reproducibility and aren't stale copies.

## House style

These rules come from the existing reports. Where a file already follows a different consistent choice (straight vs curly quotes, for example), match that file rather than these rules.

**Structure**
- Each section opens with one **bold sentence that states the finding**. A reader who reads only bold text should get the whole argument.
- Bullets start with a bold lead phrase, then the evidence.
- Findings first, method later. Method and caveats go in the appendix or in footnotes.
- Headings are sentence case and say what the section finds or asks, not just its topic, when possible.
- The root `README.md` is about the project (what it covers, where to start, how to check a number, how it was made). It links to the report and does not repeat its findings, numbers or term definitions.
- The report stands on its own: every term, abbreviation and comparison group is explained in the report (at first use, and in the glossary in `reports/how-to-read.md`, which follows the main report in the PDF), with no reliance on the README. It still drives readers to the key sub-reports: each section with a matching sub-report links to it.
- The Bottom line and opening sections state findings without chance labels, error margins or small-group caveats; those go in the detailed sections.

**Words**
- Plain language. Define each technical term in parentheses the first time it appears (BOCES, low-need, proficient, mastery, Regents, NAEP, Level 4, cohort).
- Say "points" for percentage-point differences and "%" for rates. Never say "%" for a gap.
- Use the same name for the same thing everywhere: "low-need districts" (not "similar districts" in one place and "peer districts" in another, unless the term is defined), "the state", "PNW BOCES districts".
- Neutral verbs. Let the numbers carry the weight. Flag intensifiers that the numbers don't support ("dramatically", "plummeted", "exacerbating", "sharply" for a small change) and any word that implies motive ("hid", "spun").
- Causal language needs causal evidence. "Fits the timing, but that is not evidence that it caused it" is the model. "Because", "led to", "drove" and "explains" all need support.
- Short sentences. One idea each. Prefer active voice.

**Numbers and dates**
- Digits for all numbers in findings. Round to whole points in prose unless the decimal matters (for example, near-ties).
- Every comparison says what it's compared with and over which years ("from 26 points in 2022 to 15 in 2026").
- Year ranges use a hyphen ("2022-2026"). School years are written "2024-25".
- Dates are written "December 4, 2025" everywhere: prose, tables, footnotes and bylines. Month and year alone: "October 2026". CSV date columns stay ISO (2025-12-04).

**Sources**
- Every factual sentence about data, a claim or an event needs a footnote or link.
- **No notebook, script or file names in the readers' text.** The write-ups are for a general audience. Body text, bold sentences, chart captions, alt text, footnotes, source lines, "Sources" sections and the main report's appendix name public sources in plain words ("NYSED School Report Card data, 2022-2026"), never `.ipynb`, `.py`, `.csv` or other repository files or paths. Document titles are fine (for example "the district's Fall 2026 data report" or "the CET parent handbook"); file names (`fall2026.pdf`) are not. Those names go only in a chapter's technical sections ("Where the numbers come from", "Files", "Reproduce", "How the search was done"), which the PDF build moves to its technical appendix. Every chapter that relies on notebooks has a "Where the numbers come from" section that says which file produces which figure.
- Footnotes follow the pattern `Claim: [speaker, date, venue](video link with timestamp). Data: [source](link), table, years.`
- Video links carry a `&t=` timestamp. Slide citations give a page number.

**Mechanics to catch**
- Broken bold markers (`**text** **more**`), double spaces, stray capitals ("The Board" mid-sentence), unclosed brackets.
- Footnote numbers out of order, or defined but never used, or used but never defined.
- Relative links that don't resolve, and anchors (`#section`) that don't match a heading.

## Chart style

Charts are part of the argument, not decoration. A reader who looks only at the charts and their captions should see the same story as a reader of the bold sentences. `reports/charts/charts.ipynb` sets the palette; charts drawn elsewhere (wealth, initiatives, trend-adjusted) should match it.

**Substance**
- Each chart shows one comparison that the nearby text makes, and its title or caption states the takeaway ("Croton's math lead over the state shrank from 26 to 15 points"), not just the topic.
- Plotted values match the data and the numbers quoted in the text.
- Gaps (Croton minus a comparison group) are shown as gaps when the text is about gaps; levels when it's about levels. Don't make the reader subtract two lines.
- Test changes (2018, 2023) are marked with dashed vertical lines, and lines are not joined across them or across 2020-21 (no tests). Regents results with fewer than 20 takers are hidden.
- Axes: y-axes start at a value that doesn't exaggerate small changes. If a percentage axis doesn't start at 0, the chart is a line chart and the range is stated. Small multiples that are compared share a y-axis.

**Look**
- Consistent colors everywhere: Croton-Harmon orange `#f47230`, New York State near-black `#191919`, low-need districts green `#00b894`, other PNW BOCES districts purple `#6a4ce2` (dashed for the nearby low-need districts in the AP and arts charts), CET blue `#257de0`, PVC pink `#ee7fac`. Croton is the emphasized series; comparison groups are lighter or thinner.
- Each series is told apart by more than color (marker or line style), so it reads in grayscale and for color-blind readers.
- Text is legible at the width the image is shown: about 9 pt or larger at display size for legends and tick labels. Prefer direct labels at line ends over a legend when there are 4 or fewer series. A legend never covers data, and dashed or dotted styles are visible in it.
- Minimal ink: light or no gridlines, no chart borders or 3-D, no more than one decimal on labels, plain-language axis labels with units ("% proficient", "points above the state").
- Images render on GitHub's light and dark themes (a white background, not transparent), and at the page width without horizontal scrolling.

**Integration with the document**
- A chart sits right after the paragraph that makes its point, with an image link that has descriptive alt text and a one-line caption or lead-in that states the source and years.
- Chart titles, series names and terms match the report's terms (for example "low-need districts", "PNW BOCES districts").
- Every committed image is embedded somewhere or listed in a README; every embedded image is drawn by a notebook named in its folder README.

## How every reviewer reports findings

Use this format so `/review-all` can merge the results:

```
### <Severity>: <one-line summary>
- **Where:** path/to/file.md:LINE (or notebook cell N)
- **Text:** "exact quote, short"
- **Problem:** what is wrong, in one or two sentences
- **Evidence:** the file, row, cell, page or URL that shows it, with the value found
- **Suggested fix:** concrete replacement text or action
- **Kind:** fact | analysis | style | structure
```

Severities:
- **Must fix:** a wrong number, a wrong or missing source, a claim the data don't support, a broken analysis step, a broken link on a main path, or anything that could mislead a reader.
- **Should fix:** inconsistency between copies, unclear wording a reader would likely misread, a missing caveat, a hard-to-follow structure.
- **Consider:** polish and preference.

End every review with a short summary: what was checked, what was not checked and why, and counts by severity.
