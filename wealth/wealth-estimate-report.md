# Croton-Harmon: did rising wealth lift test scores?

*Part of [Croton-Harmon academic performance](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/README.md). The summary is in the [main report](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/reports/academic-performance-report.md).*

December 21, 2026. [The later report on why rising wealth didn’t lift scores](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth-effect-report.md) adds the research on timing and causes.

**Rising wealth should have lifted Croton-Harmon’s grades 3-8 math a little against low-need districts from 2022 to 2026, by about 0.3 to 1.5 points, probably near the low end. Math instead fell about 6 points against them, so allowing for wealth makes the math decline look larger, not smaller.** Reading rose 0.7 points, within the 0.2 to 1.1 that wealth would predict. Measured from 2019, wealth predicted a math gain of 0.5 to 2.3 points and math fell 6.5; reading rose 2.0, slightly more than predicted. Low-need districts are the state’s group of 135 districts with few students in poverty relative to their resources (NYSED’s Need/Resource group), which includes Croton.

## Croton got richer, but sources disagree on whether it outpaced other low-need districts

**Census figures say Croton pulled well ahead of other low-need districts, but state tax records say it roughly kept pace.**

Both are carried through below, but the state figure looks closer to the truth, so the low end of each range is more likely. The table also gives the median of the other 17 PNW BOCES districts (the Putnam/Northern Westchester Board of Cooperative Educational Services, the regional group Croton belongs to).

| Measure | Croton, start | Croton, latest | Croton growth | Low-need districts | Other PNW BOCES districts |
| --- | --- | --- | --- | --- | --- |
| Median household income (Census) | $129,194 | $194,527 | 51% | 24% | 31% |
| Taxable income per pupil (state) | $415,697 | $678,755 | 63% | 60% | 55% |
| Property value per pupil (state) | $898,274 | $1,572,306 | 75% | 67% | 61% |
| Median home value (Census) | $575,400 | $745,000 | 29% | 33% | 27% |
| Adults with a bachelor’s degree or higher (Census) | 61.3% | 72.7% | +11 points | about +4 points | about +5 points |

Census rows compare the 2015-19 and 2020-24 averages. State rows compare the 2018-19 fiscal profile, which uses earlier tax years, with tax year 2024. The low-need and PNW BOCES columns are medians, and the bachelor’s degree row shows the change in percentage points. How the medians are counted is under Limits.

**Chart 1. Census figures put Croton’s income growth at about twice the low-need median; state tax records and federal tax returns put it close.** Income growth, Croton-Harmon against the median low-need district, from Census 5-year files, 2015-19 and 2020-24 (the line shows the 90% range, 30% to 74%); NYSED fiscal profiles and State Aid files, 2018-19 and tax year 2024; and IRS zip code income data, 2015-19 and 2020-23. Drawn in [`charts.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/charts/charts.ipynb).

![Bar chart of income growth, Croton-Harmon against the median low-need district. Census median household income: 51% (could be 30% to 74%) against 24%. State taxable income per pupil: 63% against 60%. Federal tax returns: average income per return 22% against 20%; median return 14% against 17%.](charts/images/income_growth_by_source.png)

- **After inflation**, Croton’s typical household income rose about 23%. The low-need median barely moved.
- **The Census figure is imprecise.** Croton is small, so the 51% could be anywhere from 30% to 74%.
- **Federal tax returns side with the state.** Between 2015-19 and 2020-23, Croton’s average income per return grew 22%, against 20% in low-need districts. Its median return grew 14%, against 17%.
- **The student body doesn’t show the same shift.** Economically disadvantaged students (the state’s label for students from low-income families, based on their families’ enrollment in aid programs) rose from 10% to 16% of Croton’s enrollment from 2019 to 2026 (low-need median: 16% to 19%). Some of the new wealth may belong to households without children in the schools.

**Chart 2. The share of Croton’s students counted as economically disadvantaged rose from 10% in 2019 to 16% in 2026; the low-need median rose from 16% to 19%.** Share of enrolled students, from NYSED enrollment data, 2019 and 2022-2026 (none for 2020-21). Drawn in [`charts.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/charts/charts.ipynb).

![Line chart of the share of enrolled students who are economically disadvantaged, 2019 and 2022 to 2026. Croton-Harmon rose from 10% to 16%. The median low-need district rose from 16% to 19% and was above Croton in every year.](charts/images/econ_disadvantaged_share.png)

## Census survey error is the likeliest reason the sources differ

**Most of the gap between the Census and state tax figures is unexplained, and Census survey error is the likeliest reason.**

Census says Croton’s median household income grew 51% from 2015-19 to 2020-24, against 24% in the typical low-need district. State tax records say its income per pupil grew 63%, against 60%. So Census puts Croton well ahead and the state only slightly ahead. Pupil numbers explain a little of the difference, top earners push the other way, and most of it is unexplained. The same comparison in log points, with a table, is under [Limits](#limits).

**Chart 3. Most of the gap between the Census and state tax figures is unexplained.** How much each reason explains of the gap between Census and state tax income growth, in log points (17 in all; a log point is about 1%, explained under Limits): pupil numbers 1 to 7, top earners about 4 the other way, and 14 to 20 unexplained. From Census 5-year files, 2015-19 and 2020-24; NYSED fiscal profiles and State Aid files; and IRS zip code income data, 2015-19 and 2020-23. Worked out in [`census_vs_tax_gap.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/census_vs_tax_gap.ipynb) and drawn in [`charts.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/charts/charts.ipynb).

![Bar chart of how much each reason explains of the 17-log-point gap between Census and state tax income growth: pupil numbers 1 to 7, top earners and capital gains minus 4 (the other way), unexplained 14 to 20.](charts/images/census_vs_tax_gap.png)

- **Pupil numbers explain a little:** the state divides total income by pupils. Croton held on to more of its pupils than other low-need districts did, so its income was spread over relatively more children. That makes its growth look smaller.
- **Top earners push the other way:** in federal tax returns, they lift Croton’s average income more than its median return, compared with low-need districts. The state figure counts all income, so top earners should have pushed it above the Census one. Instead it is lower.
- **Most of the difference is unexplained:** the sources disagree about ordinary households. The median household in the Census and the median federal tax return give very different growth figures for Croton. Only about 6% of low-need districts, Croton included, disagree by that much or more. Census surveys only a sample of a small community, while tax records cover nearly everyone who files. That makes survey error the likeliest reason, though it isn’t proven.

IRS figures come by zip code and were split between districts in proportion to the number of census blocks in each. A tax return isn’t the same as a household, and IRS data stop at 2023.

## Expected effect: small gains, and math went the other way

**Rising wealth predicted a gain in grades 3-8 math of 0.3 to 1.5 points against low-need districts from 2022 to 2026, probably near the low end, but Croton lost about 6 points instead. Reading came out close to the prediction.** Measured from 2019, the predicted gain was 0.5 to 2.3 points and the loss 6.5.

Across about 610 New York districts, a district whose income grew 10% faster than others gained about 0.75 more points in math and 0.55 in reading from 2022 to 2026 (1.1 and 0.5 from 2019). Applying that to Croton’s extra income growth gives the expected effect.

| Change against low-need districts, in points | Math, since 2019 | Math, since 2022 | Reading, since 2019 | Reading, since 2022 |
| --- | --- | --- | --- | --- |
| Expected, using state tax data | +0.5 | +0.3 | +0.2 | +0.2 |
| Expected, using Census data | +2.3 | +1.5 | +1.1 | +1.1 |
| **Actual** | **−6.5** | **−6.1** | **+2.0** | **+0.7** |
| Left after allowing for wealth | −7.0 to −8.8 | −6.4 to −7.6 | +0.9 to +1.8 | −0.5 to +0.4 |

Points are percentage points of students proficient (Level 3 or 4 on the state’s grades 3-8 tests). The 2022 columns still use income growth over the whole period, because Census data are too coarse to isolate 2022 to 2026.

**Chart 4. Rising wealth predicted a grades 3-8 math gain of 0.3 to 1.5 points against low-need districts since 2022 (0.5 to 2.3 since 2019); math fell 6.1 (6.5). Reading rose 0.7 (2.0), against 0.2 to 1.1 predicted.** Predicted and actual change against low-need districts, grades 3-8, from NYSED assessment databases, 2019 and 2022-2026; Census 5-year files; and NYSED fiscal profiles. Model in [`wealth_analysis.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_analysis.ipynb), drawn in [`charts.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/charts/charts.ipynb).

![Two bar charts comparing the predicted and actual change against low-need districts, grades 3-8. Math: predicted +0.5 to +2.3 from 2019 to 2026, actual −6.5; predicted +0.3 to +1.5 from 2022, actual −6.1. Reading: predicted +0.2 to +1.1 for both periods, actual +2.0 and +0.7.](charts/images/expected_vs_actual.png)

- **Math:** using Census income, Croton’s change since 2019 ranks 10th from the bottom of 103 low-need districts. Before allowing for wealth it ranks 16th from the bottom. Leaving out grade 8, where Algebra I distorts comparisons, gives a slightly larger decline.
- **Reading:** close to what wealth would predict.
- **The most that wealth could plausibly have added** since 2019 is about 6.5 points in math and 5.5 in reading. This ceiling is unrelated to the 6.5-point fall in math since 2019; the two figures match by coincidence. It assumes Croton would come to resemble districts that have long been richer, so it overstates what a few years of rising income can do.

Outside research also points to small effects. A national Stanford study found that demographic change explained [less than 1% of the variation in district score trends](https://edopportunity.org/papers/seda%20district%20trends%20paper.pdf). A widely cited study of family income found [clear test-score gains for disadvantaged children](https://www.nber.org/papers/w14599). Its [corrected estimates](https://www.economics.uwo.ca/people/lochner_docs/correction_theimpact_mar16.pdf) are not statistically clear for several better-off groups.

## Croton’s math fell from above to below what its income predicts

**Croton’s grades 3-8 math went from 2-5 points above what its income predicts (2019 and 2022) to 6-8 points below (2026).**

The prediction is the level typical for districts with Croton’s income. Reading stayed 2 to 3 points above in 2026. Both income sources agree on this.

**Chart 5. Croton’s math fell from above to below what its income predicts, and reading stayed above.** Croton’s grades 3-8 scores minus the score predicted from its income, one line for each income source, 2019 and 2022-2026, from NYSED assessment databases; Census 5-year household income; and NYSED fiscal profiles (taxable income and property value per pupil). Model in [`wealth_analysis.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_analysis.ipynb), drawn in [`charts.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/charts/charts.ipynb). Lines are not joined across 2020 (no tests) and 2021 (optional tests, not shown) or the 2023 test change.

![Two line charts of Croton-Harmon’s grades 3-8 scores minus the score predicted from its income, 2019 to 2026, one line for each income source. Croton’s grades 3-8 math went from 2 to 5 points above what its income predicts in 2019 and 2022 to 6 to 8 points below in 2026. Reading stays 0 to 6 points above in every year shown, 2019 and 2022 to 2026. A solid line with circles uses Census household income; a dashed line with squares uses tax-return income and property value.](charts/images/score_given_income.png)

Most of the math drop appears in 2023, the year New York introduced new tests and passing scores. Every district took the new tests, so the change doesn’t explain why Croton fell further that year.

## Questions for the district

1. Rising wealth predicted a small gain in math against low-need districts. What does the district see as the reason its grades 3-8 math fell about 6 points against them instead?
2. The share of Croton’s students counted as economically disadvantaged rose from 10% in 2019 to 16% in 2026. What support does the district give these students, and has it grown with the group?

## Limits

- These are patterns across districts, not proof that income caused any change.
- The expected effects carry their own uncertainty. With Census data, allowing for chance, the range is +1.0 to +3.7 points for math and 0 to +2.3 for reading, since 2019, before counting the error in Croton’s own income figure.
- Among low-need districts alone, the link between income growth and score growth is similar in size but too noisy to be certain.
- Income data stop at 2024, so they don’t cover the 2025 and 2026 tests directly.
- The 24% low-need median for household income is across 123 low-need districts. The Census-versus-tax comparison leaves out the 6 low-need districts at the Census top value ($250,001, the highest figure the Census publishes), so its median, across the other 117, is 24.6%.
- New York City is left out, and high school Regents results were not modeled.
- **The source comparison in log points.** Log points measure growth in a way that lets rates be subtracted fairly (for small changes, a log point is about 1%). Census puts Croton’s growth in median household income 19 log points ahead of the typical low-need district, and state tax records put its growth in income per pupil 2 log points ahead, leaving a 17-log-point gap. Top earners lift Croton’s average federal return about 4 log points more than its median return, against low-need districts. The median Census household and the median federal tax return put Croton’s growth 22 log points apart.

| Possible reason | How much of the 17 log points it explains |
| --- | --- |
| Pupil numbers | 1 to 7 log points, depending on which count is used |
| Top earners and capital gains | None. They push the other way, by about 4 log points |
| Unexplained, most likely Census survey error | About 14 to 20 log points |

## Sources

- [Census American Community Survey, 5-year files](https://www2.census.gov/programs-surveys/acs/summary_file/), 2015-19 to 2020-24
- [NYSED School District Fiscal Profiles](https://www.nysed.gov/fiscal-analysis-research/school-district-fiscal-profiles) and [State Aid data files](https://www.nysed.gov/fiscal-analysis-research/state-aid-data-files)
- [IRS zip code income data](https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi), tax years 2015-2023
- [NYSED report card, enrollment and assessment databases](https://data.nysed.gov/downloads.php), 2019 and 2022-2026
- [Consumer price index for all urban consumers (CPI-U)](https://data.bls.gov/timeseries/CUUR0000SA0), US Bureau of Labor Statistics, 2019 and 2024
- Notebooks and data: the `wealth` folder of the [project repository](https://github.com/croton-on-hudson/croton-harmon-academics/tree/main/wealth)

**Related:** [the later report on why rising wealth didn’t lift scores](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth-effect-report.md), with the research on timing and causes · [main report](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/reports/academic-performance-report.md)
