# Staffing changes and the math decline

*Part of [Croton-Harmon academic performance](../README.md). The findings are in the [main report](../reports/academic-performance-report.md).*

Could hirings, departures or position changes explain why Croton-Harmon fell behind low-need districts in math?

**Answer:** no staffing change found in the public record explains it. The elementary drop in spring 2023 was in 3rd grade math only and had largely recovered a year later. At the middle school, the October 2025 principal change and the reworked grades 5-8 math curriculum fit the timing of the 2026 drop, which is not evidence that either caused it. Teacher turnover was close to the typical low-need district's, though CET had a somewhat higher share of inexperienced teachers. The main report has a short summary, in [No staffing change we found explains the math decline](../reports/academic-performance-report.md#no-staffing-change-we-found-explains-the-math-decline).

| File | What it is |
|---|---|
| `staffing-report.md` | The written report. |
| `staffing_checks.ipynb` | Reproduces the report's test-score, turnover, teacher-experience and class-size figures. Downloads several GB; needs `mdbtools` |
| `charts/charts.ipynb` | Draws the four charts in `charts/images/` for the write-up (math gaps with the staffing timeline, 3rd grade 2023, turnover, inexperienced teachers). Runs from committed CSVs |
| `data/appointments_and_departures_by_school.csv` | New permanent teachers by school and year, June 2020 to August 2026, counted by hand from board votes. No teachers' names, by design. Leaves out leave replacements, part-time renewals, counselors and administrators |
| `data/changes_by_grade.csv` | Croton's year-to-year change against every low-need district |
| `data/math_gap_by_year.csv` | Croton's math gap with low-need districts, by grade band and for the class that was in 3rd grade in 2023 |
| `data/teacher_turnover.csv` | Teacher turnover, Croton and the low-need median, 2018-2025 |
| `data/teacher_experience_by_school.csv` | Inexperienced and out-of-certification teachers by school, 2022-2025 |
| `data/math_class_size.csv` | Average math class size, grades 3-8, 2019-2025 |

**Limits**
- The hand count can't be re-run from a download. The votes are in the district's [BoardDocs agendas](https://go.boarddocs.com/ny/chufsd/Board.nsf/Public).
- Seven items from the July 16 and September 3, 2026 meetings (non-instructional, coaching, mentor and co-curricular), and every meeting from September 17, 2026 on, were not read.
- Reassignments between grades or subjects need no board vote, and some retirements were recorded without a subject.
- Turnover is published for the district, not by school.

**Reproduce.** After `pipenv sync`, from the repository root: `pipenv run jupyter nbconvert --to notebook --execute --inplace staffing/staffing_checks.ipynb` (downloads several GB into a local cache; needs `mdbtools`), then the same for `staffing/charts/charts.ipynb`, which runs from the committed CSVs. The hand count in `data/appointments_and_departures_by_school.csv` is the one input that can't be re-run.

**Sources:** BoardDocs personnel votes; NYSED Student and Educator databases (2018-2025) and School Report Card databases (2023 and 2025, which each cover two years); [croton.news](https://croton.news) transcripts.
