# AP results

*Part of [Croton-Harmon academic performance](../README.md). The summary is in the [main report](../reports/academic-performance-report.md#ap-above-the-worldwide-average-but-the-2025-rise-partly-came-from-new-scoring-and-fell-back-in-2026).*

How Croton-Harmon's AP results compare with low-need districts and the worldwide average, what College Board's 2025 scoring change did, which subjects are consistently strong or weak, how AP math compares with nearby low-need districts, and AP results by economic status and sex.

| File | What it is |
|---|---|
| `ap-report.md` | The written report, with the full detail behind the main report's short AP section. |

The figures are computed in notebooks elsewhere in the repository, because other write-ups share them. The report's "Where the numbers come from" lists each one:

- [`../courses/ap_by_subject.ipynb`](../courses/ap_by_subject.ipynb): AP math by subject, Croton and the other low-need PNW BOCES districts (root README step 27).
- [`../claims/positive-claims/positive_claims_checks.ipynb`](../claims/positive-claims/positive_claims_checks.ipynb): Croton against the worldwide average by subject, 2024-2026.
- [`../croton-data/croton_harmon_academic_data.ipynb`](../croton-data/croton_harmon_academic_data.ipynb): share of exams scoring 3 or higher against low-need districts (step 1).
- [`../reports/current_state.ipynb`](../reports/current_state.ipynb): 2025 against the state and low-need districts (step 22).
- [`../trend-adjusted/high_school_by_income.ipynb`](../trend-adjusted/high_school_by_income.ipynb) and [`../sex/high_school_by_sex.ipynb`](../sex/high_school_by_sex.ipynb): by economic status and sex (steps 19-20).
- [`../initiatives/charts/charts.ipynb`](../initiatives/charts/charts.ipynb): draws the chart (`../initiatives/charts/images/ap_results.png`).

**Limits**
- Students choose to take AP exams, and the share who do differs between districts, so AP results can't stand in for Regents comparisons.
- Many Croton AP classes are small (8 of 18 subjects had fewer than 20 test-takers in 2026), so one year's change can be chance.
- NYSED's AP data end with 2024-25 and withhold small counts; 2026 figures come from the district's Fall 2026 data report and College Board.

**Reproduce.** Run the notebooks above as the [root README](../README.md#notebooks) describes; the chart notebook runs from committed data in seconds.

**Sources:** NYSED AP/IB databases (APIB2022-APIB2025) and School Report Card databases; College Board AP score distributions, 2024-2026; Croton-Harmon UFSD's Fall 2026 data report.
