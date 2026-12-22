# Croton-Harmon UFSD academic data (2016-2026)

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [main report](../reports/academic-performance-report.md).*

**Main file:** `croton_harmon_academic_data.xlsx`. Start with the `summary` sheet: one row per metric and year, showing Croton, NYS, Low Need peers and Westchester, with each school (CET, PVC, CHHS), year-over-year changes, the gap to NYS and how that gap changed (`gap_change`, the state-adjusted change). `break_flag` marks changes that cross a test-format break.

**Detail sheets:** `grades3_8_ela_math` (by grade, school and subgroup), `science`, `regents_annual`, `regents_by_family`, `regents_cohort`, `graduation`, `college_enrollment`, `chronic_absenteeism`, `cccr_index`, `accountability`, `ap_exams`, `naep`, `comparability`, `data_notes`, `sources`. Each sheet is also in `csv/`.

**Provenance:** every row has `source_file` (a key in `download_manifest.csv` / the `sources` sheet, giving the URL and SHA-256) and `source_table` (the Access table inside that file). NAEP rows carry the exact API query URL.

## Reproduce
1. Install Python 3.10+, `pandas`, `openpyxl`, `jupyter`, and `mdbtools` (`apt install mdbtools` or `brew install mdbtools`).
2. Run `croton_harmon_academic_data.ipynb` top to bottom (or `python croton_harmon_academic_data.py`, the same code as a script). It downloads about 4 GB from data.nysed.gov into `NYSED_CACHE` (default `./nysed_cache`, needs about 15 GB unzipped) and writes every table to `CROTON_OUT` (default `./output`).
3. If NYSED revises a file, the notebook prints a note when the SHA-256 differs from `download_manifest.csv`.

Built Dec 21, 2026 from files downloaded that day. The `data_notes` sheet was updated Dec 22, 2026 (Biology Regents and Advanced Designation); no data changed.
