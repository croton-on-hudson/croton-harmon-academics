# Girls and boys

How Croton-Harmon's girls and boys did on state tests, Regents exams, graduation and AP, each compared with the same sex in New York's 135 low-need districts. NYSED's subgroup field is labeled gender; these notebooks use its Female and Male groups (girls and boys) and refer to them by sex. Built the same way as the analysis by economic status (`../trend-adjusted/high_school_by_income.ipynb`, `../wealth/wealth_timing.ipynb`).

- `grades38_by_sex.ipynb` - grades 3-8 reading, math and science by school (CET grades 3-4, PVC grades 5-8): gaps by sex 2022-2026 with ranks among low-need districts, the longer view from 2016, cohorts followed from grade to grade, and grade 8 math and Algebra I by sex at PVC.
- `high_school_by_sex.ipynb` - Regents exams (version-matched across the 2024-2026 exam changes), graduation and AP by sex.

**Inputs.** `../trend-adjusted/data/full_extracts/` (every district, 2022-2026; not committed: rebuild with `../trend-adjusted/build_data.ipynb` with `RUN_DOWNLOAD = True`), `../trend-adjusted/data/raw_extracts/`, the croton-data cache (`../croton-data/nysed_cache/extracted_rows/`, rebuilt by `../croton-data/croton_harmon_academic_data.ipynb`), `../croton-data/csv/graduation.csv` and the low-need list in `../initiatives/data/district_grades_2022_2026.csv.gz`.

**Hidden rows.** NYSED has reported non-binary students since 2023 (1-5 Croton students in a grade or exam). When their count is small, NYSED also hides the boys' or girls' count so it can't be worked out. Both notebooks rebuild that count from All Students minus the other sex, with the non-binary students' results unknown (midpoint used; up to ±2 students off, and the notebooks show how much that moves each result).

**Who sits the tests.** Croton tests about 90-97% of its students in grades 3-8; low-need districts test 59-84% on average over 2022-2026, fewer in the upper grades, mostly because of opt-outs (and, in grade 8, Regents exams taken instead). Gaps compare nearly all of Croton's students with those who sat the test elsewhere.
