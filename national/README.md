# National comparison: New York vs other states, and Croton-Harmon nationally

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [main report](../reports/academic-performance-report.md).*

Prepared December 21, 2026, updated December 22, 2026. Public sources only.

## 1. New York vs the nation (NAEP, the "Nation's Report Card")

NAEP is the only test given the same way in every state (reading and math, grades 4 and 8, every two years).
2026 NAEP results have not been released yet, so the latest year is 2024.

**On NAEP, New York scores about the same as the nation, except grade 4 math, which trailed until 2024.** In 2019, 2022 and 2024 New York's average scores were statistically
the same as the national public-school average in every grade and subject except grade 4 math, where
New York was below the nation in 2019 and 2022 and caught up (no significant difference) in 2024.
New York ranks roughly 25th-38th of 51 (50 states plus DC) in 2024.

| NAEP average score | 2019 NY / US | 2022 NY / US | 2024 NY / US | NY rank 2024 (of 51) |
|---|---|---|---|---|
| Grade 4 reading | 219.6 / 219.4 | 213.6 / 216.1 | 214.6 / 214.3 | 25 |
| Grade 8 reading | 261.8 / 262.0 | 261.7 / 259.1 | 256.9 / 256.7 | 27 |
| Grade 4 math | 236.7 / 240.0 | 227.1 / 234.9 | 234.2 / 237.3 | 38 |
| Grade 8 math | 280.4 / 281.0 | 274.3 / 273.1 | 270.9 / 272.2 | 27 |

Significance from the NAEP Data Service (`sigacrossjuris`, `sigacrossyear`):
- NY vs US: not significantly different in any year, except grade 4 math in 2019 and 2022 (NY lower).
- NY change 2022 to 2024: grade 4 math rose significantly; grade 8 math, grade 4 reading and grade 8 reading did not change significantly.
- NY change 2019 to 2024: grade 4 reading and grade 8 math are significantly lower than in 2019; grade 4 math and grade 8 reading are not significantly different from 2019.

## 2. NAEP vs New York's own state tests: the state tests show gains NAEP does not

**New York's own tests showed gains after 2019 that NAEP did not.** Percent proficient. NAEP "proficient" is a much higher bar than New York's, so compare the direction of change, not the levels.

| | NAEP NY 2019 | NAEP NY 2022 | NAEP NY 2024 | NY state test 2019 | 2022 | 2024 |
|---|---|---|---|---|---|---|
| Grade 4 reading | 34.3 | 29.6 | 30.9 | 47.7 | 41.5 | 47.0 |
| Grade 8 reading | 32.5 | 32.3 | 30.9 | 47.6 | 49.8 | 51.9 |
| Grade 4 math | 36.9 | 28.4 | 36.6 | 50.4 | 42.9 | 58.0 |
| Grade 8 math | 33.5 | 28.4 | 26.2 | 33.2 | 23.8 | 40.7 |

On NAEP, New York students in 2024 were at or below their 2019 level in every grade and subject. On the state tests, which were reset in 2023, New York proficiency in 2024 was above 2019 in three of four, by about 7.5 points in grade 4 and grade 8 math. That gap is consistent with the 2023 reset (new standards and new passing scores) making proficiency easier to reach. Either way, "highest in a decade" comparisons across the 2023 change compare different tests. (Grade 8 state-test math also excludes students who took only the Algebra I Regents.)

## 3. Croton-Harmon vs districts nationally: not possible after 2014

Stanford's Educational Opportunity Project, through its Stanford Education Data Archive (SEDA), converts district state-test scores onto a national scale, and the Education Recovery Scorecard uses it to compare districts across states. **New York is excluded.**
- SEDA 2025.2 (`seda_admindist_long_ys_2025.2.csv`) has New York districts only for 2009-2014. Croton-Harmon's last year in the file is 2014.
- SEDA 2023 (2016-2023) has no New York rows at all.
- The Education Recovery Scorecard's states page lists New York among states left out "due to data limitations".

So there is no public, like-for-like national comparison for Croton-Harmon in the Walker years. The best available inference: since New York scores at about the national average on NAEP, Croton-Harmon's lead over the New York average (19 to 23 points in reading proficiency, 2022-2026) is roughly its lead over a typical U.S. state. This is a guess, not a measured result.

## 4. Rough national position: two gaps added together

**Added together, the two gaps suggest Croton's lead over a typical state shrank in grade 4 from 2022 to 2024 and held in grade 8.** The report adds Croton's lead over New York (state tests) to New York's gap with the nation (NAEP). The two tests set different bars for "proficient", so this is a rough guide.

| Percent proficient, gap in points | Croton minus NY, 2022 → 2024 | NY minus nation, 2022 → 2024 | Rough sum, 2022 → 2024 | Change |
|---|---|---|---|---|
| Grade 4 reading | +26 → +15 | −2 → 0 | +23 → +15 | −8 |
| Grade 8 reading | +28 → +26 | +3 → +2 | +31 → +29 | −2 |
| Grade 4 math | +21 → +10 | −7 → −3 | +15 → +8 | −7 |
| Grade 8 math | +34 → +35 | +3 → −1 | +37 → +35 | −2 |

Each figure is rounded from unrounded gaps, so a row may not add exactly. Grade 8 math overstates Croton's lead, because Croton's Algebra I students also sit the grade 8 test while most of the state's strongest 8th graders take only the Algebra I Regents (see the report's [Algebra I section](../reports/academic-performance-report.md#algebra-i-testing-inflates-crotons-grade-8-math-lead)). Computed in [`../reports/number_checks.ipynb`](../reports/number_checks.ipynb).

## Files

- `naep_comparison.ipynb`: downloads NAEP averages and percent proficient for all states (2013-2024), builds the NY vs US summary, compares NAEP with New York's own state tests, and checks statistical significance.
- `naep_states_2013_2024.csv`: raw pull (2026 rows dropped; NAEP returns 999 placeholders for unreleased results). This is the main NAEP copy; `trend-adjusted/data/naep.csv` and `croton-data/csv/naep.csv` are separate pulls that agree on every New York value for 2019, 2022 and 2024.
- `naep_ny_vs_us_summary.csv`: NY vs US public, difference and NY rank of 51, 2019/2022/2024.
- `data/naep_significance.csv`: NAEP's own significance tests, New York vs the nation (2019, 2022, 2024) and New York's change from 2019 and 2022 to 2024, for average scores and percent proficient. `data/naep_significance_raw.json` keeps the raw API answers. The notebook reads these unless `DOWNLOAD = True`.

## Reproduce

After `pipenv sync`: `pipenv run jupyter nbconvert --to notebook --execute --inplace national/naep_comparison.ipynb`. It reads the committed NAEP files; set `DOWNLOAD = True` at the top to pull fresh data from the NAEP API. Section 4's sums come from [`../reports/number_checks.ipynb`](../reports/number_checks.ipynb).

## Sources

- NAEP Data Service API: https://www.nationsreportcard.gov/DataService/GetAdhocData.aspx (type=data, sigacrossjuris, sigacrossyear)
- NY state-test proficiency: `../croton-data/csv/grades3_8_ela_math.csv` (NYSED)
- SEDA downloads: https://edopportunity.org/trends/data/downloads/ (files on stacks.stanford.edu)
- Education Recovery Scorecard, states: https://educationscorecard.org/states/
