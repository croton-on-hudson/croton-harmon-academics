# reports

The main write-up and the three notebooks that check its numbers and draw its charts.

**[Read the report](academic-performance-report.md)**

## Files

| File | What it is |
|---|---|
| [`academic-performance-report.md`](academic-performance-report.md) | The main report: grades 3-8, Regents, AP, test changes, national (NAEP) results, district claims, income and wealth, economically disadvantaged students, girls and boys, staffing, and the superintendent's reappointment |
| [`number_checks.ipynb`](number_checks.ipynb) | Recomputes the report's grades 3-8 gaps, Level 4 rates, PNW BOCES ranks (with the margin in students for near-ties), national comparisons and poverty share |
| [`current_state.ipynb`](current_state.ipynb) | A static picture of the latest year by school (CET, PVC, CHHS) against the state, low-need districts and PNW BOCES districts, with ranks and chance ranges; draws Chart 1 (`charts/images/f0_current_state.png`) |
| [`expected_standing.ipynb`](expected_standing.ipynb) | Where Croton would be expected to stand: its rank among low-need and PNW BOCES low-need districts on poverty, income, education and wealth, and models of expected 2026 scores; writes `charts/data/expected_standing.csv` (the "What to expect from Croton" section). Needs the NYSED cache from step 1 of the root README |
| [`charts/charts.ipynb`](charts/charts.ipynb) | Draws Charts 2-6, 8-12, 14, 17, 18 and 21 in the report from the tidy NYSED tables |
| `charts/images/f*.png` | The chart images, written by `charts.ipynb` (and `f0_current_state.png` by `current_state.ipynb`) |
| `charts/data/boces_peers.csv` | Pooled results for the other PNW BOCES districts, written by `charts.ipynb`. Its Advanced Designation rows need NYSED's graduation files; when those aren't present, the notebook keeps the saved rows |

## Reproduce

From the repository root, after `pipenv sync`:

```
pipenv run jupyter nbconvert --to notebook --execute --inplace reports/number_checks.ipynb
pipenv run jupyter nbconvert --to notebook --execute --inplace reports/charts/charts.ipynb
pipenv run jupyter nbconvert --to notebook --execute --inplace reports/current_state.ipynb
pipenv run jupyter nbconvert --to notebook --execute --inplace reports/expected_standing.ipynb
```

All three read the tables built by [`trend-adjusted/build_data.ipynb`](../trend-adjusted/build_data.ipynb) and [`croton-data`](../croton-data/). `number_checks.ipynb` also reads `../initiatives/data/district_grades_2022_2026.csv.gz`, `../wealth/data/district_scores.csv`, `../wealth/data/low_need_scores_by_income_group.csv` and `../national/naep_ny_vs_us_summary.csv`, so run it after the root README's notebook steps and the initiatives scripts. The sources behind each finding are listed in the report's appendix, "Where each finding comes from".
