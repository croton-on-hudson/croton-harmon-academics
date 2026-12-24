# School spending

*Part of [Croton-Harmon academic performance](../README.md). The summary is in the [main report](../reports/academic-performance-report.md#school-spending-an-average-tax-burden-but-less-spent-per-pupil).*

How Croton-Harmon's school spending and tax burden compare with other low-need districts, where the money goes, what the debt pays for, how administration compares with districts of a similar size and office by office, and whether spending is linked to test results.

| File | What it is |
|---|---|
| `spending-report.md` | The written report, with the full breakdowns behind the main report's short school spending section. |

The analysis, tables and charts live with the main report, because the main report's spending section and its expected-score models share them:

- [`../reports/expected_standing.ipynb`](../reports/expected_standing.ipynb), sections 2g, 5c-5k, 7 and 8, computes every figure and draws the three charts (`../reports/charts/images/f16_spending_vs_low_need.png`, `f17_spending_trend.png`, `f18_admin_vs_teachers.png`).
- Its tables are in [`../reports/charts/data/`](../reports/charts/data/): `district_fiscal.csv`, `spending_trend.csv`, `spending_by_category.csv`, `property_and_aid.csv`, `tax_levy_vs_limit.csv`, `admin_pay.csv`, `admin_vs_teachers.csv`, `admin_by_size.csv` and `admin_by_office.csv` (described in [`../reports/README.md`](../reports/README.md)).
- The district's financial statements and note official statement used for its debt are in [`../croton-data/debt_docs/`](../croton-data/debt_docs/README.md).

**Limits**
- These are comparisons across districts, not causes. Spending partly follows need.
- The fiscal profiles record spending by function (mostly salaries); benefits are recorded separately and allocated by NYSED in proportion to salaries.
- The state comptroller's office-level figures match the fiscal profile's board and central administration total exactly, but not its curriculum development and supervision line, so the two sources are not combined.
- The comptroller's files use their own district codes; districts are matched to NYSED's by name and county, four of them by hand (listed in the notebook, section 5k).

**Reproduce.** After `pipenv sync`, from the repository root: `pipenv run jupyter nbconvert --to notebook --execute --inplace reports/expected_standing.ipynb` (step 23 of the [root README](../README.md); it needs the earlier steps it lists, and downloads the NYSED fiscal, tax report card and administrative compensation files and the comptroller's school district file, about 110 MB, into `../croton-data/nysed_cache/` when missing).

**Sources:** [NYSED School District Fiscal Profiles](https://www.nysed.gov/fiscal-analysis-research/school-district-fiscal-profiles), 2014-15 to 2024-25; [NYSED Property Tax Report Cards](https://www.p12.nysed.gov/mgtserv/propertytax/), 2014-15 to 2026-27; [NYSED administrative compensation data](https://www.p12.nysed.gov/mgtserv/admincomp/), 2018-19 to 2026-27; the [Office of the State Comptroller's Financial Data for Local Governments](https://wwe1.osc.state.ny.us/localgov/findata/financial-data-for-local-governments.cfm), school districts, 2024-25; Croton-Harmon UFSD's audited financial statements and note official statement; board meeting videos, linked in the report. All are listed in [`../sources_other.csv`](../sources_other.csv).
