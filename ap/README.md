# AP results

*Part of [Croton-Harmon academic performance](../README.md). The summary is in the [main report](../reports/academic-performance-report.md#ap-above-the-worldwide-average-but-the-2025-rise-partly-came-from-new-scoring-and-fell-back-in-2026).*

How Croton-Harmon's AP results compare with low-need districts and the worldwide average, what College Board's 2025 scoring change did, which subjects are consistently strong or weak, how AP math compares with nearby low-need districts, and AP results by economic status and sex.

| File | What it is |
|---|---|
| `ap-report.md` | The written report, with the full detail behind the main report's short AP section. |
| `ap_all_subjects.ipynb` | Every AP subject, 2022-2025: Croton against low-need districts statewide (Croton taken out of the group) and the low-need PNW BOCES districts, pooled and by year, by subject and by family of subjects, with chance tests, participation per 100 students in a graduating cohort, and the 2025 scoring change; Croton alone for 2026 from the district's report. |
| `data/ap_all_subjects_by_year.csv` | Exams, exams with results, exams scoring 3 or higher and hidden takers, by group, year (2022-2025) and subject. |
| `data/ap_all_subjects_pooled.csv` | The pooled 2022-2025 comparison by subject: shares, differences with 95% intervals, chance tests (with multiple-comparison adjustments) and verdicts. |
| `data/ap_families.csv` | The same comparison by family of subjects and for all subjects, pooled and by year. |
| `data/ap_participation.csv` | AP exams and exams per 100 cohort students, by subject and year, for Croton and each group. |
| `data/ap_croton_2026.csv` | Croton's 2024-2026 counts from the district's Fall 2026 data report, with worldwide shares, and Fox Lane's 2026 profile figures as a side note. |
| `data/ap_new_scoring_2025.csv` | The change from 2024 to 2025 in the nine subjects College Board rescored in 2025 and in the other subjects. |
| `charts/ap_subjects_pooled.png` | Share of exams scoring 3 or higher by subject, 2022-2025 combined, Croton and both groups. |
| `charts/ap_families_by_year.png` | The same by family of subjects, year by year, 2022-2026 (2026 Croton only), with 2025's scoring change marked. |
| `charts/ap_subjects_by_year.png` | Six large subjects, year by year, 2022-2026 (2026 Croton only), with 2025's scoring change marked. |
| `charts/ap_participation_vs_pass.png` | Croton's difference from low-need districts in the share scoring 3 or higher, by subject, sorted by how many exams per student Croton takes relative to them. |

[`ap_all_subjects.ipynb`](ap_all_subjects.ipynb) writes `data/` and `charts/` in this folder. It reads the NYSED AP and graduation databases from the root step 1 cache (with `mdbtools`), and the outputs of four other notebooks as checks and for 2026: `../croton-data/csv/ap_exams.csv` and `sources.csv` (step 1), `../courses/data/ap_by_subject.csv` (step 27), `../claims/positive-claims/ap_vs_global.csv` and `croton_ap.json` (step 8) and `../arts/data/ap_arts.csv` and `ap_arts_peers.csv` (`../arts/arts_analysis.ipynb`). Run it after those.

The other figures are computed in notebooks elsewhere in the repository, because other write-ups share them. The report's "Where the numbers come from" lists each one:

- [`../courses/ap_by_subject.ipynb`](../courses/ap_by_subject.ipynb): AP math by subject, Croton and the other low-need PNW BOCES districts (root README step 27).
- [`../claims/positive-claims/positive_claims_checks.ipynb`](../claims/positive-claims/positive_claims_checks.ipynb): Croton against the worldwide average by subject, 2024-2026.
- [`../croton-data/croton_harmon_academic_data.ipynb`](../croton-data/croton_harmon_academic_data.ipynb): share of exams scoring 3 or higher against low-need districts (step 1).
- [`../reports/current_state.ipynb`](../reports/current_state.ipynb): 2025 against the state and low-need districts (step 22).
- [`../trend-adjusted/high_school_by_income.ipynb`](../trend-adjusted/high_school_by_income.ipynb) and [`../sex/high_school_by_sex.ipynb`](../sex/high_school_by_sex.ipynb): by economic status and sex (steps 19-20).
- [`../initiatives/charts/charts.ipynb`](../initiatives/charts/charts.ipynb): draws the write-up's Chart 1 (`../initiatives/charts/images/ap_results.png`), Chart 13 of the main report.

**Limits**
- Students choose to take AP exams, and the share who do differs between districts, so AP results can't stand in for Regents comparisons.
- Many Croton AP classes are small (8 of 18 subjects had fewer than 20 test-takers in 2026), so one year's change can be chance.
- NYSED's AP data end with 2024-25 and withhold small counts; 2026 figures come from the district's Fall 2026 data report and College Board.

**Reproduce.** Run the notebooks above as the [root README](../README.md#notebooks) describes. After `pipenv sync`, `ap_all_subjects.ipynb` runs from the repository root in a minute or two: `pipenv run jupyter nbconvert --to notebook --execute --inplace ap/ap_all_subjects.ipynb`. Its pinned figures fail the run if a rebuild changes them.

**Sources:** NYSED AP/IB databases (APIB2022-APIB2025), School Report Card databases and graduation rate databases (GRAD2022-GRAD2025, for cohort sizes); College Board AP score distributions, 2024-2026; Croton-Harmon UFSD's Fall 2026 data report.
