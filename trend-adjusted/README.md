# Trend-adjusted check of Croton-Harmon board claims (v1, December 2026)

## Files
- `analysis.ipynb` - the analysis, executed, with all tables and the chart.
- `claims_verdicts.csv` - verdict for each test-score claim (claim numbers match ../claims/claims_v2.csv).
- `did_windows.csv`, `gaps_by_group.csv`, `grouping_levels.csv`, `grouping_trends.csv` - output tables.
- `gap_vs_state.png` - chart of district minus state, by school.
- `build_data.ipynb` - rebuilds every data table from NYSED's public downloads (download step optional).
- `data/` - tidy tables and the small Croton/state CSV extracts; `sources/` - the district decks (PDF).

## Sources (all public)
- NYSED School Report Card databases, 2021-22 to 2025-26: https://data.nysed.gov/downloads.php (SRC2022.zip ... SRC2026.zip). Tables: Annual EM ELA, Annual EM MATH, Annual Regents Exams, BOCES and N/RC.
- NYSED 2018-19 grades 3-8 researcher file: https://data.nysed.gov/files/assessment/18-19/3-8-2018-19.zip
- NAEP Data Service (NY and national public, 2019, 2022, 2024): https://www.nationsreportcard.gov/DataService/GetAdhocData.aspx (query strings in the notebook's data folder file names)
- District decks: CET (Nov 5, 2025), PVC (Dec 4, 2025), CHHS (Jan 8, 2026), Fall 2026 Student Achievement Data Report, linked from https://www.chufsd.org/about-our-district/district-data
- Claims list: ../claims/claims_v2.csv (board reports thread)
- Context: NYSED "Key facts about the 2026 state assessment results"; Times Union analysis of 2025 cut scores (via Yahoo News, Aug 16, 2025).

## Rebuild
Run `build_data.ipynb` (set `RUN_DOWNLOAD = True` in its first code cell to redo the NYSED download), then `analysis.ipynb`:

    jupyter nbconvert --to notebook --execute --inplace build_data.ipynb
    jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
Python 3.13, pandas 3.0, statsmodels 0.15, matplotlib, mdbtools 1.0.
