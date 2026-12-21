# Croton-Harmon academic performance: board claims vs public data

This repository checks the test-score claims in Croton-Harmon UFSD superintendent reports and board presentations (2022-2026) against public data from NYSED, NAEP and College Board. Claims made relative to the state or nation are tested with difference-in-differences (Croton's change minus the comparison group's change). Only public sources are used.

## Start here

- `reports/board-claims-report.md`: the main report, exported from the live [report](https://claude.ai/artifact/VHCGVDjekk3MHCtLpwx3nz). The export leaves out the charts; the chart images are in `reports/charts/images/`, and `reports/charts/make_charts.py` redraws them.
- `claims/positive-claims/catalog.md`: every positive claim about scores, each with a verdict, exported from the live [catalog](https://claude.ai/artifact/JTNNmDGtWHiM19ARB8fnvP). Its data and scripts are in the same folder.

## Folders

| Folder | What it holds |
|---|---|
| `reports/` | The main report, plus `charts/` with the chart script, its data and the chart images |
| `claims/` | Claims list (`claims_v2.csv`), slide decks, and `positive-claims/` (the catalog, AP vs worldwide comparison, Regents ranks, cohort checks) |
| `croton-data/` | Croton-Harmon NYSED data, 2016-2026, as a workbook, CSVs and a notebook |
| `trend-adjusted/` | Trend-adjusted (state-relative) analysis, notebook, source files and checksums |
| `national/` | NAEP comparison of New York with other states |

Each folder has its own README with sources and steps to reproduce its results.

## Sources

NYSED School Report Card data (data.nysed.gov), NAEP Data Service (nationsreportcard.gov), College Board AP score distributions and School Honor Roll lists, Stanford Education Data Archive, district slide decks (chufsd.org), and board meeting videos and transcripts.
