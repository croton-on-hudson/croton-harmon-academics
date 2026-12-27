# District initiatives and what changed, 2022-2026

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [main report](../reports/academic-performance-report.md).*

What the district did to raise academic performance, and whether results moved afterward compared with the state and low-need districts.

**Answer:** elementary reading is the one area that improved clearly after a major initiative: grades 3-4 went from 4.7 points behind low-need districts in 2022 to about level in 2026 (4.9 ahead, within chance). The timing doesn't show the initiative caused it. Over the same years grades 5-8 math fell from 4.5 points ahead to 5.8 behind, and several high school Regents results fell behind low-need districts.

**[Read the write-up](initiatives-report.md)**

| File | What it is |
|---|---|
| `initiatives-report.md` | The write-up: scorecard, evidence, limits and questions for the district |
| `images/` | The write-up's first chart (drawn by `scripts/chart.py`) |
| `charts/charts.ipynb` | Draws the four charts in `charts/images/` for the write-up (Algebra for All at PVC, Regents gaps, AP). Runs from committed CSVs in seconds |
| `data/levels_by_year.csv` | Results by year for Croton, the state and the low-need group |
| `data/changes_vs_low_need_districts.csv` | Croton's change on each outcome against every low-need district's change |
| `data/changes_adjusted_for_starting_point.csv` | The same comparison, allowing for where each district started |
| `data/district_grades_2022_2026.csv.gz`, `data/district_regents_2022_2026.csv.gz` | Every New York district's grades 3-8 and Regents counts, 2022-2026, extracted from NYSED. With these you can skip the download |
| `scripts/` | Download, build, test and chart scripts |

## Reproduce

To rerun the tests and chart from the district files already in `data/` (seconds; uses the project's pipenv environment, see the root README):

```
pipenv run python scripts/test_initiatives.py data data
pipenv run python scripts/chart.py data images/gap_to_low_need_districts.png
```

To rebuild those district files from NYSED's databases (large downloads, also needs `mdbtools` and `unzip`; `nysed_download/` is ignored by git, and the full extracts made by `../trend-adjusted/build_data.ipynb` in `../trend-adjusted/data/full_extracts` work too). Copy the two `.csv.gz` files from `nysed_download/panel` into `data/` to update them:

```
for y in 2023 2025 2026; do scripts/download_nysed.sh $y nysed_download; done
mkdir -p nysed_download/panel
pipenv run python scripts/build_panel.py nysed_download/full nysed_download/panel
pipenv run python scripts/test_initiatives.py nysed_download/panel data
pipenv run python scripts/chart.py data images/gap_to_low_need_districts.png
```

AP figures come from `claims/positive-claims/ap_vs_global.csv` and `croton-data/csv/ap_exams.csv`. The 2019 comparison comes from `trend-adjusted/gaps_by_group.csv`.

## Reading the tables

- `pct_of_peers_below` is the share of low-need districts whose change was lower than Croton's. For "at Level 1" outcomes, lower is better.
- Low-need districts are included if they tested at least 30 students in every year available.
- Living Environment/Biology in 2026 has only 11 Croton test-takers, so its change is too small to interpret.
- Grade 8 math comparisons make Croton look stronger than it is: many districts' strongest 8th graders skip that test for the Algebra I Regents, while Croton's take it. Middle school math is reported as grades 5-8, as the state does; the data files keep grades 5-7 as a check (4.5 ahead to 6.8 behind).
