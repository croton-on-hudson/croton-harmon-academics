# Croton-Harmon UFSD academic data (2016-2026)

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [main report](../reports/academic-performance-report.md).*

**Main file:** `croton_harmon_academic_data.xlsx`. Start with the `summary` sheet: one row per metric and year, showing Croton, NYS, low-need districts and Westchester, with each school (CET, PVC, CHHS), year-over-year changes, the gap to NYS and how that gap changed (`gap_change`, the state-adjusted change). `break_flag` marks changes that cross a test-format break.

**Detail sheets:** `grades3_8_ela_math` (by grade, school and subgroup), `science`, `regents_annual`, `regents_by_family`, `regents_cohort`, `graduation`, `college_enrollment`, `chronic_absenteeism`, `cccr_index`, `accountability`, `ap_exams`, `naep`, `naep_raw` (the raw NAEP API answers), `comparability`, `data_notes`, `sources`, and `README` (a sheet describing the others, saved as `csv/README.csv`). Each sheet is also in `csv/`.

**Provenance:** every row has `source_file` (a key in `csv/sources.csv`, the `sources` sheet, giving the URL and SHA-256; `download_manifest.csv` is the same table, also written by the notebook) and `source_table` (the Access table inside that file). NAEP rows carry the exact API query URL.

## Reproduce
1. Set up the project's pipenv environment (see the root [README](../README.md#notebooks)) and install `mdbtools` (`apt install mdbtools` or `brew install mdbtools`).
2. Run `croton_harmon_academic_data.ipynb` top to bottom (or `python croton_harmon_academic_data.py`, the same code as a script). It downloads about 4 GB from data.nysed.gov into `NYSED_CACHE` (default `./nysed_cache`, needs about 15 GB unzipped) and writes every table to `CROTON_OUT` (default `./output`, which git ignores). To update the committed copies, copy the CSVs into `csv/` and the workbook and `download_manifest.csv` into this folder.
3. If NYSED revises a file, the notebook prints a note when the SHA-256 differs from `download_manifest.csv`.

Built December 21, 2026 from files downloaded that day, and rebuilt December 22, 2026 from the same files (identical checksums) after a fix: when old and new versions of a Regents exam are combined, students whose results NYSED suppressed are now left out instead of counted as failing. `regents_by_family` gives the number left out in `tested_suppressed`. Rebuilt again on December 23, 2026 from the same files: AP student counts are left blank where NYSED gives no total row, and Regents mastery now uses Level 5 on every 5-level exam, including where no student reached it (before, such rows fell back to Level 4; this changed Croton's 2026 Earth and Space Sciences mastery from 9% to 0% and two other rows the report doesn't use).

`debt_docs/` holds the district's 2025-26 audited financial statements and its May 2025 note official statement, used for "What the debt pays for" in the school spending sub-report (`../spending/spending-report.md`) ([README](debt_docs/README.md)). `nysed_cache/` also holds NYSED's fiscal profiles masterfile the Property Tax Report Card files (`ptrc/`) and the administrative compensation files (`admincomp/`), downloaded by `../reports/expected_standing.ipynb`.

`nysed_cache/extracted_rows/` is also read by `../sex/`, `../trend-adjusted/high_school_by_income.ipynb` and `../trend-adjusted/grades38_by_income.ipynb`; keep it if you want to re-run those.
