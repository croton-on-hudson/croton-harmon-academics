# reports

The main write-up and the notebooks that check its numbers and draw its charts.

**[Read the report](academic-performance-report.md)**

## Files

| File | What it is |
|---|---|
| [`academic-performance-report.md`](academic-performance-report.md) | The main report: grades 3-8, Regents, AP, test changes, national (NAEP) results, district claims, income and wealth, economically disadvantaged students, girls and boys, staffing, and the superintendent's reappointment |
| [`number_checks.ipynb`](number_checks.ipynb) | Recomputes the report's grades 3-8 gaps, Level 4 rates, PNW BOCES ranks (with the margin in students for near-ties), national comparisons and poverty share |
| [`current_state.ipynb`](current_state.ipynb) | A static picture of the latest year by school (CET, PVC, CHHS) against the state, low-need districts and PNW BOCES districts, with ranks and chance ranges; draws Chart 1 (`charts/images/f0_current_state.png`) |
| [`expected_standing.ipynb`](expected_standing.ipynb) | Where Croton would be expected to stand: its rank among low-need and PNW BOCES low-need districts on poverty, income, education and wealth, and models of expected 2026 scores; writes `charts/data/expected_standing.csv` (the "What to expect from Croton" section). Needs the NYSED cache from step 1 and reads six wealth tables (`district_acs`, `district_pupils`, `district_scores`, `district_tax_income` from step 10; `expected_effect`, `income_change`, `score_given_income` from step 12 of the root README) |
| [`grade8_sensitivity.ipynb`](grade8_sensitivity.ipynb) | Each math figure in the Bottom line and snapshot computed both ways, with grade 8 (grades 3-8 and 5-8, the report's basis) and without it (grades 3-7 and 5-7), and where leaving grade 8 out would change a sign, chance flag, rank or verdict; writes `charts/data/grade8_sensitivity.csv`. Reads `charts/data/current_state_pooled.csv`, so run it after `current_state.ipynb`; also reads `../wealth/data/gap_by_income_group.csv` and `low_need_scores_by_income_group.csv` (step 14) and the initiatives panel (step 3), and needs the full extracts from step 2 and the NYSED cache from step 1 of the root README |
| [`charts/charts.ipynb`](charts/charts.ipynb) | Draws Charts 2-6, 8-12, 14, 17, 18 and 21 in the report from the tidy NYSED tables |
| `charts/images/f*.png` | The chart images, written by `charts.ipynb` (and `f0_current_state.png` by `current_state.ipynb`) |
| `charts/data/current_state_pooled.csv` | The 2023-2026 pooled reliability check behind the snapshot, written by `current_state.ipynb` (`sensitivity_only` marks rows kept only for the grade 8 check) |
| `charts/data/expected_standing.csv` | Ranks and expected 2026 scores, written by `expected_standing.ipynb` |
| `charts/data/grade8_sensitivity.csv` | Each math figure with and without grade 8, written by `grade8_sensitivity.ipynb` |
| `charts/data/econ_gaps_grades38.csv` | Gaps for economically disadvantaged and other students used in Chart 14, written by [`../trend-adjusted/grades38_by_income.ipynb`](../trend-adjusted/grades38_by_income.ipynb) |
| `charts/data/boces_peers.csv` | Pooled results for the other PNW BOCES districts, written by `charts.ipynb`. Its Advanced Designation rows need NYSED's graduation files; when those aren't present, the notebook keeps the saved rows |

## Reproduce

From the repository root, after `pipenv sync`:

```
pipenv run jupyter nbconvert --to notebook --execute --inplace reports/number_checks.ipynb
pipenv run jupyter nbconvert --to notebook --execute --inplace reports/current_state.ipynb
pipenv run jupyter nbconvert --to notebook --execute --inplace reports/expected_standing.ipynb
pipenv run jupyter nbconvert --to notebook --execute --inplace reports/grade8_sensitivity.ipynb
pipenv run jupyter nbconvert --to notebook --execute --inplace reports/charts/charts.ipynb
```

All of them read the tables built by [`trend-adjusted/build_data.ipynb`](../trend-adjusted/build_data.ipynb) and [`croton-data`](../croton-data/). `number_checks.ipynb` also reads `../initiatives/data/district_grades_2022_2026.csv.gz`, `../wealth/data/district_scores.csv`, `../wealth/data/low_need_scores_by_income_group.csv` and `../national/naep_ny_vs_us_summary.csv`, so run it after the root README's notebook steps and the initiatives scripts. `charts.ipynb` reads `charts/data/econ_gaps_grades38.csv`, so run it after `trend-adjusted/grades38_by_income.ipynb` (root README step 25). The sources behind each finding are listed in the report's appendix, "Where each finding comes from".
