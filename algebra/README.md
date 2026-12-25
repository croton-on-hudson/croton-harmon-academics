# Algebra I

*Part of [Croton-Harmon academic performance](../README.md). The summary is in the [main report](../reports/academic-performance-report.md#algebra-i-testing-inflates-crotons-grade-8-math-lead).*

Why grade 8 math comparisons make Croton-Harmon look stronger than it is, the two ways to count 8th graders like for like, and the first years of Algebra for All, when nearly every 8th grader took Algebra I, with results by group.

| File | What it is |
|---|---|
| `algebra-report.md` | The written report, with the full detail behind the main report's short section. |

The figures are computed in notebooks elsewhere in the repository, because the main report and other write-ups share them. The report's "Where the numbers come from" lists each one:

- [`../trend-adjusted/algebra-attempt/`](../trend-adjusted/algebra-attempt/README.md): the grade 8 adjustment (`analysis_algebra.ipynb`) and Algebra I by economic status (`algebra1_by_income.ipynb`).
- [`../trend-adjusted/algebra2-question/`](../trend-adjusted/algebra2-question/README.md): the share of 8th graders taking Algebra I in each PNW BOCES district (`grade8_algebra1_share.ipynb`).
- [`../croton-data/croton_harmon_academic_data.ipynb`](../croton-data/croton_harmon_academic_data.ipynb), [`../sex/grades38_by_sex.ipynb`](../sex/grades38_by_sex.ipynb) and [`../reports/grade8_sensitivity.ipynb`](../reports/grade8_sensitivity.ipynb).
- Charts: [`charts/charts.ipynb`](charts/charts.ipynb) draws the share of 8th graders taking Algebra I in each PNW BOCES district, 2023 and 2026 (`charts/images/grade8_algebra1_share_pnw.png`), from `../trend-adjusted/algebra2-question/grade8_algebra1_share_pnw.csv`. The other charts come from [`../reports/charts/charts.ipynb`](../reports/charts/charts.ipynb) and [`../initiatives/charts/charts.ipynb`](../initiatives/charts/charts.ipynb).

**Limits**
- The Algebra I exam changed to a new version in 2024, so years before and after compare only roughly.
- Districts differ in which 8th graders sit the Regents exam instead of the grade 8 test, and NYSED doesn't report how many students do both.
- Groups by economic status and sex are small.

**Reproduce.** Run the notebooks above as the [root README](../README.md#notebooks) describes.

**Sources:** NYSED School Report Card databases (grade 8 math, including the combined count, and Annual Regents Exams), 2022-2026; district board presentations, linked in the report.
