# Income, wealth and expected test scores

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [main report](../reports/academic-performance-report.md).*

Did Croton-Harmon residents get richer between 2019 and 2026, and what should that have done to test scores?

**Result.** Croton's typical household income rose 51% between the 2015-19 and 2020-24 Census averages (margin 30% to 74%), against about 24% in low-need districts. State tax records show almost no extra growth (63% vs 60% per pupil). Across about 615 New York districts, that points to a gain of about 0.1 to 1.6 points in grades 3-8 math against low-need districts from 2022 to 2026, the superintendent's tenure, and 0.0 to 1.2 in reading. A Census measure that adds adults' education and poverty (`ses_change.ipynb`), fitted across low-need districts only, gives about +1.3 in math and +2.2 in reading (fitted across all districts, +0.3 in math). Math actually fell 5.7 points against low-need districts and reading rose 0.7. Measured from 2019, income predicts 0.2 to 2.4 in math and 0.1 to 1.2 in reading; math fell 6.1 and reading rose 1.9. Income growth is measured from 2015-19 to 2020-24 in both windows, because the data can't isolate growth since 2022. The main report's Chart 20 shows both windows.

**Why the two income sources differ.** Census puts Croton's growth 19 log points ahead of the low-need median, state tax records 2 ahead, a 17-log-point gap. Pupil numbers explain 1 to 7 log points, depending on the count used. Top earners and capital gains explain none: they push the other way, by about 4 log points. About 14 to 20 log points are unexplained. Federal tax returns (IRS) side with the state tax records, so Census survey error is the likeliest reason, though it isn't proven.

**Is a boost still on its way?** Average income per federal tax return rose about 25% from 2018 to 2023 (21% in low-need districts), and most of that came by 2022. Across other districts, the test for a delayed effect depends on the years used: districts whose state tax records grew fastest from 2012-13 to 2018-19 gained slightly less in math from 2022 to 2026, and those whose Census income grew fastest from 2015-19 to 2018-22 gained slightly more. So there is no consistent sign of a general delayed effect, though one is still possible for the youngest children. School spending per pupil rose 20% from 2018-19 to 2024-25, against 26% in low-need districts. The research behind this is in the [write-up](wealth-effect-report.md).

**Which students lost ground?** Economically disadvantaged students (the state's label for students from low-income families, based on their families' enrollment in aid programs) went from 1.8 to 32.4 points behind the same group in low-need districts in grades 5-8 math from 2022 to 2026 (63 tested in 2026). Other students went from 4.2 ahead to 2.4 behind. In grades 5-8 reading, economically disadvantaged students went from 4.0 to 18.7 points behind (66 tested in 2026), while other students held steady. Students with disabilities went from about 6 points ahead to about 17 behind in grades 5-8 math (about 55-75 students a year; `wealth_timing.ipynb` section 5b). Grade 8 math comparisons make Croton look stronger than it is, because many districts' strongest 8th graders take only the Algebra I Regents; `wealth_timing.ipynb` keeps grades 5-7 as a check. The main report's section on economically disadvantaged students adds Algebra I, Regents, graduation and AP, and `../trend-adjusted/grades38_by_income.ipynb` the longer view and cohorts.

**Did richer families move in?** Partly, but the evidence doesn't make newcomers the main cause. In northwest Westchester, households in their homes under five years account for about a third of income growth, matching their share of households, and nearer half among households with children (31% to 64%). They still earn less than long-term residents. In Croton, recent movers did not become more common, and most added $200,000+ households are couples without children at home. Home buyers' typical income was flat at about $170,000 from 2018 to 2021 and $238,000 from 2022 to 2025. No source follows families over time, and lower-income households leaving can't be ruled out as part of the rise.

| File | What it is |
|---|---|
| `wealth-effect-report.md` | The written report: the small gain rising wealth would be expected to bring, and the middle school math loss. |
| `build_wealth_data.ipynb` | Downloads the public sources and builds `data/`. Needs `mdbtools` and about 12 GB of disk |
| `wealth_analysis.ipynb` | The analysis and tables (its chart is drawn in `charts/charts.ipynb`). Runs from `data/` in seconds. Reads `ses_change.csv` and `low_need_pooled_scores.csv`, so run `ses_change.ipynb` first |
| `census_vs_tax_gap.ipynb` | Tests how much pupil numbers, top earners and capital gains explain the gap between Census and state tax growth |
| `wealth_timing.ipynb` | When income rose, whether gains arrive with a delay, which students lost ground, and how closely disadvantage tracks scores |
| `ses_change.ipynb` | Builds a broader socioeconomic (SES) measure like Reardon's (six Census measures, plus NYSED's economically disadvantaged share and state taxable income per pupil), compares Croton's change with low-need districts' and redoes the expected score change with it. Downloads the Census summary-file tables it needs once into `cache/` (ignored by git; set `WEALTH_CACHE` to use another folder) and reads the SRC2019 database from `../croton-data/nysed_cache/`. Writes `data/ses_acs.csv`, `data/ses_measures.csv`, `data/low_need_pooled_scores.csv` and `data/ses_change.csv`. Runs before `wealth_analysis.ipynb`, which reads its outputs |
| `movers.ipynb` | Tests whether richer newcomers explain the income growth. Downloads about 3 GB |
| `charts/charts.ipynb` | Draws the ten charts in `charts/images/` for the wealth write-up and the main report's Chart 21, including math change against income growth across low-need districts (`math_change_vs_income_growth.png`, values in `charts/data/`). Runs from `data/` in seconds |
| `data/movers_croton_census.csv` | Croton households by move-in date, income, age and children, three Census periods |
| `data/income_by_time_in_home.csv` | Income by years in the home, northwest Westchester, with margins |
| `data/home_buyers.csv` | Home buyers' incomes and prices by year, Croton and Westchester |
| `data/westchester_migration.csv` | IRS incomes of people arriving in, leaving and staying in Westchester |
| `data/delay_test.csv` | Link between earlier and later income growth and 2022-2026 score changes |
| `data/gap_by_income_group.csv` | Croton's gap to low-need districts by subject, grades and family income |
| `data/low_need_scores_by_income_group.csv` | Students tested and proficient by family income, low-need districts |
| `data/census_vs_tax_gap.csv` | Growth by each measure, Croton vs low-need districts |
| `data/income_change.csv` | Growth in income, home values and education: Croton, low-need districts, BOCES districts, all districts |
| `data/score_given_income.csv` | Croton's score compared with districts of the same income, by year |
| `data/expected_effect.csv` | Expected change from rising income (each source with its own slope) and from the two socioeconomic composites, against the actual pooled change; grades 3-8 headline, grades 3-7 math as a check; the first published figures kept as `superseded_*` columns |
| `data/ses_acs.csv` | The extra Census measures `ses_change.ipynb` downloads (family income, child poverty, unemployment, SNAP, single-mother families), one row per district and period |
| `data/ses_measures.csv` | Croton against low-need districts on each socioeconomic measure, before and after |
| `data/low_need_pooled_scores.csv` | Students tested and proficient by grade and subject, Croton and the low-need group, 2019 and 2022-2026, for the pooled actual change |
| `data/ses_change.csv` | Expected vs actual score change for each SES measure, outcome, sample and window |
| `data/district_*.csv`, including income and spending per pupil since 1993-94 (`district_history.csv`), `data/acs_reference_places.csv`, `data/irs_agi.csv` | Inputs, one row per district or place and period |

**Limits**
- These are associations across districts, not proof of cause.
- Census figures for one small district carry a wide margin of error, and they cover all residents, not only families with children in the schools.
- Census data stop at 2020-24 and tax data at tax year 2024, so neither covers 2025-26.
- Random error in Census income pulls the within-district estimate toward zero. `ceiling` in `expected_effect.csv` uses the much larger between-district slope as an upper limit.
- NYSED's fiscal profile repeats some years' income figures, and its 2023-24 row looks out of line for Croton. The Croton-vs-peers comparisons use the 2018-19 profile, the 2021-22 profile (whose figures repeat 2019-20) and tax year 2024. The delay test and the long-run ratio also use earlier profiles.
- IRS zip code data are split between districts in proportion to the number of census blocks in each, a tax return is not a household, and IRS data stop at tax year 2023.
- Grades 3-8 math counts grade 8 only for students who took the grade 8 test; `expected_effect.csv` repeats every model for grades 3-7 (`math37`).
- New York City is left out. Regents results are not modeled.

**Reproduce.** From the repository root, after `pipenv sync`, run in order: `build_wealth_data.ipynb` (downloads; about 12 GB), `ses_change.ipynb`, `wealth_analysis.ipynb`, `census_vs_tax_gap.ipynb`, `wealth_timing.ipynb`, `movers.ipynb`, then `charts/charts.ipynb`, each with `pipenv run jupyter nbconvert --to notebook --execute --inplace wealth/<notebook>`. All but the first and `movers.ipynb` run from the committed `data/` in seconds (root README steps 10-15).

**Sources:** Census ACS 5-year summary files; NYSED School District Fiscal Profiles and State Aid data files; IRS zip code income data; NYSED report card, enrollment and 2018-19 grades 3-8 databases. `movers.ipynb` adds Census microdata, federal mortgage (HMDA) records and IRS migration files. Links are in `build_wealth_data.ipynb` and `movers.ipynb`. NYSED's www server leaves out an intermediate certificate; see `fetch` in `build_wealth_data.ipynb` if its two files fail to download.
