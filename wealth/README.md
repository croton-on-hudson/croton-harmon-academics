# Income, wealth and expected test scores

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [main report](../reports/academic-performance-report.md).*

Did Croton-Harmon residents get richer between 2019 and 2026, and what should that have done to test scores?

**Result.** Croton's typical household income rose 51% between the 2015-19 and 2020-24 Census averages (margin 30% to 74%), against about 24% in low-need districts. State tax records show almost no extra growth (63% vs 60% per pupil). Across about 610 New York districts, that points to a gain of about 0.5 to 2.3 points in grades 3-8 math and 0.2 to 1.1 in reading, relative to low-need districts. The low end is more likely (see below). Since 2019, math actually fell 6.5 points against them, and reading rose 2.0.

The report shows only 2022 to 2026, the superintendent's tenure: 0.3 to 1.5 points expected in math against an actual drop of 6.1, and 0.2 to 1.1 expected in reading against an actual rise of 0.7. Income growth is still measured from 2015-19 to 2020-24, because the data can't isolate growth since 2022. The 2019 results stay here and in the notebooks.

**Why the two income sources differ.** Census puts Croton's growth 19 log points ahead of the low-need median, state tax records 2 ahead, a 17-log-point gap. Pupil numbers explain 1 to 7 log points, depending on the count used. Top earners and capital gains explain none: they push the other way, by about 4 log points. About 14 to 20 log points are unexplained. Federal tax returns (IRS) side with the state tax records, so Census survey error is the likeliest reason, though it isn't proven.

**Is a boost still on its way?** Average income per federal tax return rose about 25% from 2018 to 2023 (21% in low-need districts), and most of that came by 2022. Across other districts, the test for a delayed effect depends on the years used: districts whose state tax records grew fastest from 2012-13 to 2018-19 gained slightly less in math from 2022 to 2026, and those whose Census income grew fastest from 2015-19 to 2018-22 gained slightly more. So there is no consistent sign of a general delayed effect, though one is still possible for the youngest children. School spending per pupil rose 20% from 2018-19 to 2024-25, against 26% in low-need districts. The research behind this is in the [write-up](wealth-effect-report.md).

**Which students lost ground?** Economically disadvantaged students (the state's label for students from low-income families, based on their families' enrollment in aid programs) went from 0.6 to 32.8 points behind the same group in low-need districts in grades 5-7 math from 2022 to 2026 (49 tested in 2026). Other students went from 4.4 ahead to 2.4 behind. In grades 5-8 reading, economically disadvantaged students went from 4.0 to 18.7 points behind (66 tested in 2026), while other students held steady. Students with disabilities went from about 4 points ahead to about 18 behind in grades 5-7 math (about 45 students; `wealth_timing.ipynb` section 5b). The main report's section on poorer students adds Algebra I, Regents, graduation and AP, and `../trend-adjusted/grades38_by_income.ipynb` the longer view and cohorts.

**Did richer families move in?** Partly, but the evidence doesn't make newcomers the main cause. In northwest Westchester, households in their homes under five years account for about a third of income growth, matching their share of households, and nearer half among households with children (31% to 64%). They still earn less than long-term residents. In Croton, recent movers did not become more common, and most added $200,000+ households are couples without children at home. Home buyers' typical income was flat at about $170,000 from 2018 to 2021 and $238,000 from 2022 to 2025. No source follows families over time, and lower-income households leaving can't be ruled out as part of the rise.

| File | What it is |
|---|---|
| `wealth-effect-report.md` | The written report: why rising wealth didn't lift scores. |
| `wealth-estimate-report.md` | The first report: how much Croton's wealth grew and the score change to expect. |
| `build_wealth_data.ipynb` | Downloads the public sources and builds `data/`. Needs `mdbtools` and about 12 GB of disk |
| `wealth_analysis.ipynb` | The analysis and tables (its chart is drawn in `charts/charts.ipynb`). Runs from `data/` in seconds |
| `census_vs_tax_gap.ipynb` | Tests how much pupil numbers, top earners and capital gains explain the gap between Census and state tax growth |
| `wealth_timing.ipynb` | When income rose, whether gains arrive with a delay, which students lost ground, and how closely disadvantage tracks scores |
| `movers.ipynb` | Tests whether richer newcomers explain the income growth. Downloads about 3 GB |
| `charts/charts.ipynb` | Draws the nine charts in `charts/images/` for both wealth write-ups. Runs from `data/` in seconds |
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
| `data/expected_effect.csv` | Expected change from rising income vs actual change |
| `data/district_*.csv`, including income and spending per pupil since 1993-94 (`district_history.csv`), `data/acs_reference_places.csv`, `data/irs_agi.csv` | Inputs, one row per district or place and period |

**Limits**
- These are associations across districts, not proof of cause.
- Census figures for one small district carry a wide margin of error, and they cover all residents, not only families with children in the schools.
- Census data stop at 2020-24 and tax data at tax year 2024, so neither covers 2025-26.
- Random error in Census income pulls the within-district estimate toward zero. `ceiling` in `expected_effect.csv` uses the much larger between-district slope as an upper limit.
- NYSED's fiscal profile repeats some years' income figures, and its 2023-24 row looks out of line for Croton. The Croton-vs-peers comparisons use the 2018-19 profile, the 2021-22 profile (whose figures repeat 2019-20) and tax year 2024. The delay test and the long-run ratio also use earlier profiles.
- IRS zip code data are split between districts in proportion to the number of census blocks in each, a tax return is not a household, and IRS data stop at tax year 2023.
- New York City is left out. Regents results are not modeled.

**Sources:** Census ACS 5-year summary files; NYSED School District Fiscal Profiles and State Aid data files; IRS zip code income data; NYSED report card, enrollment and 2018-19 grades 3-8 databases. `movers.ipynb` adds Census microdata, federal mortgage (HMDA) records and IRS migration files. Links are in `build_wealth_data.ipynb` and `movers.ipynb`. NYSED's www server leaves out an intermediate certificate; see `fetch` in `build_wealth_data.ipynb` if its two files fail to download.
