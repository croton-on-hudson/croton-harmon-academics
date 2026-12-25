# Economically disadvantaged students

*Part of [Croton-Harmon academic performance](../README.md). The summary is in the [main report](../reports/academic-performance-report.md#economically-disadvantaged-students-fell-behind-in-middle-school-and-in-algebra-i-and-trailed-in-science).*

How Croton-Harmon's economically disadvantaged students did against the same group in low-need districts, by grade, school and exam: grades 3-8 reading and math, Algebra I, the science Regents, English, Global History, graduation and AP.

| File | What it is |
|---|---|
| `economically-disadvantaged-report.md` | The written report, with the full detail behind the main report's short section. |

The figures are computed in notebooks elsewhere in the repository, because the main report and other write-ups share them. The report's "Where the numbers come from" lists each one:

- [`../wealth/wealth_timing.ipynb`](../wealth/wealth_timing.ipynb), section 5: grades 3-8 gaps by income group, 2022-2026 (root README step 14).
- [`../trend-adjusted/grades38_by_income.ipynb`](../trend-adjusted/grades38_by_income.ipynb): the longer view from 2016 and grade 5 science (step 21). It rebuilds withheld counts within bounds, so its figures differ slightly from `wealth_timing.ipynb`; [`../trend-adjusted/README.md`](../trend-adjusted/README.md#where-the-economically-disadvantaged-results-are-computed) explains.
- [`../trend-adjusted/algebra-attempt/algebra1_by_income.ipynb`](../trend-adjusted/algebra-attempt/algebra1_by_income.ipynb): Algebra I by income group.
- [`../trend-adjusted/high_school_by_income.ipynb`](../trend-adjusted/high_school_by_income.ipynb): Regents, graduation and AP by income group (step 19).
- Charts: [`charts/charts.ipynb`](charts/charts.ipynb) draws every area side by side for economically disadvantaged and other students (`charts/images/all_areas_by_income.png`, values in `charts/data/all_areas_by_income.csv`; it reads `../trend-adjusted/data/high_school_by_income.csv` and `grades38_by_income_pooled.csv`, which those notebooks write). The other charts come from [`../reports/charts/charts.ipynb`](../reports/charts/charts.ipynb) and [`../initiatives/charts/charts.ipynb`](../initiatives/charts/charts.ipynb).

**Limits**
- The groups are small (often a few dozen students a year), so single-year gaps are uncertain.
- NYSED withholds small counts; some figures are bounds rather than exact counts.
- These are patterns, not causes.

**Reproduce.** Run the notebooks above as the [root README](../README.md#notebooks) describes.

**Sources:** NYSED School Report Card databases and the 2018-19 grades 3-8 research file, as listed in [`../croton-data/csv/sources.csv`](../croton-data/csv/sources.csv) and [`../sources_other.csv`](../sources_other.csv).
