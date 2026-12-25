# reports

The main write-up and the notebooks that check its numbers and draw its charts.

**[Read the report](academic-performance-report.md)**

## Files

| File | What it is |
|---|---|
| [`academic-performance-report.md`](academic-performance-report.md) | The main report: grades 3-8, Regents, AP, test changes, national (NAEP) results, district claims, income and wealth, economically disadvantaged students, girls and boys, staffing, school spending, and the superintendent's reappointment |
| [`how-to-read.md`](how-to-read.md) | How to read the comparisons, and the glossary of terms. Follows the main report in the PDF. |
| [`preface.md`](preface.md) | The preface: how the study was made, its dependence on public data, and the outlook for public data as Regents exams stop being required. Front matter of the PDF. |
| [`number_checks.ipynb`](number_checks.ipynb) | Recomputes the report's grades 3-8 gaps, Level 4 rates, PNW BOCES ranks (with the margin in students for near-ties), national comparisons and poverty share |
| [`current_state.ipynb`](current_state.ipynb) | A static picture of the latest year by school (CET, PVC, CHHS) against the state, low-need districts and PNW BOCES districts, with ranks and chance ranges; draws Chart 1 (`charts/images/f0_current_state.png`) |
| [`expected_standing.ipynb`](expected_standing.ipynb) | Where Croton would be expected to stand: its rank among low-need and PNW BOCES low-need districts on poverty, income, education and wealth, and models of expected 2026 scores; writes `charts/data/expected_standing.csv` (the "What to expect from Croton" section). Also the school spending section and `../spending/spending-report.md` (sections 2g, 5c-5l and 8): reads NYSED's fiscal profiles masterfile, Property Tax Report Card files and administrative compensation files, and the state comptroller's school district financial data, downloaded into `../croton-data/nysed_cache/` when missing, and `../staffing/data/math_class_size.csv` (root step 17); writes the eleven spending tables below and draws Charts 22-23 (and Charts 1, 2 and 4 of the spending sub-report). Needs the NYSED cache from step 1 and reads six wealth tables (`district_acs`, `district_pupils`, `district_scores`, `district_tax_income` from step 10; `expected_effect`, `income_change`, `score_given_income` from step 12 of the root README) |
| [`grade8_sensitivity.ipynb`](grade8_sensitivity.ipynb) | Each math figure in the Bottom line and snapshot computed both ways, with grade 8 (grades 3-8 and 5-8, the report's basis) and without it (grades 3-7 and 5-7), and where leaving grade 8 out would change a sign, chance flag, rank or verdict; writes `charts/data/grade8_sensitivity.csv`. Reads `charts/data/current_state_pooled.csv`, so run it after `current_state.ipynb`; also reads `../wealth/data/gap_by_income_group.csv` and `low_need_scores_by_income_group.csv` (step 14) and the initiatives panel (step 3), and needs the full extracts from step 2 and the NYSED cache from step 1 of the root README |
| [`charts/charts.ipynb`](charts/charts.ipynb) | Draws Charts 2-6, 8-12, 16, 20, 25 and 26 in the report from the tidy NYSED tables. The other charts are drawn in the notebooks the report's "Where the numbers come from" section names; among them, Chart 14 is drawn by [`../ap/ap_all_subjects.ipynb`](../ap/ap_all_subjects.ipynb) and Chart 27 by [`../meetings/meeting_language.ipynb`](../meetings/meeting_language.ipynb) |
| `charts/images/f*.png` | The chart images, written by `charts.ipynb` (`f0_current_state.png` by `current_state.ipynb`; `f16_spending_vs_low_need.png`, `f17_spending_trend.png` and `f18_admin_vs_teachers.png`, Charts 22-23 of the report and Charts 1, 2 and 4 of the spending sub-report, by `expected_standing.ipynb` section 8) |
| `charts/data/current_state_pooled.csv` | The 2023-2026 pooled reliability check behind the snapshot, written by `current_state.ipynb` (`sensitivity_only` marks rows kept only for the grade 8 check) |
| `charts/data/expected_standing.csv` | Ranks and expected 2026 scores, written by `expected_standing.ipynb` |
| `charts/data/district_fiscal.csv` | NYSED fiscal profile measures for the 135 low-need districts, 2014-15 to 2024-25, written by `expected_standing.ipynb` (section 2g) |
| `charts/data/spending_trend.csv` | Croton against the low-need median and middle half each year since 2014-15 (Chart 23), section 5d |
| `charts/data/spending_by_category.csv` | Spending per pupil by category, Croton against the low-need median, 2024-25 ("Where the money goes"), section 5e |
| `charts/data/property_and_aid.csv` | Taxable property and state aid per pupil, 2024-25, section 5f |
| `charts/data/tax_levy_vs_limit.csv` | Each low-need district's tax levy against its tax cap limit, 2013-14 to 2026-27, section 5g |
| `charts/data/admin_pay.csv` | Superintendent and top administrators' pay from NYSED's administrative compensation data, Croton against the low-need median, 2018-19 to 2026-27, section 5h |
| `charts/data/admin_vs_teachers.csv` | Administration and supervision spending against teacher salaries per pupil, 2014-15 to 2024-25 (Chart 4 of the spending sub-report), section 5i |
| `charts/data/admin_by_size.csv` | Administration, teacher salaries and other spending per pupil, Croton against the low-need districts within 25% of its enrollment, 2014-15 to 2024-25, with a size-adjusted regression, section 5j |
| `charts/data/admin_by_office.csv` | Administrative spending per pupil by office (state comptroller account codes), Croton against all low-need and similar-size districts, 2024-25, section 5k |
| `charts/data/benefits_by_type.csv` | Employee benefits by type (health insurance, teacher retirement, other) as a share of salaries and per pupil, Croton against the low-need median, 2024-25, section 5l |
| `charts/data/benefits_by_type_trend.csv` | The same by year since 2014-15, with Croton's rank on health insurance, section 5l |
| `charts/data/grade8_sensitivity.csv` | Each math figure with and without grade 8, written by `grade8_sensitivity.ipynb` |
| `charts/data/econ_gaps_grades38.csv` | Gaps for economically disadvantaged and other students used in Chart 16, written by [`../trend-adjusted/grades38_by_income.ipynb`](../trend-adjusted/grades38_by_income.ipynb) |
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

All of them read the tables built by [`trend-adjusted/build_data.ipynb`](../trend-adjusted/build_data.ipynb) and [`croton-data`](../croton-data/). `number_checks.ipynb` also reads `../initiatives/data/district_grades_2022_2026.csv.gz`, `../wealth/data/district_scores.csv`, `../wealth/data/low_need_scores_by_income_group.csv` and `../national/naep_ny_vs_us_summary.csv`, so run it after the root README's notebook steps and the initiatives scripts. `charts.ipynb` reads `charts/data/econ_gaps_grades38.csv`, so run it after `trend-adjusted/grades38_by_income.ipynb` (root README step 21). The sources behind each finding are listed in the report's appendix, "Where each finding comes from".
