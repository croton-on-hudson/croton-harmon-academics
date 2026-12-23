# Separate attempt: Algebra I adjustment for grade 7-8 math

*Part of [Croton-Harmon academic performance](../../README.md). The findings are in the [main report](../../reports/academic-performance-report.md).*

Kept apart from `../analysis.ipynb` on purpose. The main report uses its results in the "Algebra I testing inflates Croton’s grade 8 math lead" section and Chart 4; the headline math figures elsewhere in the report are unadjusted.

**Result:** Chart 4 and the table below it, in the report's section "Algebra I testing inflates Croton’s grade 8 math lead", show how Croton's grades 3-8 math lead changes when its 8th graders are counted the way other districts' are (folding in students who take only the Algebra I Regents, or leaving out grade 8).

`analysis_algebra.ipynb` is a copy of `../analysis.ipynb` (the main analysis) plus section 8, the adjustment. Run it from this folder: it reads `../data/` and writes only `algebra_adjustment.csv`.

Inputs: `../data/region_tidy.csv` (NYSED "Annual EM MATH" tables, including the Combined7Math, Combined8Math and RegentsMath8 rows, SRC2022-SRC2026), built by `../build_data.ipynb`.
`algebra_adjustment.csv`: Croton-Harmon minus each comparison group, 2022-2026, under five measures.
Croton-Harmon 2023-24 combined grade 8 counts are suppressed by NYSED; they are estimated from the grade 8 test plus 2-3 Regents-only students counted as proficient (max error about 2.5 points in grade 8).
