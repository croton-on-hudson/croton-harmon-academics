# Algebra I: the grade 8 adjustment, and results by economic status

*Part of [Croton-Harmon academic performance](../../README.md). The findings are in the [Algebra I write-up](../../algebra/algebra-report.md), with a summary in the [main report](../../reports/academic-performance-report.md#algebra-i-testing-inflates-crotons-grade-8-math-lead).*

Kept apart from `../analysis.ipynb` on purpose. The main report uses its results in the "Algebra I testing inflates Croton’s grade 8 math lead" section and Chart 6; the headline math figures elsewhere in the report are unadjusted.

**Result:** Chart 6 of the main report (Chart 1 of the Algebra I write-up) and the table in the write-up show how Croton's grades 3-8 math lead changes when its 8th graders are counted the way other districts' are (folding in students who take only the Algebra I Regents, or leaving out grade 8).

`analysis_algebra.ipynb` starts with an earlier copy (December 21, 2026) of sections 1-7 of `../analysis.ipynb`, which have since changed there, plus section 8, the adjustment. Run it from this folder: it reads `../data/` and writes only `algebra_adjustment.csv`.

`algebra1_by_income.ipynb` compares Croton's economically disadvantaged and other students on the Algebra I Regents with the same groups in low-need districts (2022-2026; Croton alone from 2021), and follows PVC's disadvantaged 8th graders under Algebra for All. It reads `../data/raw_extracts/`, `../data/full_extracts/` and the low-need district list in `../../initiatives/data/district_grades_2022_2026.csv.gz`, and writes nothing.

Inputs for `analysis_algebra.ipynb`: `../data/region_tidy.csv` (NYSED "Annual EM MATH" tables, including the Combined7Math, Combined8Math and RegentsMath8 rows, SRC2022-SRC2026), built by `../build_data.ipynb`.
`algebra_adjustment.csv`: Croton-Harmon minus each comparison group, 2022-2026, under five measures.
Croton-Harmon 2023-24 combined grade 8 counts are suppressed by NYSED; they are estimated from the grade 8 test plus 2-3 Regents-only students counted as proficient (max error about 2.5 points in grade 8).
