# Why so few Croton students take the Algebra II Regents (December 21, 2026)

*Part of [Croton-Harmon academic performance](../../README.md). The findings are in the [main report](../../reports/academic-performance-report.md).*

**Answer so far.** Croton stopped giving the state Algebra II exam around 2016, as the state replaced the old Algebra 2/Trigonometry Regents (last given in January 2017) with the new Algebra II exam, and still teaches the course without it. Advanced Designation can also be earned with NYSED-approved alternatives such as a 3 or higher on AP Calculus ([list](https://www.nysed.gov/sites/default/files/programs/state-assessment/approved-alternative-examinations.pdf)), but Croton's rate has stayed near zero. Most other PNW BOCES districts do the same: 10 of the other 16 with a high school had 0-1% Advanced Designation in the class of 2025. Nobody has said publicly why. Details are in the main report under "Why almost no one earns Advanced Designation".

Sources (all public):
- NYSED graduation researcher file 2024-25: https://data.nysed.gov/files/gradrate/24-25/gradrate.zip
  (table GRAD_RATE_AND_OUTCOMES_2025, 2021 Total Cohort - 4 Year Outcome, BOCES_CODE 4890) -> pnw_advanced_designation_class2025.csv, filtered by hand from that table (no notebook makes it)
- Croton Advanced Designation 2016-2025: ../../croton-data/csv/graduation.csv
- Old CHHS report cards: https://data.nysed.gov/files/reportcards/archive/2010-11/CIR-2011-660202030003.pdf ,
  https://data.nysed.gov/files/reportcards/archive/2011-12/RC-2012-660202030003.pdf
- Regents takers by district: ../data/region_tidy.csv
- Board work session November 21, 2024 (croton.news transcript): https://www.youtube.com/watch?v=HAT-jdNYwlY&t=4777s , &t=5239s , &t=5503s
- NYSED diploma rules: https://www.nysed.gov/standards-instruction/graduation-requirements ; approved alternatives: https://www.nysed.gov/sites/default/files/programs/state-assessment/approved-alternative-examinations.pdf ; transition memo: https://www.nysed.gov/memo/state-assessment/transition-regents-examination-algebra-ii

**Reproduce.** `pipenv run jupyter nbconvert --to notebook --execute --inplace trend-adjusted/algebra2-question/grade8_algebra1_share.ipynb` (needs the full extracts from root README step 2). The class-of-2025 table is filtered by hand as described above.

## 8th-grade Algebra I share (Algebra for All comparison)
The district table appears in [`../../algebra/algebra-report.md`](../../algebra/algebra-report.md).
- `grade8_algebra1_share.ipynb` -> grade8_algebra1_share_pnw.csv, middle_school_algebra1_takers.csv
- Inputs: the full NYSED "Annual Regents Exams" and "Annual EM MATH" tables for 2023-2026, made by step 1 of `../build_data.ipynb`.
- Share = Algebra I Regents takers at non-high-school buildings / district Combined8Math tested. Over 100% = 7th graders or retakes included.
- EdTrust-NY statewide figure: https://www.chalkbeat.org/newyork/2026/04/23/ny-schools-algebra-1-access-in-eighth-grade-reveals-equity-gap/
- Chappaqua program: https://www.chappaquaschools.org/departments/ci/academics/math/algebra-8
