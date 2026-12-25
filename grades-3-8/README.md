# Grades 3-8

*Part of [Croton-Harmon academic performance](../README.md). The summary is in the [main report](../reports/academic-performance-report.md#grades-3-8-cet-gained-on-the-state-pvc-lost-ground-in-math).*

How Croton-Harmon's grades 3-8 state test results in reading and math compare with the state and low-need districts, by school and grade, before and after the pandemic, and in top (Level 4) scores.

| File | What it is |
|---|---|
| `grades-3-8-report.md` | The written report, with the full detail behind the main report's short section. |

The figures are computed in notebooks elsewhere in the repository, because the main report and other write-ups share them. The report's "Where the numbers come from" lists each one, among them:

- [`../trend-adjusted/analysis.ipynb`](../trend-adjusted/analysis.ipynb): grade-by-grade and school-by-school gaps (root README step 5 onward).
- [`../croton-data/croton_harmon_academic_data.ipynb`](../croton-data/croton_harmon_academic_data.ipynb): Croton's, low-need districts' and the state's results (step 1).
- [`../reports/number_checks.ipynb`](../reports/number_checks.ipynb), [`../reports/current_state.ipynb`](../reports/current_state.ipynb) and [`../reports/grade8_sensitivity.ipynb`](../reports/grade8_sensitivity.ipynb).
- [`../initiatives/scripts/test_initiatives.py`](../initiatives/scripts/test_initiatives.py) and [`../sex/grades38_by_sex.ipynb`](../sex/grades38_by_sex.ipynb).
- Charts: [`../reports/charts/charts.ipynb`](../reports/charts/charts.ipynb).

**Limits**
- New York changed its grades 3-8 tests several times; comparisons with the state and low-need districts in the same year are fair, but a school's own results across test changes compare only roughly.
- Grade 8 math is distorted by which 8th graders take the Algebra I Regents instead; see the [Algebra I write-up](../algebra/algebra-report.md).
- Single grades and classes are small, so one year's change can be chance.

**Reproduce.** Run the notebooks above as the [root README](../README.md#notebooks) describes.

**Sources:** NYSED School Report Card databases and the 2018-19 grades 3-8 research file, as listed in [`../croton-data/csv/sources.csv`](../croton-data/csv/sources.csv) and [`../sources_other.csv`](../sources_other.csv).
