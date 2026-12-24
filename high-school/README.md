# High school results

*Part of [Croton-Harmon academic performance](../README.md). The summary is in the [main report](../reports/academic-performance-report.md#high-school-high-pass-rates-but-mastery-trails-low-need-districts).*

How Croton-Harmon High School's Regents results compare with the state and low-need districts, exam by exam: pass and mastery rates, Global History, science, graduation and college, Advanced Designation, and the Regents exam changes. AP results and the school profile have their own write-ups ([AP](../ap/ap-report.md), [courses](../courses/README.md)).

| File | What it is |
|---|---|
| `high-school-report.md` | The written report, with the full detail behind the main report's short section. |

The figures are computed in notebooks elsewhere in the repository, because the main report and other write-ups share them. The report's "Where the numbers come from" lists each one, among them:

- [`../croton-data/croton_harmon_academic_data.ipynb`](../croton-data/croton_harmon_academic_data.ipynb) and [`../reports/current_state.ipynb`](../reports/current_state.ipynb): Regents, graduation and the latest-year comparison (root README steps 1 and 22).
- [`../trend-adjusted/global_history_mastery.ipynb`](../trend-adjusted/global_history_mastery.ipynb): Global History mastery against every low-need district (step 19).
- [`../trend-adjusted/algebra2-question/`](../trend-adjusted/algebra2-question/README.md): Advanced Designation in PNW BOCES districts.
- [`../courses/regents_takers_by_exam.ipynb`](../courses/regents_takers_by_exam.ipynb): Regents takers by exam (step 26).
- Charts: [`../reports/charts/charts.ipynb`](../reports/charts/charts.ipynb).

**Limits**
- Several Regents exams changed version during these years; comparisons with low-need districts in the same year are fair, but a school's own results before and after compare only roughly.
- Who takes an exam differs between districts (for example, how many 8th graders take Algebra I), which affects pass rates.
- Some groups are small, and NYSED withholds small counts.

**Reproduce.** Run the notebooks above as the [root README](../README.md#notebooks) describes.

**Sources:** NYSED School Report Card databases (Annual Regents Exams, graduation), 2017-18 to 2025-26, and NYSED graduation rate databases, as listed in [`../croton-data/csv/sources.csv`](../croton-data/csv/sources.csv) and [`../sources_other.csv`](../sources_other.csv).
