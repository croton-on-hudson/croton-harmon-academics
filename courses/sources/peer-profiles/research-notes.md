# What ten school profiles tell colleges about the top of the class

*Working evidence (page-cited quotes) for two sections of the [course guide](../../README.md): [How Croton's profile compares with nearby low-need districts](../../README.md#how-crotons-profile-compares-with-nearby-low-need-districts) and [Can a college pick out Croton's strongest students?](../../README.md#can-a-college-pick-out-crotons-strongest-students). Compiled and corrected December 23, 2026. The counts are recomputed in [`school_profiles.ipynb`](../../school_profiles.ipynb) from [`school_profiles.csv`](../../school_profiles.csv); where this file and the guide differ, the guide is current.*


Croton-Harmon HS is compared with the 9 low-need PNW BOCES peer high schools whose public profiles report an SAT mean: Horace Greeley, Briarcliff, John Jay (Katonah-Lewisboro), Fox Lane (Bedford), Yorktown, Hendrick Hudson, Somers, North Salem and Brewster. Excluded: Putnam Valley (its profile reports no SAT; its evidence is still in section 3, because the profile counts use it), Haldane (the only public profile is 2020-21) and Mahopac (no profile found).

The profiles are in `courses/sources/` and `courses/sources/peer-profiles/`. Text came from `pdftotext -layout`, and the key pages were checked as images. Greeley's profile is a Canva web page: page 1 is a PDF and pages 2-4 are PNG screenshots. Page numbers are PDF pages, or PNG pages for Greeley. Staff names are left out on purpose.

Profile years: 2026-27 for all except John Jay and North Salem (2025-26).

## 1. SAT means, sorted high to low

| School | SAT mean (EBRW / Math) | Class or year covered | Number tested | Gap from Croton's 1263 | ACT composite (n) |
|---|---|---|---|---|---|
| Horace Greeley | 1363 (672 / 691) | Class of 2027 | not given | +100 | 30 (n not given) |
| Briarcliff | about 1321 (657 / 664) | 2025-26 school year | not given; bands sum to 125 | +58 | 28.6 (n not given) |
| **Croton-Harmon** | **1263 (632 / 632)** | **Class of 2026** | **not given** | **0** | **27 (n not given)** |
| John Jay | 1221 (618 / 603) | Class of 2025 | 104 | −42 | 28 (Class of 2024, n=61) |
| Fox Lane | 1210 (sections not given) | Class of 2026 | 198 | −53 | 30 (n=28) |
| Yorktown | 1187 (593 / 594) | Class of 2026 | 190 | −76 | 27 (n=25) |
| Hendrick Hudson | about 1181 (594 / 587) | 2026 | 101 | −82 | not given |
| Somers | about 1172 (592 / 580) | "2026 Admissions Testing Program (Class of 2027)" | 105 | −91 | 26 (n=27) |
| North Salem | 1166 (586 / 581) | Class of 2025 | not given ("each senior's most recent score") | −97 | not given |
| Brewster | about 1106 (560 / 546) | Class of 2026 | 123 | −157 | 22.8 (n=11) |

"About" means the two section means were added here; the profile gives no total. Fox Lane also gives 1156 for the Class of 2027 (n=147, "as of August 2026"). Croton's sections add to 1264, not 1263, probably because of rounding. Classes and years differ, and Greeley's and Somers' figures cover juniors, so the gaps are rough.

## 2. Comparison tables (schools in SAT order)

### 2a. GPA, distribution, rank

| School | GPA type and scale | Granularity | Computed | Distribution | Top of class findable? | Rank / top-of-class |
|---|---|---|---|---|---|---|
| Greeley | Weighted (AP and IB +0.4); 4.0 scale converted from numeric % in 0.1 steps | 1 point of average ≈ 0.1 GPA | 6 semesters | **Yes**: % of class at each 0.1 GPA from 3.6 to 4.1, wider bands below, Class of 2027, 237 seniors | Yes: 4.1 = top 12%; 4.0+ = 31% | No rank; **17 valedictorians** (all final grades 4.0); Summa/Magna/Cum Laude at set GPAs |
| Briarcliff | Weighted (AP/SUNY/SUPA ×1.10, Honors ×1.05), numeric | Numeric | 6 semesters | Yes: 5 weighted bands, counts and % | Weakly: top band (98+) = 28% | No rank |
| **Croton** | **Unweighted only; letter points (A+ 4.3333 ... F 0)** | **11 letter steps (93-97 all = 4.0)** | **End of junior year; includes 8th-grade HS courses** | **Not given** | **No** | **No rank; nothing on top of class** |
| John Jay | Weighted (+5 AP/honors), numeric | 4 decimals | End of junior year | Yes: weighted quintiles with cut-points (n=215) | Top 20% only (96.0+) | No rank |
| Fox Lane | Weighted (+10 H/AP) **and** unweighted, numeric | Numeric | End of 11th grade | Yes: both, 5-point bands, counts and % | Yes: unweighted 95+ = 6%; weighted 100+ = 1%, 95+ = 17% | No rank |
| Yorktown | Weighted (+5 honors/AP/college) and unweighted | Numeric (letter key shown) | not stated | Not given | No | No rank since Class of 2022 |
| Hendrick Hudson | Weighted (AP/college ×1.06, honors ×1.04) and unweighted | Numeric, 3 decimals | not stated | **Weighted deciles with ranges** (Class of 2027) | **Yes: top 10% = 96.066-101.545** | No individual rank; deciles given |
| Somers | Weighted (+6 AP/IB, +3 honors/DE) and unweighted; moving to A-F letters from Sept 2026 | Numeric through June 2026 | not stated | Yes: unweighted, by letter band, counts (n=198) | Yes: A+ (97-100) = 22 of 198 (11%) | Not ranked |
| North Salem | Transcript unweighted; weighted GPA (AP 5%, Honors 4%, Regents 2%) | Numeric | End of junior year | Yes: 3-year GPA bands, counts and % (Class of 2026) | Yes: 100+ = 8%; 98+ = 16% | Does not rank |
| Brewster | Weighted for "rank purposes" (AP/DE ×1.08, Honors/Adv ×1.04); transcript shows unweighted course averages | Numeric | Weighted average after 6th semester | Not given | No | "All students are included in class standing" (rank computed?), but no rank data |

### 2b. Course levels and AP

| School | Course levels shown | Grade-by-grade path / when APs open | Caps, prerequisites, access | AP results | AP exam required |
|---|---|---|---|---|---|
| Greeley | AP and IB weighted; dual enrollment list | "Students may start taking APs in 11th grade" (except Music Theory, Chinese); LIFE School IB-CP junior/senior grid; "Multivariable Calculus is the highest level math course" | Not given | **None**; enrollment by AP course (chart) and "557 students took 1,795 exams" | not stated |
| Briarcliff | Every course marked AP / college / honors / Regents | No | Not given | Overall: 614 exams, 95% 3+ | not stated |
| **Croton** | **No honors classes; Honors designation possible in Eng 9, Eng 10, Global I; AP and SUNY lists** | **No** | **Not given** | **None (only "AP Platinum" in '24 and '25)** | **Yes, unless taking the SUNY version** |
| John Jay | AP, Honors, College Prep; math grouped CP/honors | Partly (junior/senior AP choices; Pre-AP Bio for all 9th graders) | Open enrollment for AP exams | By subject: exams and % 3+; no overall % (about 84% as computed here) | Open enrollment |
| Fox Lane | AP / H / R / A,B codes | **Yes**: grade 9-12 honors/AP map; APs from grade 10 | Teacher recommendation with parent override; science APs in 11th only if doubled | By subject: n, % 3+, mean; overall 91% 3+ | not stated |
| Yorktown | Honors English 9-10; honors and accelerated math at each grade; all sciences at honors | Partly: SS APs "starting junior year"; AP Eng Lang for juniors, Lit for seniors | AP math "to eligible students" | Students tested by subject; overall 92% 3+ (498 exams) | not stated |
| Hendrick Hudson | Level 3 (AP/CLC), Level 2 (H), Level 1 marked on transcript | No | "increased access to AP courses" | Students tested by subject; 90% 3+; AP Scholar tiers; 1 Capstone Diploma | not stated |
| Somers | Honors, AP, IB, DE lists | No (honors in English and SS for grades 9-10) | "Entrance into AP classes is non-restrictive" with advisement | Overall distribution: 13% 5s, 32% 4s, 32% 3s; IB distribution | **Yes** |
| North Salem | Honors and AP listed by subject | APs from grade 10 | Not given | By subject: % 3+; overall 24% 5s, 62% 4+, 91% 3+ | not stated |
| Brewster | Advanced/Honors and AP/DE grid with **grade levels for each course** | **Yes** (grade shown for each weighted course) | Minimum 6.5 credits a year (5.5 for seniors) | Overall: 383 tests, 78% 3+ | **Yes** |

### 2c. Research, honors, outcomes, other

| School | Dual enrollment | Research programs (detail?) | Individual honors reported | Outcomes | Other |
|---|---|---|---|---|---|
| Greeley | 8 courses | AP Seminar and Research; IB CP Reflective Project (described) | NM: 38 commended, 12 semifinalists, 12 finalists, 5 recipients; 17 valedictorians; cum laude tiers | 99% higher ed; matriculation list | "most students take English, Social Studies, Math, Science and World Language through their senior year" |
| Briarcliff | About 42 SUNY/SUPA listings | Science Research 10-12, AP Capstone (named only) | NM: 1 winner, 5 finalists, 11 commended | 98% matriculated; acceptances, attending in bold | Limit of 2 teacher recommendations |
| **Croton** | **10 SUNY (4 WCC, 6 Albany), each mapped to its college course title** | **SUNY Science Research 2, 3 (named only); CHOOSE described** | **None** | **93% college; acceptances, attending in bold; state map** | **Regents off transcript; interdisciplinary courses** |
| John Jay | None listed | **Science and Humanities Research described, with awards** | Program awards only | 97% higher ed; attended list | — |
| Fox Lane | 15 | Science Research (named); AP Seminar results | 52 Seal of Biliteracy; 195 AP Scholars | 93% college; public/private split | Regents off transcript unless requested |
| Yorktown | SUPA and college courses named in the curriculum text | Science Research elective (named) | NM: 5 finalists, 8 commended; 20 Seal of Biliteracy | 80% 4-yr; "majority of colleges accepting" list | Community service hours noted on transcript |
| Hendrick Hudson | 11 courses plus PLTW | Science Research (SUNY Albany, named) | 1 NM semifinalist, 3 commended; 18 Civic, 19 Biliteracy seals; AP Scholar tiers | 83% continued; attended list | Regents on transcript |
| Somers | About 14 (RIT PLTW, SUPA, WCC, SUNY Albany) | Science Research program (grade 10 and DE); 17 GENIUS Olympiad winners; IB | 21 IB Diplomas; 52 AP Scholars; 27 Biliteracy, 14 Civic seals | 90% 4-yr; matriculation list 2023-26 | Discipline not disclosed |
| North Salem | SUNY French and Spanish | **Science Research described** (3 years, mentor) | 46 AP Scholars by tier; 7 Biliteracy, 54 Civic seals; 13% Regents with Honors | 87% college; attended list 2023-25 | Regents highest score shown |
| Brewster | Manhattanville, SUPA, SUNY Albany, WCC (grid) | SUNY Science Research (named); Senior Success Projects | 85 AP Scholars by tier; 52 Biliteracy, 39 Civic seals | 72% 4-yr; matriculation list | Minimum course load stated |

## 3. Per-school evidence

### Croton-Harmon HS, 2026-27 (`courses/sources/CHHS-school-profile-2026-27.pdf`)

**1. GPA reporting (p. 1).** "Grades range from A+—F; D is passing. Courses are not weighted in calculating GPAs. ... All subjects except Phys. Ed. and CHOOSE are included in the calculation of the GPA. Only courses taken at Croton-Harmon High School are factored into GPA. GPAs are computed at the end of the junior year (6 semesters), and include high school courses taken in eighth grade and grades for repeated courses." Scale: A+ 98-100 = 4.3333; A 93-97 = 4; A- 90-92 = 3.6667; B+ 87-89 = 3.3333; B 83-86 = 3; B- 80-82 = 2.6667; C+ 77-79 = 2.3333; C 73-76 = 2; C- 70-72 = 1.6667; D 65-69 = 1; F below 65 = 0. Also: "Starting in the 2025-26 school year, CHHS is using rolling gradebooks."
- Note: GPA points come from the letter, so a 93 and a 97 earn the same 4.0. Only the A+ band (98-100) rewards the very top. Peers average numeric grades, which keeps the 93-vs-97 difference.

**2. GPA distribution.** Not given (in either year).

**3. Rank.** "We do not rank." (p. 1). No valedictorian or top-of-class information.

**4. Course levels (p. 2).** "Honors Courses: Although we do not offer specific honors classes, any student has the option of completing additional rigorous coursework to earn an Honors designation on the transcript in the following courses English 9, English 10, Global History and Geography I." Not given: a level for any other course, a grade-by-grade map, AP grade levels, AP prerequisites or caps.

**5. AP (p. 2).** List of 20: Biology; Business & Personal Finance (starting '26-'27); Calculus AB; Calculus BC; Chemistry; Computer Science A; English Language; English Literature; Environmental Science; French Language and Culture; Macroeconomics; Physics I; Physics C: Mechanics; Psychology (starting '26-'27); Spanish Language and Culture; Statistics; Studio Art: Drawing, 2D Design, 3D Design; World History. Requirement: "Students who enroll in an AP course are required to take the AP exam in May, unless the course is also offered as dual enrollment and students are opting for college credit." Results: none. Enrollment: none. AP Scholars: none. School-level claim only (p. 1): "For the past two year ('24 & '25), CHHS has been one of the few schools in the region to earn the AP Platinum award, the highest award from the College Board Honor Roll program."

**6. Dual enrollment and research (p. 2).** "Dual Enrollment Opportunities for College Credit (Some of these courses are co-seated with AP courses and will reflect 'SUNY/AP' in our course titles)". SUNY WCC: SUNY/AP Physics I, SUNY/AP Statistics, SUNY Precalculus, SUNY/AP Biology. SUNY Albany: SUNY/AP Calculus AB, SUNY/AP Calculus BC, SUNY American History, SUNY Public Policy, SUNY Science Research 2 ("Intermed Science Research & Intermed Methods of Research"), SUNY Science Research 3 ("Adv Science Research & Adv Methods of Research"). Science Research is a course title only, with no description, outcomes or awards. CHOOSE (p. 3): "students spend their last four weeks of high school participating in full time internships ... keep a daily journal ... complete a research project ... culminates in a presentation ... Students earn a P/F grade on their transcript if participating." "Generally, at least 90% of the senior class participates."
- Interdisciplinary courses (p. 2): Bioethics; History through Literature; Connections: Maps, Stories and Timelines; Quantitative Patterns in Physical Systems; Conservation Civics; Graphic Novels; Storytelling; Video Production 3 and Journalism. These are described by credit and grade, not by level.
- VHS Learning (p. 2): online courses for grades 11-12 "in subjects that are not offered at our school."

**7. Individual honors.** Not given. The only mention is the NHS entry rule (p. 2): "To be inducted into our National Honor Society chapter, students need a minimum of 40 hours of service by February of their junior year." No National Merit, Seals, AP Scholars or competitions.

**8. Test scores (p. 3).** "Standardized Test Results Class of 2026: ACT Composite Mean - 27; SAT Reasoning Mean Score - 1263; Evidence Based Reading and Writing - 632 Math - 632". Number tested: not given. Distribution: not given. (632 + 632 = 1264, not 1263; probably rounding.)

**9. Outcomes (p. 3-4).** "Class of 2026 Post Graduation Plans: 93% attend college; 128 Graduates; 87% 4 year college; 6% 2 year college; 7% employment/other". A map of attending colleges by state (57 NY). "College Acceptances for Class of 2026: Attending colleges listed in bold" (p. 4). No counts per college.

**10. Other (p. 1).** "As of the 2026-27 school year, Regents exams no longer appear on student transcripts. Colleges should contact counseling office if exam score(s) are needed for placement purposes." "Regents exams are not factored into the final average of the course."

**Changes from the 2025-26 profile (`CHHS-school-profile-2025-26.pdf`):**
- Dropped: an Honors designation in **English 11** (2025-26 p. 2 listed "English 9, English 10, English 11, Global History and Geography I"). Also dropped: "If a Regents exam is retaken, only the highest score is reported on the transcript" (2025-26 p. 1), which the 2026-27 policy of leaving Regents off the transcript replaces; Tiger Tuesdays; and the interdisciplinary-mission paragraph.
- Added in 2026-27: SAT and ACT means (2025-26 had **no test scores**), the AP Platinum sentence, AP Business & Personal Finance and AP Psychology, CHOOSE left out of GPA, Regents left off transcripts.
- Changed: average service hours went from 163 to 86 per student. AP World History is listed as "World History: Modern" in 2025-26.
- Neither year has a GPA distribution, AP results, honors counts or numbers tested.

### Briarcliff HS, 2026-27 (`peer-profiles/briarcliff-2026-27.pdf`)

**1. GPA (p. 2).** "The grade point average reported by Briarcliff High School is a three-year cumulative average for the student's first three years (six semesters) of high school. The grade point average is weighted. AP, SUNY, and SUPA courses carry a weight of 1.10. Honors courses carry a weight of 1.05. Science Research is weighted 1.10 (grades 11 and 12) and 1.05 (grade 10)." Letter key: A+ 98-100, A 94-97, A- 90-93, ... D- 65, F 64 and below; "passing grade is 65". The GPA is a numeric average; no 4-point equivalents are given.

**2. Distribution (p. 2).** "Weighted Grade Distribution – Class of 2027": 104.05-98.00: 33 (28%); 97.99-90.00: 54 (46%); 89.99-80.00: 26 (22%); 79.99-70.00: 3 (3%); below 70.00: 1 (1%). Total 117, which matches "117 students in the Class of 2027". It is weighted only, and the top band holds 28%, so the top 5-10% can't be located.

**3. Rank.** "Briarcliff High School does not rank." (p. 2)

**4. Levels (p. 3).** "Briarcliff High School offers Advanced Placement, college, honors, and Regents level courses as indicated below". The full course list marks each level (e.g. "Geometry Regents Honors", "College Pre-Calculus Honors (SUNY)*", "AP Calculus BC (SUNY)*"). Not given: grade levels for APs, a pathway map, caps or prerequisites.

**5. AP (p. 2-3).** "In May 2026, 244 students sat for 614 exams in 29 subject areas. 95% of all test scores were equal to or greater than 3." No per-subject results, mean or AP Scholar count. AP titles in the course list include CS Principles, CS A, Eng Lang, Eng Lit, Capstone Seminar and Research, Calc AB/BC, Statistics, Biology, Chemistry, Physics I/II, Env Sci, European History, World History, US History, Macro, US Gov, Music Theory, Art & Design 2-D, French, Latin and Spanish. AP exam requirement: not stated.

**6. Dual enrollment and research (p. 3).** About 42 SUNY/SUPA course listings are marked *: "*SUNY/SUPA courses provide students with the academic challenges of college-level curriculum. Upon successful completion ... students will receive college credit from the State University of New York or Syracuse University for the courses in which they have enrolled and for which they paid." Research: "Science Research 10", "College Science Research 11 (SUNY)*", "College Science Research 12 (SUNY)*", "AP Capstone Seminar", "AP Capstone Research". These are named only, with weights given in the GPA section and no description. "Senior Internship" and "BOCES Career/Tech Program" are also listed.

**7. Individual honors (p. 2).** "There was 1 National Merit Scholarship Winner"; "There were 5 National Merit Scholar Finalists"; "An additional 11 students were Commended Scholars" (Class of 2026, 97 students).

**8. Tests (p. 2).** "STANDARDIZED TESTING SCORE DISTRIBUTIONS 2025-2026 SCHOOL YEAR". SAT R&W / Math counts: 700-800: 43/43; 600-690: 51/52; 500-590: 27/23; 400-490: 4/7; 300-390 and 200-290: 0. "Mean Scores: R&W 657 Math 664" (total about 1321). ACT: English 28.4, Math 28.9, Reading 28.7, Science 30.1, Composite 28.6. Number tested is not stated; the SAT bands sum to 125, more than the 97-student Class of 2026, so they probably count everyone tested in the school year. That is uncertain.

**9. Outcomes (p. 2, 4).** "100% of the Class of 2026 graduated"; "98% of the Class of 2026 matriculated to a college". Acceptance list with "*Colleges attended are highlighted in bold".

**10. Other (p. 3).** "LETTERS OF RECOMMENDATION: Students are limited to asking for 2 teacher recommendations." Member of NACAC (p. 2).

### John Jay HS, 2025-26 (`peer-profiles/katonah-lewisboro-john-jay-2025-26.pdf`)

**1. GPA (p. 3).** "The grade point average, computed at the end of the junior year, includes all courses in which a student received a grade, with the exception of physical education. Advanced placement and honors courses each receive a weighting of 5 points to the GPA calculation." It is numeric (cut-points to 4 decimals). No letter scale is shown.

**2. Distribution (p. 3).** "Class of 2025 3 Year GPA Distribution". Quintile 1: 96.0000 - 100+ (43); 2: 93.1667 - 95.7111 (43); 3: 89.9429 - 93.1111 (43); 4: 85.5333 - 89.9268 (43); 5: 65.0000 - 85.4872 (43); total 215 (229 graduated). It is weighted (implied by "100+"). It places a student in the top fifth, not the top 5-10%.

**3. Rank (p. 3).** "STUDENTS ARE NOT ASSIGNED A RANK IN CLASS."

**4. Levels (p. 1-2).** "The school offers AP, Honors, College Prep, and special education programs". "Mathematics classes are homogeneously grouped: college preparatory and honors." "Juniors have a choice of AP English Literature, The English Experience in the 21st Century, or English 11 Journalism." "Seniors have a choice of AP English Language and Composition, ..." "Juniors have a choice of AP US History, US History and AP Psychology." "Seniors have a choice of AP US Government & Politics, AP Psychology, AP Macroeconomics, ..." "All 9th grade students begin with Pre AP Biology." AP science and math have no grade levels; there are no caps or prerequisites.

**5. AP (p. 3).** Per-subject "# of Exams Taken / % of Grades 3 or Higher" for 2025, e.g. Biology 58/93, Calc AB 21/81, Calc BC 19/84, Chemistry 24/92, Eng Lit 100/98, Env Sci 43/61, Physics 1 90/69, Physics C E&M 18/56, Statistics 62/40, US History 165/95. "* Note: Scores withheld due to limited participation in 3D Art and Design, Latin and Music Theory." "John Jay High School has open enrollment for all AP examinations. In 2025, 443 John Jay students took 1,105 exams." No overall % 3+, mean or AP Scholar count. (Computed here: the 21 listed subjects total 1,088 exams, about 84% at 3+.)

**6. Research (p. 2).** "Humanities Research - Honors 1, 2, 3: A two-year course sequence ... work towards the completion of a full-length research paper (30-35pp) ... The course is only for the most self-motivated and independent learners in the school." "Science Research - Honors 1, 2, 3: A three-year program ... In senior year, students prepare their work for presentations at local, regional and state science symposia and student research competitions. Award winning program, with 20 regional awards and 8 WESEF awards, including one Grand Prize and 1st place award received." "Senior Independent Experience: ... over 200 students in the last four to six weeks of senior year ... internships and volunteer work overseen by site supervisors." Robotics team "compete[s] in the NY Excelsior League". Dual enrollment: not given.

**7. Individual honors.** Not given per student (no National Merit, Seals or AP Scholars). Program-level awards only (above).

**8. Tests (p. 3).** "Class of 2025 SAT Mean Scores": EBRW 618, Math 603, Total 1221; "104 students took the SAT". "Class of 2024 ACT Mean Scores": English 28, Math 27, Reading 29, Science 28, Composite 28 (with "College Ready" benchmarks); "61 students took the ACT". No distributions.

**9. Outcomes (p. 1, 4).** "The school graduated 229 students in June 2025 with 97% of these students moving on to higher education. Of these college-bound students, 95% planned on attending four-year colleges". List: "Colleges/Universities Being Attended by the Classes of 2024 and 2025" (attended, not acceptances).

**10. Other (p. 3).** "John Jay High School administers the 5 required NYS Regents exams" (lists six). Transcript treatment of Regents: not stated.

### Fox Lane HS, 2026-27 (`peer-profiles/bedford-fox-lane-2026-27.pdf`)

**1. GPA (p. 1).** "Fox Lane HS does not rank students; transcripts show both the weighted and unweighted GPA. Most courses with an H (Honors) or AP (Advanced Placement) designation will receive 10 add-on points in calculating the weighted cumulative average (GPA). The 10 points are not added to the final course average shown on the transcript but are used in GPA calculation only." "Numeric grades are awarded on a 0-100 point scale with 65% as passing. GPAs on the transcript were calculated at the end of 11th grade." "Transfer students receive a grade of 'P' ... not calculated into the Fox Lane High School GPA." English 1H and Global History H in grade 9 are "(* not weighted)" (p. 2).

**2. Distribution (p. 2).** "Class of 2027 Grade Distribution (*GPAs are calculated at end of grade 11)", in 5-point bands:

| Band | Unweighted # (%) | Weighted # (%) |
|---|---|---|
| 104.99-100.00 | — | 4 (1%) |
| 99.99-95.00 | 17 (6%) | 45 (16%) |
| 94.99-90.00 | 68 (25%) | 53 (19%) |
| 89.99-85.00 | 68 (25%) | 62 (23%) |
| 84.99-80.00 | 56 (21%) | 47 (17%) |
| 79.99-75.00 | 35 (13%) | 35 (13%) |
| 74.99-70.00 | 19 (7%) | 17 (6%) |
| Below 70 | 10 (4%) | 10 (4%) |

"2027 Class Size 270". Each column sums to 273, not 270; small inconsistency. A reader can find roughly the top 6% (unweighted 95+) and top 1% / 17% (weighted 100+ / 95+).

**3. Rank.** "does not rank students" (p. 1).

**4. Levels (p. 1-2).** "Course Level Designations: AP – Advanced Placement; H – Honors; R – Regents/College Prep; ESOL ...; A, B – Regents Stretch Course". "Honors/Advanced Placement Courses per Grade by Subject" gives a grade 9-12 grid. Grade 9: English 1H*, Global History H*, Geometry H. Grade 10: English 2H, AP World History, Algebra 2 & Trig H, Chemistry H, World Language 4H. Grade 11: AP Eng Language / English 3H, AP US History, Precalculus H, AP Statistics~, "AP Biology^ AP Chemistry^ AP Environmental Science^ (^ only allowed if doubled in Science)", AP CS A~ and CSP~, College/AP languages. Grade 12: AP Eng Lit, Eng 4H, Economics H, Public Affairs H, AP Euro~, AP Human Geography~, AP Calc AB/BC, AP Statistics, AP Bio/Chem/Env/Physics C, AP CS, AP languages. Arts: "AP Music Theory, AP Art (2D and 3D), AP Drawing". "Note: Some grade level exceptions are made on a case-by-case basis with departmental approval." "Open Enrollment Policy: Students are recommended for Honors and Advanced Placement courses by their previous year's teacher. However, FLHS does have an open enrollment policy for all courses. Students can formally override a teacher's recommendation with parental permission." "The only courses tracked from middle school are Math and World Language." Middle school acceleration (p. 1): "Accelerated students can earn an additional 1 credit of World Language and/or 1 credit of Algebra 1 in 8th grade."

**5. AP (p. 3).** "AP Exam Scores 2026" by subject with # tested, % 3+ and mean, e.g. Biology 58/100%/3.8; Calc AB 41/93%/3.7; Calc BC 23/100%/4.7; Chemistry 37/95%/3.9; English Language 65/98%/4.1; French Language 20/50%/2.6; Physics C: Mechanics 33/52%/2.4; Seminar (new 25-26) 33/100%/3.6; Statistics 31/74%/3.3; US History 124/87%/3.6. "AP Scholar Total Students 195; Avg Score: 3.92". "387 students were administered 812 exams & 91% scored 3+". (The 3.92 "Avg Score" is ambiguous, probably the AP Scholars' mean.) AP exam requirement: not stated.

**6. Dual enrollment and research (p. 1).** "Dual Enrollment Opportunities: Science of Natural Disasters (SUNY Oneonta); Science Research (SUNY Albany); SUPA Forensics (Syracuse); Project Lead the Way: Drawing & Design (IED), Principles of Engineering, Computer Integrated Manufacturing (RIT); College Algebra & Trig, Statistics, Calculus, BC Calculus, College Spanish H, College Spanish Lang 2H, College French H, College Italian H (SUNY WCC); Generational Health (Marist - NEW in 26-27)". Science Research is named only. AP Seminar results are shown (above); AP Research is not mentioned.

**7. Individual honors (p. 1, 3).** "NY State Seal of Biliteracy: ... 52 students in the class of 2026 received the NYSSB." "AP Scholar Total Students 195". No National Merit.

**8. Tests (p. 3).** "Standardized Test Scores 2-year Summary": SAT Total Mean 1210 (Class of 2026, 198 students), 1156 (Class of 2027, 147 students); ACT Composite Mean 30 (28 students), 29 (27 students); "* As of August 2026". No section scores or distributions.

**9. Outcomes (p. 3-4).** "Class of 2026 College Placement: 2026 Class Size 285; College Bound 93%; 4 year 80%; 2 year 13%". Of those attending 4-year colleges: public in state 24%, private in state 21%, public out of state 28%, private out of state 27%. "5 YEAR SAMPLING OF COLLEGE ENROLLMENT 2022-2026", by state.

**10. Other (p. 1).** "No Regents exams are included on transcripts unless requested." Letter key includes "PH – Pass w/Honors". College Board "Rural/Small Town" designation.

### Horace Greeley HS (Chappaqua), "School Profile 2027" (`peer-profiles/chappaqua-greeley-2026-27-page1.pdf`, `-page2.png`, `-page3.png`, `-page4.png`)

**1. GPA (p. 2).** A "Grade Code" table converts numeric averages to a 4-point GPA in 0.1 steps: "4.0 >=94.50; 3.9 93.50-94.49; 3.8 92.50-93.49; ... 1.0 64.50-65.49; 0.0 0.00-64.49" (1.1 is shown as 65.60-66.49, probably a typo). "*AP courses are weighted .4 in the final GPA"; "*IB courses are weighted .4 in the final GPA" (p. 3). Computed for students "that have completed 6 semesters at Greeley".

**2. Distribution (p. 2).** "Horace Greeley High School does not assign a rank. The following chart represents the distribution of GPAs for students in the class of 2027 that have completed 6 semesters at Greeley." Cum average / % of class: 4.1: 12%; 4.0: 19%; 3.9: 19%; 3.8: 7%; 3.7: 10%; 3.6: 8%; 3.5-3.4: 5%; 3.3-3.0: 11%; 2.9-2.6: 6%; 2.5 and below: 2%; Total: 237 seniors. The percents sum to 99. The 4.1 row probably means 4.1 and above, but that is uncertain. A student at 4.0 or above is in the top 31%.

**3. Rank and top of class (p. 2).** "Students with a transcript that has all 4.0 final grades are recognized as valedictorians. There are 17 valedictorians in the Class of 2027." "Cum Laude (*Cum Laude is based on a set GPA): Summa Cum Laude 4.0 or higher; Magna Cum Laude 3.9; Cum Laude 3.8".

**4. Levels (p. 2-3).** "25 AP courses offered. Students may start taking APs in 11th grade with the exception of AP Music Theory & AP Chinese." "Multivariable Calculus is the highest level math course offered." The LIFE School (a 50-student IB Career-related Programme lab school) shows a junior/senior course grid (p. 3). There is no honors level and no caps.

**5. AP (p. 2).** 25 courses listed, including Research and Seminar. "In 25-26, 25 AP courses were offered; 557 students took 1,795 exams." A bar chart gives the number of students in each AP course (e.g. AP US Gov 269). **No scores**: no % 3+, no means, no AP Scholars.

**6. Dual enrollment and research (p. 2-3).** "Dual Enrollment Courses offered: SUNY Stat & Public Policy; Intro to College Calc & Stat; SUPA Forensic Science; Racism, Classism & Sexism; Business Law; Virtual Enterprise; College Writing: Lit & Film; Latin 4 College." AP Seminar and AP Research. IB CP: "The program culminates in written examinations in the IBDP courses, and a Reflective Project marked by external IB examiners."

**7. Honors (p. 1).** "The Class of 2026 had 38 National Merit commended students, 12 semi-finalists, 12 finalists and 5 recipients." Valedictorians and cum laude as above.

**8. Tests (p. 1).** "SAT Reasoning Class of 2027: MEAN 1363, EWR 672, MATH 691"; "ACT Composite Mean Score = 30". No n and no distribution.

**9. Outcomes (p. 1, 4).** "99% of the Class of 2026 went onto higher education"; "Four Year Colleges: 99%". "Class of 2026 Matriculation List" (p. 4).

**10. Other (p. 1).** "most students take English, Social Studies, Math, Science and World Language through their senior year."

### Yorktown HS, "Profile for the Class of 2027" (`peer-profiles/yorktown-2026-27.pdf`)

**1. GPA (p. 2).** "The transcript Grade Point Average (GPA) is unweighted and weighted. All courses (passed, failed, or repeated) are reported on the transcript and included in the GPA." "Honors classes, AP classes, and college-level courses are given additional weight (+5)." Letter key: A+ 97-100, A 93-96, A- 90-92, ... F below 64. When it is computed: not stated.

**2. Distribution.** Not given.

**3. Rank (p. 2).** "we no longer rank our students, effective with the Class of 2022."

**4. Levels (p. 1).** "Honors English is offered to grades 9-10. Juniors have the opportunity to enroll in AP English Language. Seniors have the opportunity to enroll in AP English Literature, Syracuse University Project Advance (SUPA) English, College English Writing & Research..." Math: "Accelerated and Honors courses are available at each grade level. AP Calculus AB, AP Calculus BC, AP Computer Science, AP Statistics and AP Cybersecurity are offered to eligible students." Science: "All are offered at the honors level." Social studies: "Advanced courses are available starting junior year in AP United States History, AP United States Government & Politics, AP European History and AP Psychology."

**5. AP (p. 2).** "Advanced Placement Testing" gives "# Students Tested" by subject (e.g. Biology 36, Calc AB 23, Calc BC 14, English Lang 52, Psychology 57); "Total Exams 498"; "92% of scores were 3 or higher". No per-subject results and no AP Scholars.

**6. Dual enrollment and research (p. 1).** SUPA English, College English Writing & Research, AP/SUPA Chemistry, SUPA Forensics; Spanish and Italian "at the college level through SUNY Albany"; "Science electives include ... Science Research". Civic Internship and the English 12 WISE internship are described briefly. None of this is described in enough depth to show rigor.

**7. Honors (p. 2).** "National Merit Program - 2026: Finalists - 5; Letters of Commendation - 8; Seal of Biliteracy - 20; Letters of Commendation - 9". The second "Letters of Commendation - 9" is unlabeled and unclear.

**8. Tests (p. 2, "Class of 2026 Data").** "ACT # Tested = 25": English 26, Math 28, Reading 28, Science 29, STEM 28, Composite 27. "SAT # Tested = 190": Math 594, Reading/Writing 593, Composite 1187.

**9. Outcomes (p. 2).** Senior class 256; "Percentage attending 4-year college 80%; 2-year 12%". "Graduate Placement: This list represents the majority of colleges accepting students from this class."

**10. Other (p. 2).** "Students who complete at least 50 hours of documented community service receive a notation on their transcripts with the hours completed."

### Hendrick Hudson HS, 2026-27 (`peer-profiles/hendrick-hudson-2026-27.pdf`)

**1. GPA (p. 3).** "Hendrick Hudson's transcript Grade Point Average (G.P.A.) is unweighted and weighted. All courses are reported on the transcript and included in the GPA, with the exception of Physical Education. In determining decile placement a weighted GPA is used." "Level Three includes all Advanced Placement courses and College Level courses. The final grade in a Level Three class is multiplied by a factor of 1.06 ... indicated by 'AP' in the course title or (CLC)". "Level Two includes all Honors Level courses as well as some upper departmental courses ... multiplied by a factor of 1.04 ... 'H' on the transcript." "Final grades are calculated by averaging grades for all quarters (4/5) and the final examination (1/5)."

**2-3. Deciles and rank (p. 3).** "No individual rank will be reported for the Class of 2027 but you will find Decile information below." Range of weighted averages: First 101.545-96.066; Second 95.891-93.114; Third 92.801-90.699; Fourth 90.319-88.669; Fifth 88.395-86.49; Sixth 86.404-84.593; Seventh 84.477-81.543; Eighth 81.464-79.529; Ninth 78.974-75.539; Tenth 73.258-63.907. Of the ten schools, this is the only profile that defines the top 10% directly.

**4. Levels (p. 1-3).** "participates in the College Board Advanced Placement program and Project Lead the Way as well as offers students a number of honors and college level courses." Levels are marked on the transcript (above). The profile gives no pathway, grade levels for APs or caps. It lists "AP Seminar English 10H", which implies AP Seminar is taken in grade 10.

**5. AP (p. 2-3).** 23 AP courses listed. "AP Program: July 2026, Number of Students Tested" by subject (e.g. Calc AB 36, US History 69, World History 47); "Total Tests Written: 465; Total No. of Students: 228; Percent of test scores with 3 or better: 90%". "Advanced Placement Scholars: 29; Scholars with Honors: 17; Scholars with Distinction: 37; AP Capstone Diploma: 1". "We have increased access to AP courses and therefore our overall statistics are reflective of this practice." AP exam requirement: not stated.

**6. Dual enrollment and research (p. 2).** Accounting (WCC), Business Law (St. Thomas Aquinas), College Algebra, College Writing, Marketing, Precalculus (WCC), Intro to Psychology (SUNY Potsdam), Italian 4/5 and Spanish 4/5 (Mercy), "Science Research, SUNY Albany", SUPA French, AP English Literature (Mercy); 8 PLTW courses. Science Research is named only.

**7. Honors (p. 2).** "18 students received the NY State Seal of Civic Readiness"; "19 students received the NY State Seal of Bi-Literacy"; "1 Semifinalist in the National Merit Scholarship Program"; "3 Commended Students for the PSAT/NMSQT"; "2 Con Edison Scholar Athletes"; plus music honors (All County, All State and others).

**8. Tests (p. 3).** "Mean SAT Scores 2026: Math 587, No. Tested 101"; "ERW 594, No. Tested 101". No ACT.

**9. Outcomes (p. 4).** "Eighty-three percent (83%) of the graduating class of 2026 continued their post-secondary education." "Colleges and Universities Attended by the Class of 2026".

**10. Other (p. 3).** "New York State Regents Exams that are required of our students are listed under Standard Tests on the transcript."

### Somers HS, 2026-27 (`peer-profiles/somers-2026-27.pdf`)

**1. GPA (p. 3).** "Grades earned through June 2026 are reported on a 0-100 scale. Beginning September 2026, grades will be reported on a A-F scale. Grade range: A+= 97-100, A= 93-96, ... F= 0-64." "Both a weighted and unweighted GPA is calculated." "WEIGHTING: On the 100-pt scale, AP and IB courses receive an additional 6 points and Honors and DE courses receive an additional 3 points within the cumulative GPA calculation (not in the transcript final average). All subjects except courses graded P/F or listed as IS (Independent Study) are included". When it is computed: not stated. How the GPA will work once grades are letters: not stated.

**2. Distribution (p. 3).** "CLASS OF 2027 UNWEIGHTED GPA DISTRIBUTION (198 STUDENTS)", number of students: 100-97 A+: 22; 93-96 A: 76; 90-92 A-: 34; 87-89 B+: 18; 83-86 B: 29; 80-82 B-: 11; 76-79 C+ & C: 8 (total 198). The top band is 11% of the class.

**3. Rank (p. 2).** "Students at Somers High School are not ranked for college admissions purposes."

**4. Levels (p. 2).** "HONORS (H) COURSES: English (9,10), Social Studies (9,10), Science (Chemistry, Physics, Principles of Biomedical Science), Mathematics (Geometry, A2/T, Pre-Calculus), Chamber Choir, Chamber Orchestra, and Jazz Band." AP list of 16; IB course list with HL/SL levels. Access (p. 3): "Entrance into AP classes is non-restrictive ... with teacher and counselor advisement." IB: "the option of enrolling towards the full IB Diploma or taking IB courses selectively". The profile gives no grade levels for APs.

**5. AP (p. 3).** "IN MAY 2026, 335 SOMERS STUDENTS SAT FOR 703 EXAMS". "AP SCORE DISTRIBUTION 703 Exams: 5: 13%, 4: 32%, 3: 32%" (so 77% at 3+). "All students in AP courses are required to take the AP examination." IB: "In 2026, 152 students took 275 IB Exams, and 21 students earned the full IB Diploma"; IB scores 7-6: 13%, 5-4: 64%, 3 (SL): 11%. There are no per-subject results.

**6. Dual enrollment and research (p. 2).** "DUAL ENROLLMENT (DE) COLLEGE LEVEL COURSES: RIT Project Lead the Way ..., SUPA Public Policy, WCC College Level Italian, Advanced College Italian, Calculus, SUNY Albany Science Research (Intermediate and Advanced), College Level Spanish". "SCIENCE RESEARCH PROGRAM (GRADE 10 AND DE)"; "SENIOR ENGLISH 12 PROGRAM WITH INTERNSHIP OR SENIOR PROJECT". These are named only. The IB Diploma (with Theory of Knowledge) is the main signal of rigor.

**7. Honors (p. 3).** "21 International Baccalaureate Diploma Awardees; 52 AP Scholars; 27 Seal of Biliteracy Awardees; 14 Seal of Civic Readiness Awardees; 17 Science Research International GENIUS Olympiad Winners".

**8. Tests (p. 3).** "2026 ADMISSIONS TESTING PROGRAM (Class of 2027): SAT I – MEAN SCORES, NUMBER OF STUDENTS TESTED: 105; Critical Reading 592; Math 580". "ACT MEAN SCORES, NUMBER OF STUDENTS TESTED: 27": Reading 27, Math 25, English 26, Science 28, STEM 29, Composite 26.

**9. Outcomes (p. 3, 5).** Class of 2026: 213 students; "4 year: 90% 2 year: 3%". Matriculation list "FOR THE CLASSES OF 2023-2026".

**10. Other (p. 2).** "Somers does not disclose student discipline records within the college application process." "Credit Recovery and approved courses taken online are recorded as P/F."

### North Salem HS, 2025-26 (`peer-profiles/north-salem-2025-26.pdf`)

**1. GPA (p. 3).** "Grades on the transcript are unweighted. All subjects except physical education are included in the calculation of the GPA. A weighted GPA is computed at the end of the junior year (six semesters)." "COURSES ARE WEIGHTED AS FOLLOWS: Advanced Placement 5%; Honors 4%; Regents 2%." Summer school and repeated courses are included.

**2. Distribution (p. 3).** "Graduating Class of 2026: Distribution of three-year GPA": 100+: 6 (8%); 98-100: 6 (8%); 95-97: 10 (14%); 90-94: 18 (25%); 85-89: 9 (12%); 80-84: 17 (23%); 70-79: 6 (8%). Total 72. Weighted (implied by "100+"). The top 8% and top 16% can be located.

**3. Rank (p. 3).** "North Salem does not rank its students."

**4. Levels (p. 2-3).** Honors and AP are listed per department, e.g. "Honors: English 9 and 10"; "Honors: Geometry and Algebra II"; "Honors: Biology, Chemistry"; "Honors: Global History/Geography I (Pre-AP European)"; "Honors: French II, III, IV, Spanish II, III, IV". "North Salem students may enroll in Advanced Placement study commencing in grade 10." No pathway or caps.

**5. AP (p. 1, 3).** 14 APs. "In May 2025, 96 students took 203 examinations. Of the 203 exams: 24% were scored at 5. 62% were scored at 4 or higher. 91% were scored at 3 or higher." "Of the 96 students, 46 students are AP Scholars: 16 AP Scholars. 11 AP Scholars with Honor. 19 AP Scholars with Distinction." Per subject: exams and % 3+ (e.g. Biology 16/94, Calc BC 7/100, Spanish 12/75).

**6. Dual enrollment and research (p. 2).** "French SUNY I and II, Spanish SUNY I and II". "Science Research: This three-year program of study ... begins in sophomore year ... complete a literature review ... develop an authentic research question and have the opportunity to develop a mentor/mentee working relationship with a scientist". Senior O.P.T.I.O.N.S. (career program and Senior Exhibition) and a Civic Capstone are described.

**7. Honors (p. 1).** "13% of graduates earned Regents Diplomas with Honors"; "7 Seal of Biliteracy Scholars"; "54 Seal of Civic Readiness Scholars"; "21 seniors earned AP Scholar awards"; athletic honors.

**8. Tests (p. 3).** "Admissions Testing Profile: Class of 2025. SAT Reasoning Mean Scores*: EBRW 586; Math 581; Total 1166. * Based on each senior's most recent score; nonstandard administrations are included." No n and no ACT.

**9. Outcomes (p. 1, 4).** "87% of graduates attending college" (Class of 2025); "Attending Colleges 2023-2025".

**10. Other (p. 3).** "(If a Regents exam is taken more than once, only the highest score is reported.)", which implies Regents scores are on the transcript.

### Brewster HS, 2026-27 (`peer-profiles/brewster-2026-27.pdf`)

**1. GPA (p. 2).** "Grades are earned on a 0-100 basis with a lowest passing grade of 65." "The transcript reflects all courses taken and an unweighted final course average." "All courses are included in a weighted GPA. For rank purposes, AP and Dual Enrollment courses (1.08) and Honors and Advanced courses (1.04) are weighted." "The official transcript indicates the weighted average after the 6th semester."

**2. Distribution.** Not given.

**3. Rank (p. 2).** "All students are included in class standing except transfer students with less than 2 years at BHS and students with more than 4 years in high school." This suggests Brewster computes a class standing, but the profile reports no rank, decile or valedictorian.

**4. Levels (p. 3).** "HIGH SCHOOL WEIGHTED COURSE OFFERINGS 2026-2027": a subject-by-level grid with the grade for each course, e.g. "English 9 Embedded Honors (9th)", "English 10H (10th)", "AP English Language (11th)", "AP English Literature (12th)", "AP Calculus AB (11th/12th)", "AP Comp Sci Principles (10th-12th)", "Physics H (9th)", "Chemistry H (10th)", "AP World History (10th)", "AP US History (11th)". "All students are required to enroll in a minimum of 6.5 credits per year. Seniors are required to enroll in a minimum of 5.5 credits."

**5. AP (p. 1-2).** "29 AP Scholars, 25 AP Scholars with Honors, 31 AP Scholars with Distinction. Of the 383 AP tests taken by students, 78% received a score of 3 or higher." "Students enrolled in AP courses are required to sit for the AP exam." No per-subject results.

**6. Dual enrollment and research (p. 2, 4).** "BHS Offers Dual Enrollment programs through Manhattanville Univ (MC), Syracuse University (SUPA), SUNY Albany and Westchester CC (WCC)"; "SUNY Science Research (10th-12th)" (named only). "Senior Success Projects - Starting with the class of 2025, all seniors complete an independent culminating project"; "Senior TED Talks". P-Tech is also offered.

**7. Honors (p. 1).** "52 students awarded the NYS Seal of Biliteracy, 39 students awarded the NYS Seal of Civic Readiness"; AP Scholars as above.

**8. Tests (p. 1).** "CLASS OF 2026 STATISTICS: SAT EBRW 560; SAT Math 546; Number of test takers 123; ACT Composite 22.8; Number of test takers 11".

**9. Outcomes (p. 1, 3).** "87% continued their education; 72% attended 4 year schools; 15% attended 2 year schools". "CLASS OF 2026 COLLEGE MATRICULATION".

**10. Other.** Course-load minimums (above).

### Putnam Valley HS, 2025-26 (`peer-profiles/putnam-valley-2025-26.pdf`)

Not in the SAT-ordered tables above or the assessment below, because the profile reports no SAT or ACT scores. Used for the counts of current peer profiles in `school_profiles.csv` and the course guide.

**1. GPA (p. 3).** "Grades are given on a 0-100 basis, with 65 as the lowest passing grade. Grades on the transcript reflect all courses taken and an unweighted final course average." "For cumulative G.P.A. and Class rank, grades are weighted: 1.05 for Honors, certain IB SL and college level courses, and 1.1 for Advanced Placement, IB HL and certain SL courses."

**2. Distribution (p. 3).** Given as the weighted-average range of each decile: "Distribution of Class Rank: 1st decile 102.42 – 98.71 ... 10th decile 80.50 – 76.00 (using weighted averages)".

**3. Rank (p. 3).** "Class rank is reported in deciles." No individual rank.

**4. Levels (p. 2).** "Curricular offerings at PVHS include honors programs in Math, Science, English, and Spanish. Students are accepted into honors classes based on class performance, standardized test scores, and teacher recommendations. Eighth-grade students have an opportunity to accelerate in Spanish and Math."

**5. IB and AP (p. 2-3).** "Putnam Valley High School is an International Baccalaureate World School." "We proudly implemented the IB Diploma Program in September, 2020", with 17 IB courses listed. AP: "Seniors will also have had the opportunity to choose from several different Advanced Placement courses, including English Language, World History, European History, Computer Science, and Art" (5 named, "including", so a minimum). IB Diploma recipients (p. 3): 13 (class of 2025), 11, 8, 6 and 16 (2024 back to 2021). "AP Scholars 14" (p. 3). No AP or IB score results.

**6. College credit and research (p. 2).** "Students may also earn Dutchess County Community College credits from the following courses: IB Math SL Year 1 & 2, IB Spanish Year SL 1 & 2, College Calculus, College Precalculus, College Statistics. College credits can also be earned through SUNY Albany for Authentic Science Research. Students can also earn credits through Siena College upon completion of Intro to Computer Science." That is 7 courses. Authentic Science Research is named only.

**7. Honors (p. 2-3).** Honor society chapters are listed (p. 2). Counts (p. 3): "Seal of Biliteracy 10", "Seal of Civic Readiness 11", AP Scholars 14, IB Diploma recipients as above.

**8. Tests.** None reported.

**9. Outcomes (p. 3-4).** "Post-Secondary Plans: 4 yr. colleges 81%; 2 yr. colleges 12%; Military 0%; Work Force 7%" (class of 2025). "The Class of 2025 was accepted to the following Colleges and Universities" (p. 4), with no counts per college.

**10. Other (p. 2-3).** About 1,600 students in the district (p. 2); a 40-hour community service graduation requirement (p. 3).

## 4. Assessment: Croton compared with the 9 peers

Counts below are out of 9 peers.

**GPA reporting: Croton gives less, in a coarser form.** Croton is the only one of the ten with no weighted GPA; all 9 peers weight AP (or IB/college) courses, and 8 also weight honors (Greeley's profile doesn't mention honors), and 5 (Fox Lane, Yorktown, Hendrick Hudson, Somers, North Salem) compute both a weighted and an unweighted GPA. Croton is also the only one whose GPA is built from letter points: every grade from 93 to 97 counts as 4.0, and only 98-100 (A+, 4.3333) stands out. The peers average numeric grades, some to 3-4 decimals (John Jay, Hendrick Hudson). Greeley's 4-point GPA also comes from a conversion, but in 0.1 steps per point of average, which is finer than Croton's. Croton's full letter-to-points table is clear, but with no weighting, a rigorous schedule doesn't show up in the GPA. Timing is the same everywhere: end of junior year or 6 semesters, where stated.

**GPA distribution: Croton gives less.** 7 of 9 peers publish one; only Croton, Yorktown and Brewster do not. Hendrick Hudson (weighted deciles with exact ranges) and Greeley (% of class at each 0.1 of GPA from 3.6 to 4.1) let a reader place a student most precisely. Fox Lane (both GPAs, 5-point bands), Somers (unweighted letter bands; A+ = 11%) and North Salem (100+ = 8%) let a reader find roughly the top 10%. John Jay (quintiles) and Briarcliff (top band 28%) are coarser. A Croton GPA cannot be placed in the class at all.

**Rank and top of class: Croton is similar to most, with less than two peers.** No school ranks. Greeley names a top group (17 valedictorians with all-4.0 transcripts, and Summa/Magna/Cum Laude GPA cut-offs), and Hendrick Hudson reports deciles. Brewster computes a "class standing" but doesn't publish it. Croton, like the other six, gives nothing on the top of the class.

**Course levels and pathway: Croton gives less.** Every peer except Greeley (whose profile doesn't mention honors) shows more course levels than Croton, which has no honors classes, only an optional "Honors designation" in English 9, English 10 and Global I. English 11 was dropped between 2025-26 and 2026-27. Fox Lane and Brewster give a grade-by-grade map of honors and AP courses. Greeley (APs from 11th), North Salem (APs from 10th), Yorktown (SS APs from junior year) and John Jay (junior and senior choices) say when APs open. Croton's AP list has no grade levels. Croton is one of three (with Somers and Brewster) that require the AP exam, which tells a reader an AP on the transcript means an exam was taken. Only Croton explains its SUNY/AP co-seated courses.

**AP results: Croton gives less.** Croton and Greeley are the only two with no AP scores; Croton cites only its "AP Platinum" award. Greeley at least gives exams taken and enrollment by course. The other 7 give an overall % 3+ (Somers 77% to Briarcliff 95%). Four give per-subject data: John Jay and North Salem give % 3+; Fox Lane gives % 3+ and means; Yorktown and Hendrick Hudson give counts only. Five report AP Scholar counts. The length of Croton's AP list (20) is in the peer range (14 to 25).

**Dual enrollment and research: similar on dual enrollment, less on research.** Croton's 10 SUNY courses are in the middle of the peer range (none at John Jay; about 42 at Briarcliff). Croton is the only school that maps each one to its college course title. On research, John Jay and North Salem describe their Science Research programs in useful detail (the 30-35 page paper, awards, a mentor scientist). Somers reports 17 GENIUS Olympiad winners and 21 IB Diplomas. Greeley and Hendrick Hudson show AP Capstone (Greeley also IB CP). Croton only names SUNY Science Research 2 and 3. CHOOSE is well described but is a near-universal pass/fail senior experience, so it doesn't separate students.

**Individual honors: Croton gives less.** Croton and John Jay are the only two with no individual-student honors counts. The others report National Merit (Greeley: 38 commended, 12 semifinalists, 12 finalists, 5 recipients; Briarcliff, Yorktown, Hendrick Hudson), Seals of Biliteracy or Civic Readiness (Fox Lane, Yorktown, Hendrick Hudson, Somers, North Salem, Brewster), AP Scholars, IB Diplomas or Regents with Honors. Croton mentions only the NHS service-hour rule.

**Test scores: similar to about half the peers.** Croton gives SAT and ACT means only, with no number tested; Greeley, Briarcliff and North Salem also omit it. Fox Lane, Yorktown, Hendrick Hudson, Somers, Brewster and John Jay give the number tested. Only Briarcliff gives score bands. Croton gives more than it did in 2025-26, when it reported no scores.

**Outcomes: similar.** All ten give a college list and a college-going percentage. Croton's acceptance list with attendees in bold and its state map are comparable to the peers'. None gives counts per college.

**Other: mixed.** Croton and Fox Lane leave Regents scores off the transcript; Hendrick Hudson and North Salem put them on. Croton's interdisciplinary courses are unusual but carry no level. Only Briarcliff limits recommendations. Only Greeley ("most students take English, Social Studies, Math, Science and World Language through their senior year") and Brewster (minimum credits) say what a normal course load is, which would help a reader judge a heavy schedule.

**Net.** For telling a high-performing student apart from the class, Croton's profile gives the least of the ten. It is the only one with an unweighted-only, letter-point GPA. It is one of three with no GPA distribution, one of two with no AP results, and one of two with no individual honors counts, and it has no honors levels or pathway. Where it matches or beats peers: the explicit grade-to-points scale, the AP-exam requirement, the mapping of SUNY courses to college titles, and the college list. A Croton student closest in SAT terms to Briarcliff (+58), John Jay (−42) and Fox Lane (−53) is described with less information than at any of them.

**Uncertainties.** John Jay's and North Salem's profiles are a year older than the others. Test cohorts differ (Greeley and Somers report juniors), and Briarcliff's counts seem to span more than one class. Fox Lane's distribution totals 273 against a class of 270. Greeley's "4.1" row may mean 4.1 and above. Yorktown's second "Letters of Commendation - 9" is unlabeled. Somers moved to letter grades in September 2026 without saying how its GPA will change. Colleges may also have data these profiles don't show, such as Naviance/Scoir history or past applicants from the school.
