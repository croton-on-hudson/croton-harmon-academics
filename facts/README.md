# Facts and claims tracker

*Part of [Croton-Harmon academic performance](../README.md).*

Every key data point in the write-ups, and every district claim, is tracked as one issue on the [project board](https://github.com/orgs/croton-on-hudson/projects/3). The files here are the source of truth. The board is generated from them.

## Files

- `facts.csv`: one row per atomic fact (one number or finding about one school, grade, test or group). Started with the main report's Bottom line; more are added section by section.
- `claim_tags.csv`: for each claim in [`../claims/claims_v3.csv`](../claims/claims_v3.csv), its board ID, a standard verdict category (mapped by hand from the full verdict in [`../trend-adjusted/claims_verdicts.csv`](../trend-adjusted/claims_verdicts.csv)) and its tags.
- [`../scripts/sync_board.py`](../scripts/sync_board.py): turns these CSVs into issues, fields and labels.

## How to change a fact or claim

1. Edit the CSV, never the board or the issue text. The next sync overwrites both. Comments on issues are kept.
2. Run `python3 scripts/sync_board.py validate` to check your values.
3. Commit and push to main. A [GitHub Action](../.github/workflows/sync-board.yml) syncs the board, using the repository secret `PROJECT_TOKEN` (a token with the `repo` and `project` scopes). To sync by hand: `python3 scripts/sync_board.py sync --dry-run`, then without `--dry-run`. In a fork, run only `validate`: the board belongs to the croton-on-hudson organization, and only this repository's Action can update it.

When a fact is checked against its source, record it with `python3 scripts/sync_board.py stamp ID --status Verified` (or `"Needs correction"`, `"Cannot verify"`, `Disputed`, with `--note`). The stamp stores a fingerprint of what was checked. If the statement, value or source changes later, the board shows **Needs recheck** until it's checked again.

To remove a fact, delete its row. Its issue is closed, not deleted.

## IDs

`F-{school}-{test}-{nn}` for facts and `C-{school}-{test}-{claim #}` for claims. For example, `F-PVC-MATH-01` and `C-DIST-ELAMATH-31` (claim 31 in `claims_v3.csv`, cited as [31] in the report).

- **School:** `CET`, `PVC`, `CHHS`, `DIST` (district-wide), `NY` (state or national context), `COMM` (the community: income and residents).
- **Test or topic:** `ELA`, `MATH`, `ELAMATH` (grades 3-8 tests); `ALG1`, `ALG2`, `GEOM`, `ENG`, `GLOB`, `USH`, `CHEM`, `PHYS`, `ESCI`, `LE` (single Regents exams); `REG` (several Regents); `ADV` (Advanced Designation diplomas); `SCI` (science, including the grade 5 and 8 tests; F-PVC-SCI-01 is about Living Environment, which also has `LE`); `AP`; `NAEP`; `GRAD` (graduation rates); `COH` (one class followed over years); `PART` and `OPT` (who sits the tests, and who is left untested); `POV` (economically disadvantaged share); `SWD` (students with disabilities); `WLTH` (income and wealth); `AWRD` (awards and rankings); `COLL` (college admissions); `PROF` (the high school profile sent to colleges, compared with other districts' profiles); `TEST` (test changes); `REAP` (the superintendent's reappointment); `CLAIM` (counts of claims and verdicts); `OTHR`.
- `ELAMATH`, `AWRD` and `OTHR` appear only in claim IDs so far.

An ID never changes once given, even if a tag is later corrected. The fields and labels are what to filter on.

## Columns

| Column | Board field | Values |
|---|---|---|
| `status` | Status | To check, Verified, Needs correction, Cannot verify, Disputed. *Needs recheck* is set automatically |
| `verdict_category` (claims) | Verdict | Accurate, Accurate but missing context, Partly true, Overstated, Understated, Misleading, Not supported, False, Cannot verify, No checkable claim |
| `measure` | Measure | Grades 3-8 proficiency, Level 4 (top scores), Regents pass rate, Regents mastery, AP, NAEP, Income and wealth, ... |
| `subject`, `exam`, `school`, `grades`, `student_group`, `compared_with` | same names | see `SELECT` in the sync script |
| `statement_type` (facts) | Statement type | One-year level, Trend, Gap, Change in gap (trend-adjusted), Rank, Count, Cohort, Context |
| `direction` (facts) | Direction | Croton gained, Croton lost, No real change, n/a |
| `first_year`, `last_year` | First year, Last year | school years by their spring (2026 = 2025-26) |
| `source`, `computed_in` | Source, Computed in | public source; repo file that computes it |
| `topics` | `topic:` labels | several allowed, separated by `;`: covid, statewide-rise, test-changes, algebra-for-all, ap-scoring-change, wealth, staffing, ... |
| `appears_in` | `in:` labels | report, catalog, initiatives, wealth, staffing, reappointment, sex, courses, spending, ap, disadvantaged, algebra, high-school, grades-3-8, national, preface, vision-map, meetings, arts |
| `related_claims` (facts) | links in the issue | claim numbers, separated by `;` |

The catalog and report use a shorter verdict scale: *Holds* = Accurate, Accurate but missing context or Understated (true, and if anything too modest); *Partly true* = Partly true; *Overstated* = Overstated (the catalog lists it separately; the report groups it with Misleading); *Misleading* = Misleading; *False* = False; *Can't verify* = Not supported or Cannot verify. The report's count of claims that were "misleading or false" is the number of claims it discusses whose `verdict_category` is Misleading, Overstated or False (fact F-COMM-CLAIM-01).

`grades` takes one value, or several separated by `;` for a fact about grades reported separately ("3;4"). Labels such as `grade:3` and `school:PVC` are worked out from these columns.

Teachers are never named. A teacher's claim shows "Teacher" as the speaker.
