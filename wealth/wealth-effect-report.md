# Rising wealth and Croton-Harmon’s scores: a small expected gain, and a middle school math loss

*Part of [Croton-Harmon academic performance](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/README.md). The summary is in the [main report](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/reports/academic-performance-report.md).*

December 23, 2026.

**Rising wealth would be expected to add only a point or so to Croton’s math scores, and there is little sign that a larger gain is still on its way. What needs explaining is a loss at the middle school: grades 5-8 math fell 10 points against low-need districts between 2022 and 2026.** Economically disadvantaged students (the state’s label for students from low-income families, based on their families’ enrollment in aid programs; poorer, for short) lost the most ground, but other students lost ground too. The data show where the loss happened. They don’t show why.

“Low-need districts” are the state’s group of 135 districts with few students in poverty relative to their resources (NYSED’s Need/Resource group), which includes Croton. Points are percentage points of students scoring proficient (Level 3 or 4 on the state’s grades 3-8 tests).

**Chart 1. Rising income predicted a gain of 0.1 to 1.6 points in grades 3-8 math against low-need districts from 2022 to 2026 (about 1.3 counting parents’ education and poverty); grades 3-8 math fell 5.7 instead. Grades 5-8 math fell 10 points and grades 5-8 reading 3, while grades 3-4 gained 2 in math and 10 in reading.** Croton minus low-need districts, change from 2022 to 2026, in points, from NYSED assessment databases, 2022-2026. Worked out in [`wealth_analysis.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_analysis.ipynb) and [`wealth_timing.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_timing.ipynb), section 5; drawn in [`charts.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/charts/charts.ipynb).

![Bar chart of Croton-Harmon’s change against low-need districts, 2022 to 2026, in percentage points. Expected from rising income alone: +0.1 to +1.6. Actual: math grades 3-8 −5.7, grades 3-4 +2.1, grades 5-8 −10.2; reading grades 3-4 +9.7, grades 5-8 −3.3.](charts/images/change_by_grades.png)

## Research finds smaller effects as family income rises

**Studies, mostly of low-income families and other countries, find that extra income helps most in low-income homes and less as income rises. None studied districts as well off as Croton.**

| Study | What it found |
| --- | --- |
| [Swedish lottery winners](https://www.ifn.se/media/n14kekao/reprint2016-28.pdf), 2016 | Large wins had no measurable effect on children’s grades or math test scores at age 15 |
| [Norwegian families](https://www.aeaweb.org/articles?id=10.1257/app.4.2.1), 2012 | Extra income helps most at low incomes, and the benefit shrinks as income rises |
| [US tax credit study](https://econweb.ucsd.edu/~gdahl/papers/children-and-EITC-correction-addendum.pdf), corrected 2016 (published 2017, [doi:10.1257/aer.20161329](https://doi.org/10.1257/aer.20161329)) | $1,000 more a year (in 2000 dollars) raised scores by 0.04 standard deviations in lower-income families, a small effect (a standard deviation is the typical spread of scores around the average). Effects were unclear for several better-off groups |
| [Review of 34 studies](https://www.jrf.org.uk/care/does-money-affect-childrens-outcomes), 2013 | Money does improve achievement, with more effect in low-income homes |
| [US house prices](https://www.asc.ohio-state.edu/blau.12/docs/JRER.pdf), 2017 | Higher local prices slightly lowered math scores and had no consistent effect on reading |
| [Stanford district trends](https://edopportunity.org/papers/seda%20district%20trends%20paper.pdf) | Changes in who lives in a district explained less than 1% of differences in score trends |

Rich districts do score higher. But [Stanford research](https://pmc.ncbi.nlm.nih.gov/articles/PMC6545991/) ties affluence much more closely to scores in 3rd grade than to how much students learn from 3rd to 8th grade. The correlations are 0.68 and 0.32, on a scale where 1 means the two always move together and 0 means no link. Wealth is tied mostly to where children start. How much they learn after that is less closely tied to wealth.

## Most ways wealth could help should already show in the scores

**Most of the ways wealth could help scores work within a few years, so they should already show. Only a better start before age 5 is still to reach the tests.**

The research points to different timing for each route.

| How wealth could help | How long it takes | When Croton should have seen it |
| --- | --- | --- |
| Parents buy more help, with less stress at home | [Mostly the same year](https://econweb.ucsd.edu/~gdahl/papers/children-and-EITC-wp.pdf), with little added from earlier years | By 2022 to 2024 |
| Better-funded schools | Usually measured after [four years of higher spending](https://www.ipr.northwestern.edu/documents/working-papers/2021/wp-21-15-rev.pdf) | Only if school spending rose faster than elsewhere. It didn’t |
| Richer families move in, bringing well-prepared children | As soon as the children enroll | Already, though few children arrive from outside Westchester each year |
| A better start before age 5 | Until those children reach the tests | 3rd grade from about 2026, 5th grade from about 2028 |

We also checked whether districts whose incomes rose earlier saw their scores rise later. We found no clear sign of that: depending on which years of income growth are used, the link points one way or the other, so there is no consistent sign of a delayed boost (details under Limits). This can’t rule out a delay for the youngest children, who haven’t reached the tests yet ([`wealth_timing.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_timing.ipynb), section 3).

## Croton’s wealth was already rising by 2022

**Croton’s income was already rising by 2022 and, by state tax records and federal tax returns (IRS), grew only a little faster than in other low-need districts. Census figures show much faster growth, but with a wide margin of error.**

**Chart 2. Croton’s average income per federal tax return rose about 25% from 2018 to 2023, most of it by 2022, against 21% in the median low-need district.** Average income per return, from $144,000 in 2018 to $176,000 in 2022 and $180,000 in 2023, from IRS zip code income data, tax years 2018-2023, not adjusted for inflation. Worked out in [`wealth_timing.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_timing.ipynb), section 1, and drawn in [`charts.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/charts/charts.ipynb).

![Line chart of growth since 2018 in average income per tax return, 2018 to 2023. Croton-Harmon rose 25%, from $144,000 to $180,000, most of it by 2022. The median low-need district rose 21%. Both jumped most from 2020 to 2021.](charts/images/irs_income_growth.png)

- **Most of the rise in income on federal tax returns came before or during 2022.** Average income per return went from $144,000 in 2018 to $176,000 in 2022 and $180,000 in 2023. The biggest jump was in 2021.
- **Income rose in most low-need districts too.** Croton’s average income per federal tax return rose about 25% from 2018 to 2023, against a median of 21% in low-need districts. State tax records show Croton with roughly 1.3 to 1.5 times the income per pupil of the typical low-need district in most years since 1993. By state tax records, Croton’s income per pupil rose 63% from the 2018-19 fiscal profile to tax year 2024, against 60% in the typical low-need district. Census puts Croton’s median household income growth from 2015-19 to 2020-24 at 51%, against 24% (it could be anywhere from 30% to 74%) ([estimate report](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth-estimate-report.md#croton-got-richer-but-sources-disagree-on-whether-it-outpaced-other-low-need-districts)).
- **Croton’s families with children also pulled ahead of low-need districts, by Census figures.** Their median income rose about 42% between 2015-19 and 2020-24 (all Croton households: 51%), against 24% in low-need districts. Allowing for chance, Croton’s rise could be anywhere from about 20% to 68%.
- **More students were also economically disadvantaged.** The share of enrolled students counted as economically disadvantaged rose from 10% in 2019 to 16% in 2026. It rose in low-need districts too, from 16% to 19%.
- **Schools didn’t get an unusual boost.** Spending per pupil rose 20% from 2018-19 to 2024-25, against 26% in low-need districts.

Putting this together, wealth predicted a gain of 0.1 to 1.6 points against low-need districts in grades 3-8 math from 2022 to 2026 from income alone, or about 1.3 counting parents’ education and poverty too. The income-only estimate comes from how scores changed across about 615 New York districts as incomes rose. The 1.3 is fitted across low-need districts only; fitted across all districts, the same measure gives about 0.3. Details are in the [estimate report](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth-estimate-report.md).

*Sources: IRS zip code income data, tax years 2018-2023; Census 5-year files, 2015-19 and 2020-24; NYSED fiscal profiles (income and spending per pupil), 1993-94 to 2024-25; NYSED enrollment data, 2019 and 2026. Worked out in [`wealth_timing.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_timing.ipynb), sections 1-2, [`wealth_analysis.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_analysis.ipynb), sections 1 and 2b, and [`ses_change.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/ses_change.ipynb).*

## Did richer families move in? Partly, but they don’t look like the main cause

**In the wider area that includes Croton, newcomers account for about a third of the rise in income, about their share of households, so they don’t look like the main cause.**

No public data follow individual families, so this rests on several partial views.

**Chart 3. In northwest Westchester, which includes Croton, households in their homes under five years were 32% of households and accounted for about 33% of the income rise.** Share of households and share of the rise in total income, by years in the home; among households with children, newcomers accounted for 48% (31% to 64%). Census ACS 5-year microdata, 2015-19 and 2020-24. Worked out in [`movers.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/movers.ipynb), section 3, and drawn in [`charts.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/charts/charts.ipynb).

![Two bar charts comparing share of households with share of the rise in total income, by years in the home, for northwest Westchester. All households: under 5 years 32% and 33%; 5-9 years 17% and 22%; 10 years or more 51% and 45%. Households with children: 40% and 48%; 25% and 18%; 36% and 33%.](charts/images/newcomers_share_of_growth.png)

- **Newcomers account for about a third of income growth in the wider area.** In northwest Westchester, which includes Croton, households in their homes for under five years made up 32% of households and about 33% of the growth. Among households with children, it was nearer half (31% to 64%, allowing for chance).
- **Newcomers still earn less than long-term residents there.** They averaged $161,000 in 2020-24, against $189,000 for households there ten years or more. Newcomers’ incomes grew 35% and long-term residents’ grew 23%.
- **Turnover in Croton didn’t speed up.** About 550 households moved in from 2020 to 2024, against about 600 from 2015 to 2019.
- **Most of Croton’s added high-income households have no children at home.** Households earning $200,000 or more rose by about 700 between 2015-19 and 2020-24 (not adjusted for inflation). About 580 of the added households were headed by someone 45 or older, and roughly 520 were couples with no children under 18 at home. The Census doesn’t say when these households moved in.
- **Home buyers’ incomes rose only from 2022.** Their typical income was about $170,000 from 2018 to 2021 and $238,000 from 2022 to 2025. Fewer people bought in those later years.
- **Across Westchester, people moving in earned less than those who stayed.** That was true in every year from 2015-16 to 2022-23, including the pandemic move out of New York City.

*Sources: Census 5-year files for the Croton district and Census microdata for northwest Westchester, 2015-19 and 2020-24; federal mortgage (HMDA) records, 2018-2025; IRS migration files for Westchester, 2015-16 to 2022-23. Worked out in [`movers.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/movers.ipynb), sections 1-4.*

One other explanation remains open: lower-income households leaving would also raise the average for those who stayed.

**This doesn’t change the expected effect on scores.** The income-only estimate of 0.1 to 1.6 points compares whole districts, so it covers both routes. It does make a long delay less likely, because children who move in bring their earlier schooling with them. It may also help explain the small effect, since much of the new income went to homes without school-age children.

## Croton lost ground in some grades and subjects, not all

**Against low-need districts, grades 5-8 math fell 10 points and grades 5-8 reading 3 points from 2022 to 2026, while grades 3-4 gained in both subjects.**

| Croton compared with low-need districts | 2022 | 2026 | Change |
| --- | --- | --- | --- |
| Reading, grades 3-4 | −4.7 | +5.0 | +9.7 |
| Reading, grades 5-8 | +7.2 | +3.9 | −3.3 |
| Math, grades 3-4 | −3.3 | −1.2 | +2.1 |
| Math, grades 5-8 | +3.9 | −6.3 | −10.2 |

*Sources: NYSED assessment databases, 2022-2026; worked out in [`wealth_timing.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_timing.ipynb), section 5. How these gaps differ slightly from the main report’s is under Limits.*

Grade 8 math comparisons flatter Croton, because many districts’ strongest 8th graders skip that test (see the main report’s [Algebra I section](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/reports/academic-performance-report.md#algebra-i-testing-inflates-crotons-grade-8-math-lead)). At the high school, mastery rates on the Geometry, Algebra I and English Regents (New York’s high school exams; mastery is a score of about 85 or higher) and the Chemistry pass rate also lost ground from 2022 to 2026, as the [main report](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/reports/academic-performance-report.md) shows. Part of the Algebra I drop reflects nearly every 8th grader now taking the exam.

By sex, boys in grades 5-7 (grade 8 is left out here, as in the girls and boys write-up, because grade 8 comparisons flatter Croton; for girls and boys, unlike elsewhere, leaving it out changes the picture) went from 5.8 points ahead of boys in low-need districts in math in 2022 to 9.0 behind in 2026. Only 3 of 107 other low-need districts saw boys lose more ground. Girls went from 2.4 points ahead to 4.5 behind. Boys’ loss was not reliably larger than girls’: the difference between them is within chance. With grade 8 included, boys and girls each lost about 10 points (see the main report on [girls and boys](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/reports/academic-performance-report.md#girls-and-boys-mostly-lost-ground-together) and the [girls and boys write-up](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/sex/girls-and-boys-report.md)).

## Economically disadvantaged students lost the most in middle school math

**In grades 5-8 math, economically disadvantaged students went from about level with the same group in low-need districts in 2022 to 32 points behind in 2026, and other students lost ground too. In grades 5-8 reading, economically disadvantaged students fell from 4 to 19 points behind, while other students held steady.** The groups are small (63 tested in math and 66 in reading in 2026); allowing for chance, the math loss is between 14 and 46 points.

| Grades 5-8 math, Croton against the same group in low-need districts | Students tested, 2026 | 2022 | 2026 | Change |
| --- | --- | --- | --- | --- |
| Economically disadvantaged | 63 | −1.8 | −32.4 | −31 |
| Other students | 370 | +4.2 | −2.4 | −7 |

| Grades 5-8 reading, Croton against the same group in low-need districts | Students tested, 2026 | 2022 | 2026 | Change |
| --- | --- | --- | --- | --- |
| Economically disadvantaged | 66 | −4.0 | −18.7 | −15 |
| Other students | 376 | +8.8 | +7.7 | −1 |

*Sources: NYSED assessment databases, 2022-2026; worked out in [`wealth_timing.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_timing.ipynb), section 5. High school figures are from the [main report](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/reports/academic-performance-report.md#poorer-students-fell-behind-in-middle-school-and-in-algebra-i-and-trailed-in-science).*

**Chart 4. In grades 5-8 math, economically disadvantaged students went from about level with the same group in low-need districts in 2022 (2 points behind) to 32 points behind in 2026; other students went from 4 ahead to 2 behind. In grades 5-8 reading, economically disadvantaged students fell from 4 to 19 behind, while other students stayed about 8 ahead.** Croton minus the same group in low-need districts, in points, from NYSED assessment databases, 2022-2026. The 2023 math points (hollow) are rebuilt from withheld counts in [`grades38_by_income.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/trend-adjusted/grades38_by_income.ipynb): economically disadvantaged students 1.4 ahead, give or take 4. Worked out in [`wealth_timing.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_timing.ipynb), section 5; drawn in [`charts.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/charts/charts.ipynb).

![Two line charts of Croton-Harmon’s gap to the same group in low-need districts, 2022 to 2026. Grades 5-8 math: economically disadvantaged from −1.8 to −32.4 (63 tested in 2026), other students from +4.2 to −2.4. The 2023 math points are hollow, rebuilt from withheld counts: economically disadvantaged +1.4, give or take 4, and other students about +0.5. Grades 5-8 reading: economically disadvantaged from −4.0 to −18.7 (66 tested), other students from +8.8 to +7.7.](charts/images/gap_by_income_group.png)

- **The economically disadvantaged group is small, but the math pattern has lasted three years.** The gap has been about 22 points or more each year since 2024. Allowing for chance, the loss is between 14 and 46 points. None of 64 low-need districts did worse.
- **Economically disadvantaged and other students each account for about 5 of the 10 points lost in math.** Poorer students are only about 1 in 7 of those tested, but their loss was about five times as large as other students’.
- **The growing share of economically disadvantaged students is not the main reason.** The change in the mix accounts for less than half a point.
- **Grades 5-8 reading fell too, but less than math.** Poorer students’ share proficient fell from 41% in 2022 to 27% in 2026, and only 5 of the 77 low-need districts with results for this group did worse. Other students were 79% proficient in both years. The group is small (66 tested in 2026, so one student is about 1.5 points), and its gap moved up and down along the way (5 points behind in 2024, 13 in 2025).
- **In grades 3-4 the reverse happened.** Poorer students closed most of their reading gap, a gain that built up over several years and is larger than chance would likely produce. Their math gap also narrowed, but the gain came in 2026 alone and could be chance (see the [main report](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/reports/academic-performance-report.md#grades-3-4-economically-disadvantaged-students-closed-most-of-the-gap)).
- **On the Algebra I Regents and in science, economically disadvantaged students trailed the same group in low-need districts.** In 2026 they were 21 points behind on the Algebra I Regents. Part of any 2026 Algebra I gap reflects Croton entering nearly its whole 8th grade for the exam. They also trailed on the Living Environment, Earth Science and Chemistry Regents.
- **Elsewhere at the high school the gaps were smaller, and economically disadvantaged students graduated at the same rate.** In English and Global History they were 7-9 points behind in 2026, but not clearly behind over 2022-2026. On AP (Advanced Placement) exams they were about 4-5 points behind in 2024 and 2025, on the courses with results shown. They graduated on time at the same rate as the same group in low-need districts (see the [main report](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/reports/academic-performance-report.md#poorer-students-fell-behind-in-middle-school-and-in-algebra-i-and-trailed-in-science)).

The data don’t show which families gained from rising wealth, so they can’t tell whether poorer students’ families shared in it. Other students also lost ground in math.

## The best-supported explanations: the expected boost was small, and the loss is specific to middle school math

**The best-supported explanations are that the expected boost was small to begin with and that the loss is specific to middle school math, for reasons the data don’t show.**

| Explanation | How well the evidence supports it |
| --- | --- |
| The expected boost was small to begin with | Strong |
| Croton’s wealth grew only a little faster than other low-need districts’ | Fairly strong. State tax records and federal tax returns agree; Census disagrees |
| Something specific to middle school math | Strong on where, unknown on why. Reading and the elementary school did better |
| Weaker classes moving up | Partial. The classes in grades 5-7 in 2026 were already about 7 points behind low-need districts in 4th grade. That doesn’t explain grade 7, where each of the last four classes fell further behind low-need districts between grade 6 and grade 7 ([initiatives write-up](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/initiatives/initiatives-report.md#middle-school-math-fell-behind-during-the-redesign)) |
| Too little math support for struggling students | Plausible, not tested. At the October 15, 2026 work session, the superintendent said less of the added support staffing had gone to math than to English ([video](https://www.youtube.com/watch?v=KowD7MxfTaw&t=5955s), [transcript](https://croton.news/transcript/boarddocs-DY7L7Q5535C6#t=5955), AI-generated) |
| Middle school program changes | Possible for the later losses. The decline began before most of them |
| Teacher turnover | No support in the [staffing review](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/staffing/staffing-report.md) |
| A delayed wealth effect still to come | Weak for current middle schoolers, possible for the youngest children |

**Croton also gained less in math than the low-need districts whose incomes grew fastest.**

| Grades 3-8 math, change in % proficient, 2022 to 2026 | Points |
| --- | --- |
| Typical of the 24 low-need districts with the fastest Census income growth, 2015-19 to 2020-24 (median growth 40%; 22 with grades 3-8 results) | +15.4 |
| Typical other low-need district | +11.7 |
| Croton-Harmon (income growth 51%) | +6.0 |

“Typical” is the median. Only 3 of the 22 with results did as badly as Croton. Most of the rise came in 2023, the first year of the new state tests and passing scores, when the typical low-need district gained about 11 points and Croton 5. The data can’t separate the new tests from recovery after the pandemic ([`wealth_timing.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_timing.ipynb), section 4).

The 4-point difference between the two groups of low-need districts is larger than the link between income and scores behind the income-only estimate of 0.1 to 1.6 points would suggest. But it is a raw comparison of two groups, chosen by Census income alone, with no allowance for chance or for other ways the districts differ. The estimate rests on about 615 districts, so it is the better guide.

## Questions for the district

1. Why did poorer students in grades 5-8 fall so far behind in math from 2024 on?
2. How many of them received extra math help each year since 2021-22?
3. What did the elementary school do for poorer students, and could any of it work at the middle school?

## Limits

- These are patterns across districts and groups, not proof of cause.
- The student groups overlap with others, such as students with disabilities, who also lost ground in grades 5-8 math. They went from about 6 points ahead of the same group in low-need districts in 2022 to about 17 behind in 2026 (about 55-75 students a year; [`wealth_timing.ipynb`](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth_timing.ipynb), section 5b). The data can’t separate the groups.
- Who counts as economically disadvantaged depends on enrollment in aid programs, which can change over time.
- The low-need figures here pool the students tested across districts. They include districts where the state withheld some grades’ results: in grades 5-8 math, about 10-15% of economically disadvantaged and 14-21% of other students tested are in districts with part of the band withheld, so which districts make up the comparison shifts between years. On a fixed set of districts that report every grade in both years, other students’ math change is about −8 rather than −7; economically disadvantaged students’ change and reading barely move. The figures also leave out a few low-need districts with no matching income data. So the gaps match the main report’s section on economically disadvantaged students but can differ by up to 0.6 points from its by-school figures and from the initiatives and staffing write-ups.
- **The delay test.** Districts whose state tax records grew fastest from 2012-13 to 2018-19 gained slightly less in math from 2022 to 2026, about 0.7 points less for each 10% of extra income growth. Districts whose Census income grew fastest from 2015-19 to 2018-22 gained slightly more, about 0.9 points in math and 1 point in reading. The test was run 20 ways (five income windows, two subjects, all districts or low-need districts only), so three clear results among them, against about one expected by chance, are weak evidence on their own.
- The delay test’s state tax windows cover about 635 districts, about 20 more than the roughly 615 behind the Census-based estimate. They keep districts with no Census income or with income at the Census top value ($250,001, the highest figure the Census publishes), whose growth the Census can’t measure.
- Most studies here cover low-income families or other countries. None looked specifically at well-off districts like Croton.
- IRS figures come by zip code and are split between districts in proportion to the number of census blocks in each. They stop at 2023.
- Croton’s Census samples are small. The wider area’s income grew more slowly than Croton’s, so its split between newcomers and existing residents may not match Croton’s exactly. Mortgage records leave out cash buyers and renters.

## Sources

- [NYSED School Report Card and assessment databases](https://data.nysed.gov/downloads.php), 2022-2026, and NYSED enrollment data, 2019 and 2026
- [NYSED School District Fiscal Profiles](https://www.nysed.gov/fiscal-analysis-research/school-district-fiscal-profiles) (income and spending per pupil), 1993-94 to 2024-25
- [Census American Community Survey, 5-year files](https://www2.census.gov/programs-surveys/acs/summary_file/), 2015-19 and 2020-24, and Census microdata for northwest Westchester
- [IRS zip code income data](https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi), tax years 2018-2023, and IRS migration files for Westchester, 2015-16 to 2022-23
- Federal mortgage (HMDA) records, 2018-2025
- The studies linked in the tables above

The local figures are worked out in the [wealth folder](https://github.com/croton-on-hudson/croton-harmon-academics/tree/main/wealth) of the project repository.

**Related:** [main report](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/reports/academic-performance-report.md) · [earlier estimate of the wealth effect](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/wealth/wealth-estimate-report.md) · [staffing changes](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/staffing/staffing-report.md) · [district initiatives](https://github.com/croton-on-hudson/croton-harmon-academics/blob/main/initiatives/initiatives-report.md)
