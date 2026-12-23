# Croton-Harmon academic performance: public data and the superintendent's report claims

This repository looks at how Croton-Harmon UFSD students have performed academically under Superintendent Walker (2022-2026), using only public data, mainly from NYSED, NAEP, College Board and the Census. It covers state tests in grades 3-8, Regents exams, AP results and graduation, broken down by school and grade and compared with New York State, low-need districts and the other districts in the Putnam/Northern Westchester BOCES region.

As one part of that, it checks the claims made in the superintendent's reports to the Board of Education against the same data. Claims made relative to the state or nation are tested with difference-in-differences: Croton's change minus the comparison group's change over the same years.

## What it found

- **Reading has held steady against the state.** Croton stayed about 19-23 points above the state average in grades 3-8 every year from 2022 to 2026.
- **Math has lost ground.** Croton's grades 3-8 math lead over the state shrank from 26 points in 2022 to 15 in 2026, and it went from slightly ahead of low-need districts to about 4 points behind.
- **The elementary school gained.** At CET, grades 3-4 gained about 9 points on the state in reading and 10 in math from 2023 to 2026.
- **Regents pass rates fell in Algebra I, Geometry and Chemistry, and a smaller share of test-takers reached the top (mastery) level in English, Algebra I and Geometry.** Low-need districts mostly held steady or rose. In Algebra I, the drop is partly because nearly every 8th grader now takes the exam.
- **Economically disadvantaged students fell behind in middle school and in Algebra I, and trailed in science.** Against the same group in low-need districts, they went from about level to 33 points behind in grades 5-7 math from 2022 to 2026, and from 4 to 19 points behind in grades 5-8 reading, while closing most of their gap in grades 3-4. The groups are small (20-66 students), so each gap is uncertain.
- **Girls and boys mostly lost ground together.** Against the same sex in low-need districts, both trailed in Chemistry and Algebra I in 2026 and lost ground in grades 3-7 math. Boys' grades 5-7 math loss was larger than in all but 3 of 107 other low-need districts, though not reliably larger than girls'.
- **The numbers on the district's slides are generally accurate, but 17 claims made to the board were misleading or false.** The most serious present a statewide rise as the district's own gain.
- **Rising local wealth makes the math decline look worse, not better.** Wealth should have lifted math by about 0.3 to 1.5 points against low-need districts since 2022; instead Croton fell about 6.

The [Bottom line](reports/academic-performance-report.md#bottom-line) of the report has the details and sources.

## Terms

- **Low-need districts:** New York's group of districts with low poverty and high resources, the main comparison group.
- **PNW BOCES districts:** the 18 districts in the Putnam/Northern Westchester BOCES (Board of Cooperative Educational Services), a regional cooperative that includes Croton-Harmon.
- **NYSED:** the New York State Education Department, which publishes the state test, Regents and graduation data used here.
- **NAEP:** the National Assessment of Educational Progress, the one test given the same way in every state.
- **Proficient:** Level 3 or 4 on the grades 3-8 state tests. **Level 4** is the top level.
- **Regents:** New York's high school subject exams. Passing means a score of 65 or more; **mastery** is the top level.
- **Gap:** Croton's percentage minus the comparison group's, in points. **Change in gap** (difference-in-differences) is how much that gap moved over the years compared.
- **Economically disadvantaged** (also "poorer"): the state's label for students from low-income families, based on their families' enrollment in aid programs.
- **CET, PVC, CHHS:** Carrie E. Tompkins Elementary (grades K-4), Pierre Van Cortlandt Middle School (grades 5-8) and Croton-Harmon High School.
- **Cohort:** the same class of students followed from year to year.

More definitions are in the report's [How to read this report](reports/academic-performance-report.md#how-to-read-this-report).

## Start here

**[Read the report.](reports/academic-performance-report.md)** Croton-Harmon's academic performance under Superintendent Walker, what public data show and how the superintendent's reports compare, with charts.

Also:

- [Positive claims catalog](claims/positive-claims/catalog.md): every positive claim made to the board about scores, each with a verdict, and what the district itself acknowledged.
- [District initiatives, 2022-2026](initiatives/initiatives-report.md): what the district did to raise performance, and whether results changed.
- [Rising wealth and scores](wealth/wealth-effect-report.md): why rising local wealth didn't lift scores. An [earlier estimate](wealth/wealth-estimate-report.md) covers how much wealth grew and the gain to expect.
- [Girls and boys](sex/girls-and-boys-report.md): how girls and boys did against the same sex in low-need districts, by grade, school, subject and class. The report's section on [economically disadvantaged students](reports/academic-performance-report.md#poorer-students-fell-behind-in-middle-school-and-in-algebra-i-and-trailed-in-science) does the same for poorer students.
- [Staffing changes](staffing/staffing-report.md): whether hirings, departures or other staffing changes explain the math decline.
- [How students move through their courses](courses/README.md): Regents, local and AP courses at Croton, the usual order, what changed from 2025-26, and three example students. It also compares Croton's school profile with those of the 10 other low-need PNW BOCES high schools, and asks whether a college can pick out Croton's strongest students from it.
- [2025 reappointment](reappointment/README.md): what trustees praised when they extended the superintendent's contract, and whether results came up.
- [Claims list](claims/claims_v3.csv): all 73 claims, with quotes, video links and slide sources. [Verdicts](trend-adjusted/claims_verdicts.csv) for each are in a separate table.
- [Facts and claims board](https://github.com/orgs/croton-on-hudson/projects/3): every key data point and every district claim as one issue, filterable by school, test, grade, comparison, verdict and check status. It is generated from the CSVs in [`facts/`](facts/README.md).

This repository is the source of truth for the report and every write-up.

## Check a number

1. Find the fact on the [board](https://github.com/orgs/croton-on-hudson/projects/3) or in [`facts/facts.csv`](facts/facts.csv). The report's appendix table, [Where each finding comes from](reports/academic-performance-report.md#where-each-finding-comes-from), lists the facts behind each Bottom-line finding.
2. Its `computed_in` column names the notebook that computes it, and `source` names the public file.
3. The NYSED report card, graduation and AP files are listed with their download URLs and SHA-256 checksums in [`croton-data/csv/sources.csv`](croton-data/csv/sources.csv). The other NYSED files (the 2018-19 grades 3-8 research file, enrollment, staff and fiscal data) and all other sources (NAEP, Census, IRS, HMDA, College Board, district slides and meetings) are listed in [`sources_other.csv`](sources_other.csv), with the notebook that uses each.

A [reviewable copy of the report](https://claude.ai/artifact/314tzUGFrd8TSWmLZRPshf) is on claude.ai, re-imported after each round of changes. The copy here is the source of truth.

## Folders

| Folder            | What it holds                                                                                                                                                                                           |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `reports/`        | The report (`academic-performance-report.md`), `charts/`, which draws the charts, and `number_checks.ipynb`, which reproduces figures no other notebook covers                                          |
| `claims/`         | The claims list, the slide decks, and `positive-claims/` (the catalog and its checks)                                                                                                                   |
| `croton-data/`    | Croton-Harmon NYSED data, 2016-2026, as a workbook, CSVs and a notebook                                                                                                                                 |
| `trend-adjusted/` | The main analysis: the tidy NYSED tables, Croton against the state, low-need districts and the PNW BOCES districts year by year, the claim verdicts, the Algebra I adjustment, results for economically disadvantaged and other students (Algebra I, Regents, graduation and AP, plus the longer grades 3-8 view; the report's grades 3-8 income figures come from `wealth/wealth_timing.ipynb`) and `algebra2-question/` (how many 8th graders take Algebra I, and why almost no one earns Advanced Designation) |
| `sex/`            | Girls' and boys' results on state tests, Regents, graduation and AP against the same sex in low-need districts, with a written report (`girls-and-boys-report.md`)                                     |
| `initiatives/`    | The district's academic initiatives since 2022 and what changed after each, with the data and scripts behind it                                                                                         |
| `national/`       | NAEP comparison of New York with other states                                                                                                                                                           |
| `wealth/`         | How district income and wealth changed, and the test-score change that would be expected from it, with two written reports (`wealth-estimate-report.md`, then `wealth-effect-report.md`)                |
| `staffing/`       | Whether hirings, departures or other staffing changes could explain the math decline, with a written report (`staffing-report.md`)                                                                      |
| `courses/`        | A guide to Croton's course sequences (Regents, local and AP courses, before and after the changes from 2025-26), the 2023-24 high school course catalog, which Regents exams Croton students sat, and the school profiles of Croton and the other low-need PNW BOCES high schools (`school_profiles.csv`, `school_profiles.ipynb`) |
| `reappointment/`  | What each board member praised when extending the superintendent's contract on June 12, 2025, whether academic results came up, and how trustees asked for a yearly performance report that had stopped |
| `facts/`          | Every key fact and the tags for every claim, as CSVs that generate the [project board](https://github.com/orgs/croton-on-hudson/projects/3) (`scripts/sync_board.py`)                                   |
| `scripts/`, `.github/` | The script and GitHub Action that build the project board from `facts/` |
| `.claude/`        | Instructions for the AI review and writing agents, and the shared review guide |

Each folder has its own README with sources and steps to reproduce its results ([`reports/`](reports/README.md) covers the main report, its charts and its number checks).

## Notebooks

Everything is reproducible from public downloads. Set up the Python environment once with [pipenv](https://pipenv.pypa.io): `pipenv sync` installs the exact versions in `Pipfile.lock`. Then `pipenv run jupyter lab`, or `pipenv run jupyter nbconvert --to notebook --execute --inplace <notebook>`. The NYSED databases also need [mdbtools](https://github.com/mdbtools/mdbtools) (`brew install mdbtools`). Charts use matplotlib's bundled DejaVu Sans font, so re-runs give the same images on any machine. Notebooks that download (croton-data, `wealth/build_wealth_data.ipynb`, `wealth/movers.ipynb`, and `staffing/staffing_checks.ipynb`, several GB) keep what they fetch in a local cache and reuse it; the `initiatives/` scripts download with `download_nysed.sh`; `reports/charts/charts.ipynb` rebuilds its Advanced Designation rows only from NYSED graduation databases exported by hand into `reports/charts/grad_files/`; `national/naep_comparison.ipynb` calls the NAEP API only when `DOWNLOAD = True`.

Run the notebooks in this order (each one documents its inputs, outputs and sources):

1. [`croton-data/croton_harmon_academic_data.ipynb`](croton-data/croton_harmon_academic_data.ipynb): downloads NYSED data (about 4 GB) and builds the Croton data workbook and CSVs in `croton-data/`.
2. [`trend-adjusted/build_data.ipynb`](trend-adjusted/build_data.ipynb): builds the tidy NYSED tables for Croton, the state and the PNW BOCES districts, and the NAEP table. The region table, the grades 3-8 science tables and steps 6 and 17-20 need the full statewide extracts, made only when `RUN_DOWNLOAD = True` (about 2 GB).
3. [`claims/claims_list.ipynb`](claims/claims_list.ipynb): searches the meeting transcripts and builds the claims list.
4. [`trend-adjusted/analysis.ipynb`](trend-adjusted/analysis.ipynb): the main trend-adjusted analysis. The claim verdicts in `claims_verdicts.csv` were then written by hand from its results.
5. [`trend-adjusted/algebra-attempt/analysis_algebra.ipynb`](trend-adjusted/algebra-attempt/analysis_algebra.ipynb): the Algebra I adjustment.
6. [`trend-adjusted/algebra2-question/grade8_algebra1_share.ipynb`](trend-adjusted/algebra2-question/grade8_algebra1_share.ipynb): how many 8th graders take Algebra I in each PNW BOCES district (needs the full extracts from step 2).
7. [`claims/positive-claims/positive_claims_checks.ipynb`](claims/positive-claims/positive_claims_checks.ipynb): AP, Regents rank and cohort checks.
8. [`national/naep_comparison.ipynb`](national/naep_comparison.ipynb): New York vs the nation on NAEP.
9. [`reports/charts/charts.ipynb`](reports/charts/charts.ipynb): draws the report's charts.
10. [`wealth/build_wealth_data.ipynb`](wealth/build_wealth_data.ipynb): builds the income and test-score tables for New York districts.
11. [`wealth/wealth_analysis.ipynb`](wealth/wealth_analysis.ipynb): expected effect of rising income on test scores.
12. [`wealth/census_vs_tax_gap.ipynb`](wealth/census_vs_tax_gap.ipynb): why Census and state tax records disagree about Croton's income growth.
13. [`wealth/wealth_timing.ipynb`](wealth/wealth_timing.ipynb): when income rose, whether score gains arrive years later, which students lost ground, and how closely disadvantage tracks scores.
14. [`wealth/movers.ipynb`](wealth/movers.ipynb): whether richer families moving in explains the income growth.
15. [`reports/number_checks.ipynb`](reports/number_checks.ipynb): top scores (Level 4), the English Regents near-ties, the rough national comparison, the gaps before and after COVID, and Croton's yearly gaps with the state and low-need districts. It reads the district panel built by the `initiatives/` scripts (see below), so run those first.
16. [`staffing/staffing_checks.ipynb`](staffing/staffing_checks.ipynb): teacher turnover, experience and class sizes against low-need districts, and when math fell. The hire and departure counts were made by hand from board votes, so they are the one part that can't be re-run.
17. [`trend-adjusted/algebra-attempt/algebra1_by_income.ipynb`](trend-adjusted/algebra-attempt/algebra1_by_income.ipynb): Algebra I results for economically disadvantaged and other students against the same groups in low-need districts, and PVC's disadvantaged 8th graders under Algebra for All (needs the full extracts from step 2 and the committed low-need list in `initiatives/data/`).
18. [`trend-adjusted/high_school_by_income.ipynb`](trend-adjusted/high_school_by_income.ipynb): Regents, graduation, Advanced Designation and AP results for economically disadvantaged and other students against the same groups in low-need districts (needs the full extracts from step 2, the croton-data cache from step 1 and the committed low-need list in `initiatives/data/`).
19. [`sex/grades38_by_sex.ipynb`](sex/grades38_by_sex.ipynb) and [`sex/high_school_by_sex.ipynb`](sex/high_school_by_sex.ipynb): grades 3-8 tests, cohorts, Regents, graduation and AP for girls and boys against the same sex in low-need districts (needs the full extracts from step 2, including the grades 3-8 science tables, the croton-data cache from step 1 and the committed low-need list in `initiatives/data/`).
20. [`trend-adjusted/grades38_by_income.ipynb`](trend-adjusted/grades38_by_income.ipynb): grades 3-8 reading, math and science for economically disadvantaged and other students against the same groups in low-need districts, built the same way as step 19: change ranks, pooled levels, the longer view from 2016, cohorts and who sits the tests (same inputs as step 19). The report's 2022-2026 grades 3-8 income figures come from `wealth/wealth_timing.ipynb` (step 13); this notebook rebuilds withheld counts within bounds and uses a slightly different district set, so its figures differ by up to half a point and in rank counts.
21. [`courses/regents_takers_by_exam.ipynb`](courses/regents_takers_by_exam.ipynb): which Regents exams Croton students sat, and in which school, 2018-2026, with Westchester County public schools for scale (reads `croton-data/csv/regents_annual.csv` from step 1).
22. [`courses/school_profiles.ipynb`](courses/school_profiles.ipynb): the counts, SAT totals and gaps in the course guide's two school-profile comparisons, from Croton's profile and those of the 10 other low-need PNW BOCES high schools (reads `courses/school_profiles.csv`, typed in by hand from the profiles; needs no other step).

After step 3, `python3 claims/scripts/claims_v3.py` turns `claims_v2.csv` into the current list, `claims_v3.csv`.

The `initiatives/` analysis uses scripts rather than a notebook; its [README](initiatives/README.md) lists the steps. Run them before step 15.

Tested with Python 3.13, pandas 3.1, statsmodels 0.15, matplotlib 3.11 and mdbtools 1.0. `Pipfile.lock` pins the current versions.

## Sources

- [NYSED School Report Card data](https://data.nysed.gov/downloadreportcard.php): grades 3-8 tests, Regents exams, graduation and other outcomes, 2016-2026
- [NYSED 2018-19 grades 3-8 researcher file](https://data.nysed.gov/files/assessment/18-19/3-8-2018-19.zip)
- [NAEP Data Service](https://www.nationsreportcard.gov/DataService/GetAdhocData.aspx), the Nation's Report Card
- [College Board AP score distributions](https://apstudents.collegeboard.org/about-ap-scores/score-distributions) and the [2025 scoring change](https://allaccess.collegeboard.org/2025-ap-exams-scoring-standards-and-security-new-digital-era)
- [Stanford Education Data Archive (SEDA)](https://edopportunity.org/trends/data/downloads/)
- [Census American Community Survey](https://www2.census.gov/programs-surveys/acs/summary_file/), [NYSED fiscal profiles](https://www.nysed.gov/fiscal-analysis-research/school-district-fiscal-profiles) and [state aid data](https://www.nysed.gov/fiscal-analysis-research/state-aid-data-files), and [IRS zip code income data](https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi), for district income and wealth
- District slide decks, from the [district data page](https://www.chufsd.org/about-our-district/district-data): [CET, November 6, 2025](https://resources.finalsite.net/images/v1768418291/chufsdorg/ugj17zszsmhayq4vdgpl/SuperintendentsReport-CETDataPresentationNovember6th2025.pdf), [PVC, December 4, 2025](https://resources.finalsite.net/images/v1768418291/chufsdorg/yhxbb1fqmbrnninoay9g/SuperintendentsReport-PVCDataPresentationDecember4th2025.pdf), [CHHS, January 8, 2026](https://resources.finalsite.net/images/v1770059307/chufsdorg/qv7yy6srkklwmydl4a5d/SuperintendentReport-January8th2026.pdf), [Fall 2026 data report](https://resources.finalsite.net/images/v1793037278/chufsdorg/bmql97skcorxt8q2dhfv/CHUFSDDataReport-Fall2026_v10262026.pdf)
- [NYSED Student and Educator databases](https://data.nysed.gov/downloads.php), for staffing; [HMDA mortgage data](https://ffiec.cfpb.gov/data-browser/) and [IRS migration data](https://www.irs.gov/statistics/soi-tax-stats-migration-data), for new residents
- Board agendas, minutes and personnel votes on [BoardDocs](https://go.boarddocs.com/ny/chufsd/Board.nsf/Public)
- [Board meeting videos](https://www.youtube.com/@streamchs1645/streams) and their [croton.news transcripts](https://croton.news) (AI-generated; speaker names can be wrong)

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

- **Data:** only public sources, listed above, downloaded from the original publishers (NYSED, NCES/NAEP, College Board, SEDA and the district's own slides and meetings).
- **Tools:** Python, pandas, statsmodels and matplotlib in Jupyter notebooks, and mdbtools to read NYSED's Access databases.
- **Methods:** comparing Croton with New York State, with low-need districts and with the other PNW BOCES districts, and difference-in-differences (how much Croton's change differed from the state's change over the same years) for any claim made relative to the state. NAEP comparisons use the significance tests published by NCES.
- **Checking:** each number in the report was checked against the raw data files or the district's slides, and every notebook and script can be re-run from the public downloads to reproduce the tables and charts.

### How much the person directed the work

These figures are counted from the project's conversation log and are updated with every commit, at the person's request. Last updated December 23, 2026, about 59 hours after the first message. The message count may be off by one or two, and the sorting into types is a rough hand count.

- **About 344 messages from the person** directed the AI, across the project chat and its working threads. The person also made approval choices: adding this repository; tracking facts and claims as issues; correcting six statements in the report that the data did not support; corrected wording on how the middle school's new programs line up with its math decline; the ratings for claims 5, 7, 18 and 23 and the attribution of claims 52 and 54; starting with a fact-check of every item on the board; unlocking the report to apply every correction; and how to fix two items the writer had left open.
- **About 108 were probing questions:**
  - on the data and methods: why including Algebra I students could lower math scores; whether NAEP includes private schools; why Census and state tax figures on income disagree; the source of worldwide AP averages; how economic disadvantage is linked to the score gap, and which state data show it; whether the data show how poorer students did in reading, and whether their numbers changed much; whether poorer students' high school results (Regents, AP, graduation) can be told apart, how they differ from low-need districts, and what "other students" means; whether poorer students had been analyzed across every grade, subject and school as fully as girls and boys;
  - on explanations for the decline: whether COVID, staffing changes, new initiatives or lower-performing classes explain it; what caused the 2025 statewide reading swing; how experts say rising wealth affects scores, how long that takes, and why it didn't lift Croton's; whether richer families moving in, rather than the same families getting richer, explains the rise in income;
  - on the district's claims and the board: whether "excellent growth" might mean enrollment rather than scores; why the board extended the superintendent's contract; how the Algebra I results verdict was decided; whether it is fair to say Algebra for All failed students; whether leaders weighed the science redesign's effect on Regents scores and outside ratings, and how they answered the board's questions about the transition; how regular, Regents and AP courses are sequenced, with example students at three levels; whether colleges value AP courses; whether the project has Renaissance Star results, and whether the course guide covers every kind of test and what colleges consider; whether the school profile marks which courses are advanced; how many low-need districts there are; whether Croton offers IB courses; how far Chappaqua's SAT and ACT means are from Croton's; a quick summary of the profile comparison;
  - on the AI's own work: how the errors in its report happened and were caught; what the two items the writer left open were; whether the environment's lock file should be shared; whether the old shared copy of the report had been deleted; which minor review items were still open; whether the review's errors had been fixed; which new findings were awaiting approval; whether the report explains p-values to readers; whether the work was done; whether scripts can rebuild the state downloads, and what other stale files remained; what to do next.
- **About 197 were instructions** that set the scope, methods, content and presentation. The person asked for:
  - **Scope:** the years to cover (Superintendent Walker's tenure); breakdowns by grade and school; the COVID, national (NAEP) and AP scoring-change sections; a section on top scores (Level 4) in grades 3-8; a section on poorer students, new residents and staffing, later a section on poorer students across all grades and subjects, and the same analysis and section for girls and boys across grades, schools, subjects and cohorts, with the poorer-students analysis then extended to match it and its findings added to the report (the longer view, grade 5 science, who sits the tests and the group's growth to about 1 in 7); a record of what trustees said when they extended the superintendent's contract; a search for the district's initiatives and whether results changed afterward.
  - **Methods:** judging claims against state and national trends; the Algebra I adjustment, kept as a separate attempt; a check of how much rising local income and wealth should have lifted scores, with a test of how much enrollment and top earners explain the gap between income sources, and the report's version limited to 2022-2026; a closer look at the former assistant superintendent's role in curriculum and Algebra for All; a stated rule for counting misleading or false claims; thorough notebook analysis of poorer students' Algebra I, Regents, graduation and AP results, summarized for review before anything is written, with the notebook's caveats corrected.
  - **Content:** the grades 5-8 reading result for economically disadvantaged students; the Algebra I and Algebra for All results for poorer students; a summary of where poorer students underperform and where their results are worsening; the district's own statements that reading follows the state and that math fell while the state rose, as proof points; a caveat that English Regents ranks can hinge on fractions of a point; the grade-by-grade pattern of the 2025 statewide reading swing; definitions of district program names (passion periods, STAR) where a source exists; bringing the positive-claims catalog up to date with every meeting, including what the district itself acknowledged; a guide to Croton's course sequences, checked against the high school course catalog; a caveat, wherever US History Regents rates appear, that only a small share of each class sits that exam; a section listing every test Croton students take, noting that Star results are not publicly verifiable after checking public sources; sections on what the high school tells colleges (from its school profiles) and what colleges look at; a comparison of Croton's school profile with those of the 12 other low-need PNW BOCES districts that have a high school, and no districts further afield, written up in the course guide; a further comparison with every low-need PNW BOCES school that reports an SAT mean (first those within 60, then 100 points of Croton, then all, with each mean shown so readers can see which are closest) of what each profile gives colleges to pick out a high-performing student, noting where Croton gives more and where less; reputable sources and public records for what colleges look at; a comprehensive review of every touched notebook and document.
  - **Writing:** plain language and footnotes; credit to croton.news and the other sources, and this note on how much of the work the person directed; dates rather than a placeholder byline; subheadings and chart titles that state findings; one date style; Dr. Laura Dubak named in full at first mention; the superintendent, assistant superintendents and other public figures kept named; plain words about chance instead of p-values; the former assistant superintendent's middle school science redesign added beside Algebra for All; a timestamp for the video of Dr. Dubak's appointment; the initiatives chart's file name changed from "similar" to "low-need" districts; deleting the redundant state downloads; "cohort" defined at first use; the person's own edits to the Bottom line, including saying that Croton's grade 8 math lead, not its scores, is inflated.
  - **Charts:** a review of every chart for accuracy, clear trends and legible legends; visible dashed lines in a legend; a visual style reviewer that keeps charts clear, consistent and well fitted to the documents.
  - **Checking:** a double-check of every number; a fact-check of every factual sentence against the source data, with its corrections applied; a recheck of every claim and verdict in the claims list and catalog, corrected in every copy; a check that every document, link and copy is current and matches the others; AI reviewers for style, facts, notebooks and repository structure, run after the fact-check; a final full review by every reviewer, with every must-fix, should-fix and chosen minor finding applied batch by batch without stopping for approval; suppressed Regents results no longer counted as failing; the national test table rebuilt from its source; independent review of the new poorer-students analysis and section before finalizing; a check that no other notebook counts NYSED total rows twice; validation of the new notebooks and a full coherence review of every document after the new sections, with every must-fix and suggested larger change applied, then a second comprehensive review; a full review of the course guide before committing.
  - **Repository and workflow:** reproducible notebooks; a pipenv environment and a list of files for git to ignore; committing straight to the main branch, with no pull requests; removing stale reports, branches, worktrees and files while keeping everything needed to reproduce the findings, with this repository the only copy of every document; adding missing files from the project folder; a writer agent as the only one that edits the reports and catalog, with researchers and reviewers limited to reporting; permissions broad enough that routine commands don't each need approval, later widened to every command except destructive ones; a project board tracking every key fact and district claim, with fields, labels, status values and IDs suited to reviewing data, kept in sync with every change and linked from this README, with step-by-step setup of its token; updating these figures with every commit; a reviewable copy of the report as a shared doc, re-imported after each round of changes.
- **21 were corrections or reversals** of the AI's work: pointing out that not every meeting's slides had been reviewed; undoing an edit; pointing out a missing high school math decline; removing sentences or claims; fixing a mislabeled comparison group; pointing out that a draft made the 2023 test change sound like the cause of Croton's drop in top math scores, when every district took the same tests; correcting how the AI described a former administrator's role; abandoning a restructured third version of the report in favor of the second; retitling the report twice so the title covers the district's overall performance, not only the claim checks; pointing out that the board's status values had already been set; pointing out that a math-rank claim rated minor was misleading and should be corrected for the record; reversing the AI's upgrade of the Algebra I results claim back to partly true; pointing out that the 2024 Algebra I exam change doesn't affect comparisons with districts that made the same switch; insisting on thorough notebook analysis instead of quick queries; pointing out that the person had asked about sex, not gender; and confirming from the video that the former assistant superintendent made the 38% science-time claim the AI had credited only to the presentation.

AI can make mistakes. Because every step is in the notebooks and scripts, anyone can re-run the work and check it. If you find an error, please open an issue.
