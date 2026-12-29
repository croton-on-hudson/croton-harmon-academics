# Croton-Harmon academic performance: what public data show

This repository looks at how Croton-Harmon UFSD students performed academically from 2022 to 2026, the years of Superintendent Walker's tenure, using only public data, mainly from NYSED, NAEP, College Board and the Census. It covers state tests in grades 3-8, Regents exams, AP results and graduation, broken down by school and grade and compared with New York State, low-need districts and the other districts in the Putnam/Northern Westchester BOCES region.

As one part of that, it checks the claims made in the superintendent's reports to the Board of Education against the same data. It compares Croton's change with other districts' change over the same years; the report's [How to read this report](reports/how-to-read.md#how-to-read-this-report) section explains the method, and its [Glossary](reports/how-to-read.md#glossary) defines the terms.

## Start here

**[Download the full report (PDF).](pdf/croton-harmon-academic-performance.pdf)** Croton-Harmon's academic performance from 2022 to 2026, what public data show and how the superintendent's reports compare, with charts. The PDF holds the main report and every chapter below in one document. Its Bottom line summarizes the findings.

If you prefer the source documents, [read the main report](reports/academic-performance-report.md) and its [Bottom line](reports/academic-performance-report.md#bottom-line) online, and follow the links below to each chapter.

Also:

- [Positive claims made to the board](claims/positive-claims/catalog.md): every positive claim about scores that the superintendent and other administrators made to the board, each checked against public data, rated and corrected where needed, and what the district itself acknowledged.
- [District initiatives, 2022-2026](initiatives/initiatives-report.md): what the district did to raise performance, and whether results changed.
- [The Vision Map](vision-map/vision-map-report.md): the district's strategic plan, what it sets out, how the district uses it, the results credited to it, the 2024 Tri-State review and what followed, and how it compares with neighboring districts' plans.
- [Preface](reports/preface.md): how the study was made, why it depends on public data, and why that data is becoming harder to come by.
- [Rising wealth and scores](wealth/wealth-effect-report.md): how rising local wealth relates to scores.
- [Girls and boys](sex/girls-and-boys-report.md): how girls and boys did against the same sex in low-need districts, by grade, school, subject and class. 
- [Economically disadvantaged students](disadvantaged/economically-disadvantaged-report.md): how economically disadvantaged students did against the same group in low-need districts, by grade, school and exam.
- [Staffing changes](staffing/staffing-report.md): whether hirings, departures or other staffing changes explain the change in math results.
- [Grades 3-8](grades-3-8/grades-3-8-report.md): state test results in reading and math by school and grade, against the state and low-need districts, before and after the pandemic, and top (Level 4) scores.
- [National comparison](national/README.md): New York against the nation on NAEP, NAEP against the state tests, and a rough national position for Croton.
- [Algebra I](algebra/algebra-report.md): how grade 8 Algebra I testing affects math comparisons with other districts, two ways of correcting for it, and Algebra for All's first year, by group.
- [High school results](high-school/high-school-report.md): Regents pass and mastery rates exam by exam against low-need districts, Global History, science, graduation, Advanced Designation and Regents exam changes.
- [AP results](ap/ap-report.md): AP scores against low-need districts and the worldwide average, the 2025 scoring change and 2026 results, subject by subject, AP math against nearby districts, and results by economic status and sex.
- [School spending](spending/spending-report.md): spending per pupil and tax burden against low-need districts, where the money goes, what the debt pays for, administration against districts of a similar size and by office, and whether spending is linked to results.
- [How students move through their courses](courses/README.md): Regents, local and AP courses at Croton, the usual order, what changed from 2025-26, and three example students. It also compares Croton's school profile with the current public profiles of 10 of the 12 other low-need PNW BOCES high schools (the other 2 have no current public profile), and asks whether a college can pick out Croton's strongest students from it.
- [What Croton-Harmon's Board of Education talked about](meetings/meeting-language-report.md): how often board meetings from 2022 to 2026 mentioned test scores, "Tiger", academic subjects, wellbeing and other themes, around the 2025 reappointment and later board changes, and what the superintendent's yearly reviews say.
- [Art and music](arts/arts-report.md): AP art results, arts teaching posts, arts courses and enrollment against nearby low-need districts, and art and music in board meetings.
- [2025 reappointment](reappointment/README.md): what trustees praised when they extended the superintendent's contract, and whether results came up.
- [Claims list](claims/claims_v3.csv): all 84 claims, with quotes, video links and slide sources. [Verdicts](trend-adjusted/claims_verdicts.csv) for each are in a separate table.
- [Facts and claims board](https://github.com/orgs/croton-on-hudson/projects/3): every key data point and every district claim as one issue, filterable by school, test, grade, comparison, verdict and check status. It is generated from the CSVs in [`facts/`](facts/README.md).

This repository is the source of truth for the report and every write-up.

## Check a number

1. Find the fact on the [board](https://github.com/orgs/croton-on-hudson/projects/3) or in [`facts/facts.csv`](facts/facts.csv). The report's appendix table, [Where each finding comes from](reports/academic-performance-report.md#where-each-finding-comes-from), lists the facts behind each Bottom-line finding. Its [Where the numbers come from](reports/academic-performance-report.md#where-the-numbers-come-from) section names the notebook that computes each figure; every chapter has one (in the PDF they are gathered in the technical appendix).
2. Its `computed_in` column names the notebook that computes it, and `source` names the public file.
3. The NYSED report card, graduation and AP files are listed with their download URLs and SHA-256 checksums in [`croton-data/csv/sources.csv`](croton-data/csv/sources.csv). The other NYSED files (the 2018-19 grades 3-8 research file, enrollment, staff and fiscal data) and all other sources (NAEP, Census, IRS, HMDA, College Board, district slides and meetings) are listed in [`sources_other.csv`](sources_other.csv), with the notebook that uses each.

## Folders

| Folder            | What it holds                                                                                                                                                                                           |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `reports/`        | The report (`academic-performance-report.md`), the preface (`preface.md`), `charts/`, which draws the charts, `current_state.ipynb` (the 2026 snapshot), `expected_standing.ipynb` (what to expect and school spending), `grade8_sensitivity.ipynb` (grade 8 in and out) and `number_checks.ipynb`, which reproduces figures no other notebook covers |
| `claims/`         | The claims list, the slide decks, and `positive-claims/` (the catalog and its checks)                                                                                                                   |
| `croton-data/`    | Croton-Harmon NYSED data, 2016-2026, as a workbook, CSVs and a notebook; `debt_docs/` holds the district's financial statements used for its debt                                                     |
| `trend-adjusted/` | The main analysis: the tidy NYSED tables, Croton against the state, low-need districts and the PNW BOCES districts year by year, the claim verdicts, the Algebra I adjustment, results for economically disadvantaged and other students (Algebra I, Regents, graduation and AP, plus the longer grades 3-8 view; the report's grades 3-8 income figures come from `wealth/wealth_timing.ipynb`) and `algebra2-question/` (how many 8th graders take Algebra I, and why almost no one earns Advanced Designation) |
| `sex/`            | Girls' and boys' results on state tests, Regents, graduation and AP against the same sex in low-need districts, with a written report (`girls-and-boys-report.md`)                                     |
| `initiatives/`    | The district's academic initiatives since 2022 and what changed after each, with the data and scripts behind it                                                                                         |
| `vision-map/`     | The district's strategic plan (the Vision Map): what it sets out, how it is used, the results credited to it, how it was drafted in 2022-2023, the 2024 Tri-State review, and neighbors' plans, with a written report (`vision-map-report.md`) |
| `national/`       | NAEP comparison of New York with other states and a rough national position for Croton, with a written report (`README.md`) |
| `wealth/`         | How district income and wealth changed, and the test-score change that would be expected from it, with a written report (`wealth-effect-report.md`)                |
| `staffing/`       | Whether hirings, departures or other staffing changes could explain the change in math results, with a written report (`staffing-report.md`)                                                                      |
| `grades-3-8/`     | Grades 3-8 state test results, with a written report (`grades-3-8-report.md`); the figures come from the notebooks it lists |
| `high-school/`    | High school Regents, graduation and Advanced Designation results, with a written report (`high-school-report.md`); the figures come from the notebooks it lists |
| `algebra/`       | Algebra I and Algebra for All, with a written report (`algebra-report.md`); the figures come from `trend-adjusted/algebra-attempt/`, `trend-adjusted/algebra2-question/` and the notebooks it lists |
| `disadvantaged/`  | Results for economically disadvantaged students, with a written report (`economically-disadvantaged-report.md`); the figures come from the notebooks it lists |
| `ap/`             | AP results, with a written report (`ap-report.md`) and `ap_all_subjects.ipynb`, every AP subject against low-need districts; other figures come from the notebooks it lists |
| `spending/`       | School spending against low-need districts, with a written report (`spending-report.md`); the analysis is in `reports/expected_standing.ipynb` and `spending/spending_sources.ipynb` |
| `courses/`        | A guide to Croton's course sequences (Regents, local and AP courses, before and after the changes from 2025-26), the 2023-24 high school course catalog, which Regents exams Croton students sat, and the school profiles of Croton and the other low-need PNW BOCES high schools (`school_profiles.csv`, `school_profiles.ipynb`) |
| `meetings/`       | How often board meetings used words about test scores, "Tiger", subjects and other themes, 2022-2026, with a written report (`meeting-language-report.md`); the meeting texts themselves are not committed |
| `arts/`           | Arts results, staffing, courses and enrollment, with a written report (`arts-report.md`) |
| `reappointment/`  | What each board member praised when extending the superintendent's contract on June 12, 2025, whether academic results came up, and how trustees asked for a yearly performance report that had stopped |
| `facts/`          | Every key fact and the tags for every claim, as CSVs that generate the [project board](https://github.com/orgs/croton-on-hudson/projects/3) (`scripts/sync_board.py`)                                   |
| `scripts/`, `.github/` | The script and GitHub Action that build the project board from `facts/`; `stamp_version.py` and its Action, which stamp the report's version; `build_pdf.py`, which builds the whole study as one PDF, `pdf/croton-harmon-academic-performance.pdf`, which is committed and rebuilt whenever a write-up changes (`build_pdf.py --check` and the pre-push hook in `.githooks/` refuse a push with an out-of-date PDF; styled by `pdf-style.css`, following `pdf-design-system.md`) |
| `site/`           | The report as a website, one page per chapter, built with [Hugo](https://gohugo.io) from the write-ups in place and deployed to crotonschools.org/academics by `.github/workflows/deploy-site.yml`; to preview it, `brew install hugo`, then `hugo server --source site` (see [`site/README.md`](site/README.md)) |
| `.claude/`        | Instructions for the AI review and writing agents, and the shared review guide |

Each folder has its own README with sources and steps to reproduce its results ([`reports/`](reports/README.md) covers the main report, its charts and its number checks).

## Notebooks

Everything is reproducible from public downloads. Set up the Python environment once with [pipenv](https://pipenv.pypa.io): `pipenv sync` installs the exact versions in `Pipfile.lock`. Then `pipenv run jupyter lab`, or `pipenv run jupyter nbconvert --to notebook --execute --inplace <notebook>`. The NYSED databases also need [mdbtools](https://github.com/mdbtools/mdbtools) (`brew install mdbtools`). Charts use matplotlib's bundled DejaVu Sans font, so re-runs give the same images on any machine. Notebooks that download (croton-data, `wealth/build_wealth_data.ipynb`, `wealth/movers.ipynb`, `wealth/ses_change.ipynb`, `staffing/staffing_checks.ipynb`, `reports/expected_standing.ipynb` and `spending/spending_sources.ipynb`, several GB) keep what they fetch in a local cache and reuse it; the `initiatives/` scripts download with `download_nysed.sh`; `reports/charts/charts.ipynb` rebuilds its Advanced Designation rows only from NYSED graduation databases exported by hand into `reports/charts/grad_files/`; `national/naep_comparison.ipynb` calls the NAEP API only when `DOWNLOAD = True`.

Run the notebooks in this order (each one documents its inputs, outputs and sources):

1. [`croton-data/croton_harmon_academic_data.ipynb`](croton-data/croton_harmon_academic_data.ipynb): downloads NYSED data (about 4 GB) and builds the Croton data workbook and CSVs in `croton-data/`.
2. [`trend-adjusted/build_data.ipynb`](trend-adjusted/build_data.ipynb): builds the tidy NYSED tables for Croton, the state and the PNW BOCES districts, and the NAEP table. The region table, the grades 3-8 science tables and steps 7, 18-22 and 24 need the full statewide extracts, made only when `RUN_DOWNLOAD = True` (about 2 GB).
3. The [`initiatives/`](initiatives/README.md) scripts (`download_nysed.sh`, then the steps its README lists): build the district panel `initiatives/data/district_grades_2022_2026.csv.gz`, which steps 16, 22, 24 and 25 read.
4. [`claims/claims_list.ipynb`](claims/claims_list.ipynb): searches the meeting transcripts and builds the claims list.
5. [`trend-adjusted/analysis.ipynb`](trend-adjusted/analysis.ipynb): the main trend-adjusted analysis. The claim verdicts in `claims_verdicts.csv` were then written by hand from its results.
6. [`trend-adjusted/algebra-attempt/analysis_algebra.ipynb`](trend-adjusted/algebra-attempt/analysis_algebra.ipynb): the Algebra I adjustment.
7. [`trend-adjusted/algebra2-question/grade8_algebra1_share.ipynb`](trend-adjusted/algebra2-question/grade8_algebra1_share.ipynb): how many 8th graders take Algebra I in each PNW BOCES district (needs the full extracts from step 2).
8. [`claims/positive-claims/positive_claims_checks.ipynb`](claims/positive-claims/positive_claims_checks.ipynb): AP, Regents rank and cohort checks.
9. [`national/naep_comparison.ipynb`](national/naep_comparison.ipynb): New York vs the nation on NAEP.
10. [`wealth/build_wealth_data.ipynb`](wealth/build_wealth_data.ipynb): builds the income and test-score tables for New York districts.
11. [`wealth/ses_change.ipynb`](wealth/ses_change.ipynb): a broader socioeconomic measure like Reardon's (Census family income, education, child poverty, unemployment, SNAP and single-mother families, plus NYSED's economically disadvantaged share and state taxable income per pupil), and the score change it predicts against low-need districts (needs step 10, the region table from step 2 and the croton-data cache from step 1). It downloads the Census summary-file tables it needs into `wealth/cache/`, which git ignores.
12. [`wealth/wealth_analysis.ipynb`](wealth/wealth_analysis.ipynb): expected effect of rising income on test scores.
13. [`wealth/census_vs_tax_gap.ipynb`](wealth/census_vs_tax_gap.ipynb): why Census and state tax records disagree about Croton's income growth.
14. [`wealth/wealth_timing.ipynb`](wealth/wealth_timing.ipynb): when income rose, whether score gains arrive years later, which students lost ground, and how closely disadvantage tracks scores.
15. [`wealth/movers.ipynb`](wealth/movers.ipynb): whether richer families moving in explains the income growth.
16. [`reports/number_checks.ipynb`](reports/number_checks.ipynb): top scores (Level 4), the English Regents near-ties, the rough national comparison, the gaps before and after COVID, and Croton's yearly gaps with the state and low-need districts. It reads the district panel from step 3.
17. [`staffing/staffing_checks.ipynb`](staffing/staffing_checks.ipynb): teacher turnover, experience and class sizes against low-need districts, and when math fell. The hire and departure counts were made by hand from board votes, so they are the one part that can't be re-run.
18. [`trend-adjusted/algebra-attempt/algebra1_by_income.ipynb`](trend-adjusted/algebra-attempt/algebra1_by_income.ipynb): Algebra I results for economically disadvantaged and other students against the same groups in low-need districts, and PVC's disadvantaged 8th graders under Algebra for All (needs the full extracts from step 2 and the committed low-need list in `initiatives/data/`).
19. [`trend-adjusted/high_school_by_income.ipynb`](trend-adjusted/high_school_by_income.ipynb): Regents, graduation, Advanced Designation and AP results for economically disadvantaged and other students against the same groups in low-need districts (needs the full extracts from step 2, the croton-data cache from step 1 and the committed low-need list in `initiatives/data/`). Also [`trend-adjusted/global_history_mastery.ipynb`](trend-adjusted/global_history_mastery.ipynb): Croton's Global History mastery against every low-need district, 2022-2026 (same inputs).
20. [`sex/grades38_by_sex.ipynb`](sex/grades38_by_sex.ipynb) and [`sex/high_school_by_sex.ipynb`](sex/high_school_by_sex.ipynb): grades 3-8 tests, cohorts, Regents, graduation and AP for girls and boys against the same sex in low-need districts (needs the full extracts from step 2, including the grades 3-8 science tables, the croton-data cache from step 1 and the committed low-need list in `initiatives/data/`).
21. [`trend-adjusted/grades38_by_income.ipynb`](trend-adjusted/grades38_by_income.ipynb): grades 3-8 reading, math and science for economically disadvantaged and other students against the same groups in low-need districts, built the same way as step 20: change ranks, pooled levels, the longer view from 2016, cohorts and who sits the tests (same inputs as step 20). The report's 2022-2026 grades 3-8 income figures come from `wealth/wealth_timing.ipynb` (step 14); this notebook rebuilds withheld counts within bounds and uses a slightly different district set, so its figures differ by up to about 0.7 points and in rank counts.
22. [`reports/current_state.ipynb`](reports/current_state.ipynb): where Croton stands in the latest year, by school, against the state, low-need and PNW BOCES districts, with ranks and the 2023-2026 pooled check; draws Chart 1 (needs the panel from step 3, the full extracts from step 2 and the croton-data cache from step 1).
23. [`reports/expected_standing.ipynb`](reports/expected_standing.ipynb): where Croton would be expected to stand among low-need districts given its families' income and education, and the school spending section with Charts 22-23 and the spending sub-report's Charts 1, 2 and 4 (reads wealth outputs from steps 10-14, class sizes from step 17 and the croton-data cache from step 1; downloads NYSED's fiscal profiles masterfile, Property Tax Report Card files, administrative compensation files and the state comptroller's school district financial data).
   Also [`spending/spending_sources.ipynb`](spending/spending_sources.ipynb): where Croton's lower spending per pupil comes from, against the low-need districts in its own BOCES: spending by category, students per teacher, and what teachers are paid by NYSED's Personnel Master File, including full-time equivalents and pay for the same degree and experience (needs the fiscal profiles masterfile and the comptroller's file from step 23; downloads NYSED Student and Educator databases, report card databases and Personnel Master File runs; `mdbtools`).
24. [`reports/grade8_sensitivity.ipynb`](reports/grade8_sensitivity.ipynb): each math figure in the Bottom line and snapshot with and without grade 8 (reads outputs of steps 3, 14 and 22).
25. [`reports/charts/charts.ipynb`](reports/charts/charts.ipynb): draws most of the report's charts (reads the panel from step 3 and the income-group gaps from step 21).
26. [`courses/regents_takers_by_exam.ipynb`](courses/regents_takers_by_exam.ipynb): which Regents exams Croton students sat, and in which school, 2018-2026, with Westchester County public schools for scale (reads `croton-data/csv/regents_annual.csv` from step 1). Also [`courses/course_sequences.ipynb`](courses/course_sequences.ipynb): draws the course guide's two sequence diagrams (needs no other step).
27. [`courses/school_profiles.ipynb`](courses/school_profiles.ipynb): the counts, SAT totals and gaps in the course guide's two school-profile comparisons, from Croton's profile and those of the 10 other low-need PNW BOCES high schools (reads `courses/school_profiles.csv`, typed in by hand from the profiles; needs no other step). Also [`courses/ap_by_subject.ipynb`](courses/ap_by_subject.ipynb): AP results by subject for Croton and the other low-need PNW BOCES districts, 2022-2025, from NYSED's AP databases, with the district report and peer profiles as checks (needs the NYSED cache from step 1, `mdbtools` and `poppler`).
28. [`meetings/meeting_language.ipynb`](meetings/meeting_language.ipynb): how often board meetings, 2022-2026, used words about test scores, "Tiger", academic subjects, wellbeing, school spirit, strategy and budgets, per 10,000 words, with checks of each search's accuracy and of agreement between transcript sources. It reads meeting texts in `meetings/text/`, which are not committed because speakers may name teachers; `meetings/scripts/transcribe_whisper.py` remakes the Whisper transcripts from the district's videos and `meetings/scripts/download_captions.py` the YouTube captions, and `meetings/data/input_manifest.csv` lists every text's checksum. It also downloads croton.news transcripts with the code in `vision-map/scripts/count_mentions.py` into `vision-map/cache/` (not committed), and checks that it reproduces `reappointment/count_mentions.csv`.
   Also [`vision-map/drafting_period.ipynb`](vision-map/drafting_period.ipynb): what was said at board meetings in 2022-2023, while the Vision Map was drafted, about its measures, benchmarks, action plans and accountability (reads the meeting texts, which are not committed, and `meetings/data/meeting_language.csv` from step 28).
29. [`arts/arts_analysis.ipynb`](arts/arts_analysis.ipynb): AP art results and participation against low-need districts, arts teaching posts from the Personnel Master File, arts course offerings, arts enrollment from the Arts Education Data Project, and art and music words in board meetings (needs the NYSED cache from step 1, `mdbtools` and `poppler`, the PMF workbooks from step 23, and outputs of steps 8, 27 and 28).
30. [`ap/ap_all_subjects.ipynb`](ap/ap_all_subjects.ipynb): every AP subject against low-need districts and the other low-need PNW BOCES districts, 2022-2025, with Croton's 2026 results from the district's report, participation, subject groups and the 2025 scoring change (needs the NYSED cache from step 1, `mdbtools`, and outputs of steps 1, 8, 27 and 29).
31. The sub-reports' charts, each from committed data in seconds: [`initiatives/charts/charts.ipynb`](initiatives/charts/charts.ipynb), [`sex/charts/charts.ipynb`](sex/charts/charts.ipynb), [`staffing/charts/charts.ipynb`](staffing/charts/charts.ipynb), [`wealth/charts/charts.ipynb`](wealth/charts/charts.ipynb), [`spending/charts/charts.ipynb`](spending/charts/charts.ipynb), [`disadvantaged/charts/charts.ipynb`](disadvantaged/charts/charts.ipynb) (reads outputs of steps 19, 21 and 22), [`algebra/charts/charts.ipynb`](algebra/charts/charts.ipynb) and [`reappointment/charts.ipynb`](reappointment/charts.ipynb) (reads wealth outputs from step 14). Step 9 draws the NAEP chart in `national/charts/images/`.

After step 4, `python3 claims/scripts/claims_v3.py` turns `claims_v2.csv` into the current list, `claims_v3.csv`.

Tested with Python 3.13, pandas 3.1, statsmodels 0.15, matplotlib 3.11 and mdbtools 1.0. `Pipfile.lock` pins the current versions.

## Sources

- [NYSED School Report Card data](https://data.nysed.gov/downloads.php): grades 3-8 tests, Regents exams, graduation and other outcomes, 2016-2026
- [NYSED 2018-19 grades 3-8 researcher file](https://data.nysed.gov/files/assessment/18-19/3-8-2018-19.zip)
- [NAEP Data Service](https://www.nationsreportcard.gov/DataService/GetAdhocData.aspx), the Nation's Report Card
- [College Board AP score distributions](https://apstudents.collegeboard.org/about-ap-scores/score-distributions) and the [2025 scoring change](https://allaccess.collegeboard.org/2025-ap-exams-scoring-standards-and-security-new-digital-era)
- [Stanford Education Data Archive (SEDA)](https://edopportunity.org/trends/data/downloads/)
- [Census American Community Survey](https://www2.census.gov/programs-surveys/acs/summary_file/), [NYSED fiscal profiles](https://www.nysed.gov/fiscal-analysis-research/school-district-fiscal-profiles) and [state aid data](https://www.nysed.gov/fiscal-analysis-research/state-aid-data-files), and [IRS zip code income data](https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi), for district income, wealth and spending
- [NYSED Property Tax Report Card data](https://www.p12.nysed.gov/mgtserv/propertytax/), for tax levies against the tax cap, and the district's audited financial statements and 2025 note official statement, for its debt (copies in [`croton-data/debt_docs/`](croton-data/debt_docs/README.md))
- District slide decks, from the [district data page](https://www.chufsd.org/about-our-district/district-data): [CET, November 6, 2025](https://resources.finalsite.net/images/v1768418291/chufsdorg/ugj17zszsmhayq4vdgpl/SuperintendentsReport-CETDataPresentationNovember6th2025.pdf), [PVC, December 4, 2025](https://resources.finalsite.net/images/v1768418291/chufsdorg/yhxbb1fqmbrnninoay9g/SuperintendentsReport-PVCDataPresentationDecember4th2025.pdf), [CHHS, January 8, 2026](https://resources.finalsite.net/images/v1770059307/chufsdorg/qv7yy6srkklwmydl4a5d/SuperintendentReport-January8th2026.pdf), [Fall 2026 data report](https://resources.finalsite.net/images/v1793037278/chufsdorg/bmql97skcorxt8q2dhfv/CHUFSDDataReport-Fall2026_v10262026.pdf)
- [NYSED Personnel Master File](https://www.nysed.gov/information-reporting-services/personnel-master-file-pmf) (teacher pay and full-time equivalents), the [State Comptroller's school district financial data](https://wwe1.osc.state.ny.us/localgov/findata/financial-data-for-local-governments.cfm), [NYSED administrative compensation data](https://www.p12.nysed.gov/mgtserv/admincomp/) and teachers' contracts on [SeeThroughNY](https://www.seethroughny.net/), for spending and pay
- [NYSED Student and Educator databases](https://data.nysed.gov/downloads.php), for staffing; [HMDA mortgage data](https://ffiec.cfpb.gov/data-browser/) and [IRS migration data](https://www.irs.gov/statistics/soi-tax-stats-migration-data), for new residents
- Board agendas, minutes and personnel votes on [BoardDocs](https://go.boarddocs.com/ny/chufsd/Board.nsf/Public)
- [Board meeting videos](https://www.youtube.com/@streamchs1645/streams) and their [croton.news transcripts](https://croton.news) (AI-generated; speaker names can be wrong)
- The superintendent's yearly review summaries and goals, posted by the district ([review summaries](https://www.chufsd.org/about-our-district/office-of-the-superintendent/superintendent-review-foil-summary); all listed in [`sources_other.csv`](sources_other.csv))
- The [Arts Education Data Project](https://artseddata.org/new-york/) (NYSED arts course enrollment by school, read from its dashboard)
- For the course guide: Croton's and the other low-need PNW BOCES districts' school profiles, the 2023-24 high school course catalog, NACAC and Common App guidance on school profiles, and colleges' Common Data Sets and published admission and credit policies (listed in [`sources_other.csv`](sources_other.csv))

## Credits

This project would not have been possible without the people and organizations who make this information public:

- **[croton.news](https://croton.news)**, for publishing searchable, timestamped transcripts of the Croton-Harmon Board of Education meetings. Most of the spoken claims in this report were found and quoted from those transcripts.
- **The Croton-Harmon Union Free School District**, for posting its data presentations and slide decks on its [website](https://www.chufsd.org/about-our-district/district-data) and streaming board meetings on [YouTube](https://www.youtube.com/@streamchs1645/streams).
- **The [New York State Education Department](https://data.nysed.gov)**, for its school report card and assessment databases.
- **The [National Center for Education Statistics](https://nces.ed.gov/nationsreportcard/)**, for the NAEP data and significance tests.
- **[College Board](https://apstudents.collegeboard.org/about-ap-scores/score-distributions)**, for its published AP score distributions.
- **The [Stanford Education Data Archive](https://edopportunity.org)** (Educational Opportunity Project), for its national district-level data.

Credit for the data and transcripts goes to these sources. Any errors in how they were used here are this project's own.

## How this was made

The analysis and the report were produced with the help of AI: Anthropic's Claude, working under the direction of a person who set the questions, reviewed the findings and asked for each check and correction.

The AI did not invent the methods. It used standard data analysis techniques and tools:

- **Data:** only public sources, listed above, downloaded from the original publishers, including NYSED, NCES/NAEP, College Board, SEDA, the Census, the IRS, HMDA, croton.news and the district's own slides, meetings and school profiles.
- **Tools:** Python, pandas, statsmodels and matplotlib in Jupyter notebooks, mdbtools to read NYSED's Access databases, and OpenAI's Whisper speech recognition (run locally) to transcribe board meeting videos.
- **Methods:** comparing Croton's levels and changes with New York State, low-need districts and the other PNW BOCES districts over the same years, and with the same groups of students (economically disadvantaged, girls, boys) in low-need districts. NAEP comparisons use the significance tests published by NCES.
- **Checking:** each number in the report was checked against the raw data files or the district's slides, and every notebook and script can be re-run from the public downloads to reproduce the tables and charts.

### How much the person directed the work

As of December 28, 2026, 10:33 PM New York time, the person had sent about 851 messages over about 185 hours: about 220 probing questions, 509 instructions on scope, methods, content and presentation, and 45 corrections of the AI's work. The full count, with what each question and instruction was about, is in [AI-USAGE.md](AI-USAGE.md).

AI can make mistakes. Because every step is in the notebooks and scripts, anyone can re-run the work and check it. If you find an error, please open an issue.
