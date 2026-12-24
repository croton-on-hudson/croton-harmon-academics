# Girls and boys

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [girls-and-boys write-up](girls-and-boys-report.md) and summarized in the main report's section [Girls and boys mostly lost ground together](../reports/academic-performance-report.md#girls-and-boys-mostly-lost-ground-together).*

How Croton-Harmon's girls and boys did on state tests, Regents exams, graduation and AP, each compared with the same sex in New York's 135 low-need districts. NYSED's subgroup field is labeled gender; these notebooks use its Female and Male groups (girls and boys) and refer to them by sex. Built the same way as the analysis of economically disadvantaged and other students (`../trend-adjusted/grades38_by_income.ipynb`, `../trend-adjusted/high_school_by_income.ipynb`).

**Result.** Most weak spots hit girls and boys alike: both trailed the same sex in low-need districts in Chemistry and Algebra I in 2026, and both lost ground in grades 3-7 math. Boys' grades 5-7 math went from 5.8 points ahead to 9.0 behind, a larger fall than in all but 3 of 107 low-need districts, though not reliably larger than girls'. Math here stops at grade 7, unlike the main report's grades 3-8 and 5-8: Croton tests nearly all its 8th graders on the grade 8 math test, while most low-need districts' strongest take only the Algebra I Regents, so grade 8 comparisons make Croton look stronger than it is. Elsewhere the difference is negligible; here, with grade 8 in, boys and girls each lost about 10 points (notebook section 10).

| File | What it is |
|---|---|
| `girls-and-boys-report.md` | The written report |
| `grades38_by_sex.ipynb` | Grades 3-8 reading, math and science by school (CET grades 3-4, PVC grades 5-8): gaps by sex 2022-2026 with ranks among low-need districts, the longer view from 2016, cohorts followed from grade to grade (named by the year they reach grade 8; the write-ups name them by high school class, so cohort 2027 is the class of 2031), and grade 8 math and Algebra I by sex at PVC |
| `high_school_by_sex.ipynb` | Regents exams (version-matched across the 2024-2026 exam changes), graduation and AP by sex |
| `charts/charts.ipynb` | Draws the five charts in `charts/images/` for the write-up, recomputing the gaps from `croton-data/csv/` with the analysis notebooks' method. Runs in seconds |

The two analysis notebooks write no files; their results are in their saved outputs. `charts/charts.ipynb` writes only the images.

**Inputs.** `../trend-adjusted/data/full_extracts/` (every district, 2022-2026; not committed), `../trend-adjusted/data/raw_extracts/`, the croton-data cache (`../croton-data/nysed_cache/extracted_rows/`; not committed), `../croton-data/csv/graduation.csv` and the committed low-need list in `../initiatives/data/district_grades_2022_2026.csv.gz`.

**Withheld rows.** NYSED has reported non-binary students since 2023 (1-5 Croton students in a grade or exam). When their count is small, NYSED withholds the boys' or girls' count for privacy, so it can't be worked out. Both notebooks rebuild that count from the all-students count minus the other sex, with the non-binary students' results unknown (midpoint used; up to ±2 students off). For grades 3-8 that moves no cited result by more than about 1 point (the largest is girls' 2023 grades 5-8 reading, ±1.2); the high school notebook carries the range through its pooled results.

**Who sits the tests.** Croton tests about 90-97% of its students in grades 3-8; low-need districts test 59-84% on average over 2022-2026 (grade 8 math aside, at about 30%), fewer in the upper grades, mostly, it appears, because of opt-outs. Gaps compare nearly all of Croton's students with those who sat the test in low-need districts.

**Sources** (all public, listed with checksums in [`../croton-data/csv/sources.csv`](../croton-data/csv/sources.csv)):
- [NYSED School Report Card databases](https://data.nysed.gov/downloads.php), SRC2018-SRC2026 (grades 3-8 ELA, math and science; Annual Regents Exams)
- NYSED grades 3-8 researcher files for 2015-16 and 2016-17 (ASSESS2016, ASSESS2017)
- [NYSED graduation rate databases](https://data.nysed.gov/downloadgradrate.php), GRAD2016-GRAD2025
- NYSED AP/IB databases, APIB2019-APIB2025

**Reproduce.** After root steps 1 (croton-data) and 2 (`../trend-adjusted/build_data.ipynb` with `RUN_DOWNLOAD = True`), from this folder:

    pipenv run jupyter nbconvert --to notebook --execute --inplace grades38_by_sex.ipynb
    pipenv run jupyter nbconvert --to notebook --execute --inplace high_school_by_sex.ipynb
