# Why so few Croton students take the Algebra II Regents (Dec 21, 2026)

Sources (all public):
- NYSED graduation researcher file 2024-25: https://data.nysed.gov/files/gradrate/24-25/gradrate.zip
  (table GRAD_RATE_AND_OUTCOMES_2025, 2021 Total Cohort - 4 Year Outcome, BOCES_CODE 4890) -> pnw_advanced_designation_class2025.csv
- Croton Advanced Designation 2016-2025: ../../croton-data/csv/graduation.csv
- Old CHHS report cards: https://data.nysed.gov/files/reportcards/archive/2010-11/CIR-2011-660202030003.pdf ,
  https://data.nysed.gov/files/reportcards/archive/2011-12/RC-2012-660202030003.pdf
- Regents takers by district: ../data/region_tidy.csv
- Board work session Nov 21, 2024 (croton.news transcript): https://www.youtube.com/watch?v=HAT-jdNYwlY&t=4777s , &t=5239s , &t=5503s
- NYSED math diploma rules: https://nysed.gov/curriculum-instruction/regents-diploma-requirements-mathematics

## 8th-grade Algebra I share (Algebra for All comparison)
- grade8_algebra1_share.py -> grade8_algebra1_share_pnw.csv, middle_school_algebra1_takers.csv
- Inputs: NYSED SRC 2023-2026 Access files ("Annual Regents Exams", "Annual EM MATH"), exported with mdb-export to /tmp/reg{year}.csv and /tmp/math{year}.csv (see ../extract.sh for download URLs).
- Share = Algebra I Regents takers at non-high-school buildings / district Combined8Math tested. Over 100% = 7th graders or retakes included.
- EdTrust-NY statewide figure: https://www.chalkbeat.org/newyork/2026/04/23/ny-schools-algebra-1-access-in-eighth-grade-reveals-equity-gap/
- Chappaqua program: https://www.chappaquaschools.org/departments/ci/academics/math/algebra-8
