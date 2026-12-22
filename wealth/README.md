# Income, wealth and expected test scores

Did Croton-Harmon residents get richer between 2019 and 2026, and what should that have done to test scores?

**Result.** Croton's typical household income rose 51% between the 2015-19 and 2020-24 Census averages (margin 30% to 74%), against about 24% in similar low-need districts. State tax-return data show almost no extra growth (63% vs 60% per pupil). Across about 610 New York districts, that points to a gain of about 0.5 to 2.3 points in grades 3-8 math and 0.2 to 1.1 in reading, relative to low-need districts. The low end is more likely (see below). Since 2019, math actually fell 6.5 points against them, and reading rose 2.0.

The report shows only 2022 to 2026, the superintendent's tenure: 0.3 to 1.5 points expected in math against an actual drop of 6.1, and 0.2 to 1.1 expected in reading against an actual rise of 0.7. Income growth is still measured from 2015-19 to 2020-24, because the data can't isolate growth since 2022. The 2019 results stay here and in the notebooks.

**Why the two income sources differ.** Census puts Croton's growth 19 points ahead of the low-need median, state tax records 2 ahead, a 17-point gap. Pupil numbers explain 1 to 7 points, depending on the count used. Top earners and capital gains explain none: they push the other way. The remaining 10 to 16 points are unexplained. IRS returns side with the state, so Census survey error is the likeliest reason, though it isn't proven.

| File | What it is |
|---|---|
| `build_wealth_data.ipynb` | Downloads the public sources and builds `data/`. Needs `mdbtools` and about 12 GB of disk |
| `wealth_analysis.ipynb` | The analysis, tables and chart. Runs from `data/` in seconds |
| `census_vs_tax_gap.ipynb` | Tests how much pupil numbers, top earners and capital gains explain the gap between Census and state tax growth |
| `data/census_vs_tax_gap.csv` | Growth by each measure, Croton vs low-need districts |
| `data/income_change.csv` | Growth in income, home values and education: Croton, low-need districts, BOCES districts, all districts |
| `data/score_given_income.csv` | Croton's score compared with districts of the same income, by year |
| `data/expected_effect.csv` | Expected change from rising income vs actual change |
| `data/district_*.csv`, `data/acs_reference_places.csv`, `data/irs_agi.csv` | Inputs, one row per district or place and period |

**Limits**
- These are associations across districts, not proof of cause.
- Census figures for one small district carry a wide margin of error, and they cover all residents, not only families with children in the schools.
- Census data stop at 2020-24 and tax data at tax year 2024, so neither covers 2025-26.
- Random error in Census income pulls the within-district estimate toward zero. `ceiling` in `expected_effect.csv` uses the much larger between-district slope as an upper limit.
- NYSED's fiscal profile repeats some years' income figures, and its 2023-24 row looks out of line for Croton. The analysis uses only the 2018-19 and 2021-22 profiles and tax year 2024.
- IRS zip code data are split between districts by population, a tax return is not a household, and IRS data stop at tax year 2023.
- New York City is left out. Regents results are not modeled.

**Sources:** Census ACS 5-year summary files; NYSED School District Fiscal Profiles and State Aid data files; IRS zip code income data; NYSED report card, enrollment and 2018-19 grades 3-8 databases. Links are in `build_wealth_data.ipynb`. NYSED's www server leaves out an intermediate certificate; see `fetch` in that notebook if its two files fail to download.
