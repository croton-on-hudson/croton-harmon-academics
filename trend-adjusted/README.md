# Trend-adjusted check of Croton-Harmon board claims (December 2026)

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [main report](../reports/academic-performance-report.md).*

`analysis.ipynb` is the main analysis. Its tables feed the [main report](../reports/academic-performance-report.md), which is the place to read the findings.

## Files
- `analysis.ipynb` - the analysis, executed, with all tables and the chart.
- `claims_verdicts.csv` - verdict for every checkable claim, 55 rows; some rows cover several claims (for example 2/3/4). Claim numbers match `../claims/claims_v3.csv`; claims 28, 36, 59 and 68 have no row because they make no performance claim or give no value to check. Written by hand from the results here, the report and the positive claims catalog.
- `did_windows.csv`, `gaps_by_group.csv`, `grouping_levels.csv`, `grouping_trends.csv` - output tables.
- `gap_vs_state.png` - chart of district minus state, by school.
- `build_data.ipynb` - rebuilds every data table from NYSED's public downloads (download step optional).
- `high_school_by_income.ipynb` - Regents, graduation and AP results for economically disadvantaged and other students against the same groups in low-need districts. Reads `data/raw_extracts/`, `data/full_extracts/`, the croton-data cache and the low-need list in `../initiatives/data/district_grades_2022_2026.csv.gz`.
- `data/` - tidy tables and the small Croton/state CSV extracts. The district decks are in `../claims/slides/`.
- `data/source_checksums.txt` - SHA-256 checksums of the extracted NYSED databases (2019 and 2022-2026), so a rebuild can confirm it used the same files.

- `algebra-attempt/` - the separate Algebra I adjustment; `algebra2-question/` - Advanced Designation and 8th-grade Algebra I shares.

## Reading the math results
Against the state, Croton's grades 3-8 math lead shrank every year from 2022 to 2026. Against low-need districts, nearly all of the loss came between 2022 (+1.4) and 2023 (−3.9), the year the tests changed for everyone. Since 2023 that gap has been −3.9, −2.8, −2.6 and −4.3, so it is about level overall: grades 3-4 gained 15 points on low-need districts while grades 5-8 lost 8.

## Sources (all public)
- NYSED School Report Card databases, 2021-22 to 2025-26: https://data.nysed.gov/downloads.php (SRC2022.zip ... SRC2026.zip). Tables: Annual EM ELA, Annual EM MATH, Annual Regents Exams, BOCES and N/RC.
- NYSED 2018-19 grades 3-8 researcher file: https://data.nysed.gov/files/assessment/18-19/3-8-2018-19.zip
- NAEP Data Service (NY and national public, 2019, 2022, 2024): https://www.nationsreportcard.gov/DataService/GetAdhocData.aspx (queried by step 4 of `build_data.ipynb`, which prints the query URLs; raw answers in `data/naep_*.json`, table in `data/naep.csv`)
- District decks: CET (November 6, 2025), PVC (December 4, 2025), CHHS (January 8, 2026), Fall 2026 Student Achievement Data Report, linked from https://www.chufsd.org/about-our-district/district-data
- Claims list: ../claims/claims_v3.csv
- Context: NYSED "Key facts about the 2026 state assessment results"; Times Union analysis of 2025 cut scores (via Yahoo News, August 16, 2025).

## Rebuild
Run `build_data.ipynb` (set `RUN_DOWNLOAD = True` in its first code cell to redo the NYSED download), then `analysis.ipynb`:

    pipenv run jupyter nbconvert --to notebook --execute --inplace build_data.ipynb
    pipenv run jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
Python 3.13, pandas 3.1, statsmodels 0.15, matplotlib, mdbtools 1.0.
