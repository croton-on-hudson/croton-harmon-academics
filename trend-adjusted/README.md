# Trend-adjusted checks: board claims, and economically disadvantaged students (December 2026)

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [main report](../reports/academic-performance-report.md).*

`analysis.ipynb` is the main analysis. Its tables feed the [main report](../reports/academic-performance-report.md), which is the place to read the findings.

## Files
- `analysis.ipynb` - the analysis, executed, with all tables and the chart.
- `claims_verdicts.csv` - verdict for every checkable claim, 55 rows; some rows cover several claims (for example 2/3/4). Claim numbers match `../claims/claims_v3.csv`; claims 28, 36, 59 and 68 have no row because they make no performance claim or give no value to check. Written by hand from the results here, the report and the positive claims catalog.
- `did_windows.csv`, `gaps_by_group.csv`, `grouping_levels.csv`, `grouping_trends.csv` - output tables.
- `gap_vs_state.png` - chart of district minus state, by school.
- `build_data.ipynb` - rebuilds every data table from NYSED's public downloads (download step optional).
- `grades38_by_income.ipynb` - grades 3-8 reading, math and science for economically disadvantaged students (the state's label for students from low-income families, based on their families' enrollment in aid programs) and other students against the same groups in low-need districts: change ranks, pooled levels, the longer view from 2016, cohorts and who sits the tests. Built the same way as `../sex/grades38_by_sex.ipynb`. Reads `data/full_extracts/`, the croton-data cache and the low-need list.
- `high_school_by_income.ipynb` - Regents, graduation and AP results for economically disadvantaged and other students against the same groups in low-need districts. Reads `data/raw_extracts/`, `data/full_extracts/`, the croton-data cache and the low-need list in `../initiatives/data/district_grades_2022_2026.csv.gz`.
- `global_history_mastery.ipynb` - Global History Regents mastery, 2022-2026: Croton's rate, gap and rank against every low-need district, and whether its 2025-to-2026 change (the first sitting with students from the 9th-grade Connections course) stands out. Reads `data/full_extracts/` and the low-need list.
- `data/` - tidy tables and the small Croton/state CSV extracts. The district decks are in `../claims/slides/`.
- `data/source_checksums.txt` - SHA-256 checksums of the extracted NYSED databases (2019 and 2022-2026), so a rebuild can confirm it used the same files.
- `algebra-attempt/` - the separate Algebra I adjustment, and Algebra I results for economically disadvantaged and other students (`algebra1_by_income.ipynb`); `algebra2-question/` - Advanced Designation and 8th-grade Algebra I shares.

## Where the economically disadvantaged results are computed

The results are written up in [`../disadvantaged/economically-disadvantaged-report.md`](../disadvantaged/economically-disadvantaged-report.md), with a summary in the main report.

| Report result (economically disadvantaged) | Computed in | Output |
|---|---|---|
| Grades 3-4, grades 5-8 math (grades 5-7 as a check), grades 5-8 reading, 2022-2026 | `../wealth/wealth_timing.ipynb` | `../wealth/data/gap_by_income_group.csv` |
| Algebra I, and PVC under Algebra for All | `algebra-attempt/algebra1_by_income.ipynb` | saved outputs only |
| Living Environment, Earth Science, Chemistry, English, Global History, graduation, AP | `high_school_by_income.ipynb` | saved outputs only |
| Longer view from 2016, ranges for the 2022-2026 changes, grade 5 science, the group's growing share, who sits the tests and the participation bound, cohorts | `grades38_by_income.ipynb` | saved outputs; `../reports/charts/data/econ_gaps_grades38.csv` (report Chart 14) |

`grades38_by_income.ipynb` rebuilds withheld counts within bounds and uses a slightly different district set from `wealth_timing.ipynb`, so its 2022-2026 figures differ by up to about 0.7 points and in rank counts (for example, economically disadvantaged students' grades 5-8 math gap with the same group in low-need districts went from −1.3 points in 2022 to −31.7 in 2026 here, against −1.8 to −32.4 in the report).

## Reading the math results
**Against low-need districts, Croton's grades 3-8 math went from about 1 point ahead in 2022 to about 4 behind in 2026.** Most of that change came in 2023. Every district took the new tests that year, so the test change alone doesn't explain Croton's drop. Since 2023 the gap has been −3.9, −2.8, −2.6 and −4.3 points. From 2023 to 2026, against low-need districts, grades 3-4 gained 15 points from an unusually low 2023, and grades 5-8 lost 8. Grade 8 math comparisons make Croton look stronger than it is, because many districts' strongest 8th graders take Algebra I instead of that test (see the main report's Algebra I section). Against the state, the math lead shrank every year.

## Sources (all public)
- NYSED School Report Card databases, 2021-22 to 2025-26: https://data.nysed.gov/downloads.php (SRC2022.zip ... SRC2026.zip). Tables: Annual EM ELA, Annual EM MATH, Annual EM SCIENCE, Annual Regents Exams, BOCES and N/RC. The full statewide tables go to `data/full_extracts/` (not committed); small Croton and statewide copies of the ELA, math and Regents tables are committed in `data/raw_extracts/`.
- NYSED 2018-19 grades 3-8 researcher file: https://data.nysed.gov/files/assessment/18-19/3-8-2018-19.zip
- NAEP Data Service (NY and national public, 2019, 2022, 2024): https://www.nationsreportcard.gov/DataService/GetAdhocData.aspx (queried by step 4 of `build_data.ipynb`, which prints the query URLs; raw answers in `data/naep_*.json`, table in `data/naep.csv`)
- District decks: CET (November 6, 2025), PVC (December 4, 2025), CHHS (January 8, 2026), Fall 2026 Student Achievement Data Report, linked from https://www.chufsd.org/about-our-district/district-data
- Claims list: ../claims/claims_v3.csv
- Context: NYSED "Key facts about the 2026 state assessment results"; Times Union analysis of 2025 cut scores (via Yahoo News, August 16, 2025). URLs in [`../sources_other.csv`](../sources_other.csv).

## Rebuild
Run `build_data.ipynb` (set `RUN_DOWNLOAD = True` in its first code cell to redo the NYSED download), then `analysis.ipynb`:

    pipenv run jupyter nbconvert --to notebook --execute --inplace build_data.ipynb
    pipenv run jupyter nbconvert --to notebook --execute --inplace analysis.ipynb

Then, in any order, `high_school_by_income.ipynb`, `grades38_by_income.ipynb`, `global_history_mastery.ipynb` and `algebra-attempt/algebra1_by_income.ipynb` (all need `data/full_extracts/` and the croton-data cache). Step 1 of `build_data.ipynb` leaves about 6.7 GB of zips and databases in `nysed_download/` (not committed); it can be deleted once `data/full_extracts/` is built.
Python 3.13, pandas 3.1, statsmodels 0.15, matplotlib, mdbtools 1.0.
