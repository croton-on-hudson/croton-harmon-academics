# Builds claims_v3.csv from claims_v2.csv: fixes the Fall 2026 report date and adds claims found in the
# all-meetings pass (croton.news /transcript/boarddocs-*, /document/*, and BoardDocs pfiles read via browser).
import csv
import os; D=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(D,'..','claims_v2.csv'); OUT=os.path.join(D,'..','claims_v3.csv')
rows=list(csv.DictReader(open(SRC))); F=list(rows[0].keys())
OCT='https://croton.news/transcript/boarddocs-DY7L7Q5535C6'
for r in rows:
    if r['meeting_date'].startswith('2026-11 (Fall'):
        r['meeting_date']='2026-10-15'; r['meeting']='BOE meeting Oct 15, 2026 (Fall 2026 data report)'
        if not r['transcript_link']: r['transcript_link']=OCT
        r['notes_and_flags']=(r['notes_and_flags']+' | DATE FIXED in v3: presented Oct 15, 2026 (was "2026-11").').strip(' |')
def add(**k):
    r={f:'' for f in F}; r.update(k); r['#']=str(len(rows)+1); rows.append(r)
add(meeting_date='2026-10-15',meeting='BOE meeting (Fall 2026 data report)',speaker='Dr. Laura Dubak',role='Asst. Supt. (speaker label per AI transcript; verify)',
    metric='3-8 ELA trajectory vs state',stated_value='mirrors state; >=20 pts above state each year',
    exact_quote='achievement trajectory mirrors that of the statewide data ... while remaining at least 20 points higher than the statewide average each year',
    comparison_to='NYS average',transcript_link=OCT,
    notes_and_flags='ADMISSION: district itself says ELA moves with the state. Undercuts Nov/Dec 2025 "highest in over a decade" framing as district-driven.')
add(meeting_date='2026-10-15',meeting='BOE meeting (Fall 2026 data report)',speaker='Stephen Walker',role='Superintendent',
    metric='Share of grades 3-8 not proficient',stated_value='25-30%, consistent for many years',
    exact_quote='[25-30% not proficient] has been consistent ... many years; wants a rise that lasts more than a single year and even if the statewide average ... declines',
    comparison_to='own history; NYS',transcript_link=OCT,
    notes_and_flags='ADMISSION: implicitly concedes the 2024-25 jump (68%->76%) was a single-year move that tracked the state.')
add(meeting_date='2026-10-15',meeting='BOE meeting (Fall 2026 data report)',speaker='Dr. Laura Dubak',role='Asst. Supt.',
    metric='CET grade 3-4 ELA gap to state',stated_value='11-15 pts in prior years; widened to 20 pts over past two years',
    exact_quote='in prior years ... 11-15%, has widened to 20% over the past two years',comparison_to='NYS average',transcript_link=OCT,
    notes_and_flags='Compare with Apr 9, 2026 slide claim of 17%/25% over state (chart image, unverified). Check vs NYSED data.')
add(meeting_date='2026-10-15',meeting='BOE meeting (Fall 2026 data report)',speaker='Dr. Laura Dubak',role='Asst. Supt.',
    metric='3-8 math vs state and region, 2025-26',stated_value='state up slightly, district down slightly; 5-8 math declining slightly vs region',
    exact_quote="we would expect that when New York State improves, we will too and vice versa ... in '25-'26 you see the state average going up slightly while we're going down slightly ... declining slightly when compared to the region ... not necessarily a significant decline",
    comparison_to='NYS; PNW region',transcript_link=OCT,
    notes_and_flags='ADMISSION + KEY FOR TREND ANALYSIS: trend-adjusted math fell in 2025-26. Spoken framing ("not significant") softer than slide ("declining when compared to the region").')
add(meeting_date='2026-10-15',meeting='BOE meeting (Fall 2026 data report)',speaker='Dr. Laura Dubak',role='Asst. Supt.',
    metric='Regents regional rankings caveats',stated_value='2021-22 inflated by exemptions; rank 10th can be 97.1 vs 97.2',
    exact_quote='the difference between a 97.1 proficiency and 97.2',comparison_to='PNW region',transcript_link=OCT,
    notes_and_flags='Undercuts Jan 8, 2026 "2nd in region" emphasis (see English Regents rows): ranks among near-ties carry little meaning. 2021-22 baseline is not comparable.')
add(meeting_date='2026-10-15',meeting='BOE meeting (Fall 2026 data report)',speaker='Dr. Laura Dubak',role='Asst. Supt.',
    metric='AP scores vs NY and global, weak subjects',stated_value='most above NY & global; biology, physics, world languages need attention',
    exact_quote='most AP scores are above New York State and global averages last year',comparison_to='NYS; global',transcript_link=OCT,
    notes_and_flags='Spoken caveat about weak subjects not on slide.')
add(meeting_date='2026-11-19',meeting='BOE meeting Nov 19, 2026 (CET literacy)',speaker='Dr. Laura Dubak',role='Asst. Supt.',
    metric='CET grade 3-4 ELA vs state trend',stated_value='mirrors state trends',
    exact_quote='grades three to four ELA proficiency scores have generally mirrored state proficiency trends ... do we go up when the state scores go up? Do we go down when the state scores go down? And we\'ve been pretty steady in that regard.',
    comparison_to='NYS',transcript_link='https://croton.news/transcript/boarddocs-DZBKJW522927',
    notes_and_flags='ADMISSION: contradicts Nov 6, 2025 / Apr 9, 2026 attribution of grade 3-4 gains to CET work / Vision Map ("steady increase").')
add(meeting_date='2026-11-05',meeting='BOE meeting Nov 5, 2026',speaker='Stephen Walker',role='Superintendent',
    metric='Reporting calendar',stated_value='Oct report first of standard calendar; Ren Star report Jan/Feb 2027',exact_quote='',comparison_to='',
    notes_and_flags='Not a performance claim; context. Watch for Jan/Feb 2027 Ren Star report.')
add(meeting_date='2026-04-09',meeting='BOE budget meeting Apr 9, 2026',speaker='(slide)',role='District',
    metric='College applications per student, class of 2026',stated_value='16% increase; 8.9 (2023) vs 13.3 (2026)',
    slide_value='16% increase; 8.9 vs 13.3',slide_source='croton.news/document/8519; BoardDocs pfiles DSYLZB58F456',
    notes_and_flags='INTERNAL ERROR ON THE SLIDE ITSELF: 8.9 -> 13.3 is +49%, not +16%. Not a transcription slip.')
add(meeting_date='2026-04-09',meeting='BOE budget meeting Apr 9, 2026',speaker='(slide)',role='District',
    metric='Students accepted to highly selective colleges, 2022-2025',stated_value='64 distinct CHHS students',
    slide_value='64',slide_source='croton.news/document/8519',notes_and_flags='No denominator or definition of "highly selective" on slide.')
for metric,val in [('Grades 3-4 math rank, 2024-25','9th of 18 (70.82%)'),('Grades 5-8 math rank, 2024-25','5th of 18 (73.63%)'),('Grades 3-8 math rank, 2024-25','6th of 18 (72.69%)')]:
    add(meeting_date='2026-06-11',meeting='BOE meeting Jun 11, 2026 (math data)',speaker='(slide)',role='District',metric=metric,stated_value=val,
        slide_value=val,comparison_to='PNW region (18 districts)',slide_source='croton.news/document/7646; BoardDocs DUWSFN727DCD "Croton-Harmon Math Data 2026.pdf"',
        notes_and_flags='No state values on slides; proficiency = Level 3/4.')
add(meeting_date='2026-08-27',meeting="BOE meeting Aug 27, 2026 (Superintendent's report)",speaker='(slide)',role='Superintendent',
    metric='US News ranking',stated_value='#9,125 national, #295 NY; score 49.15; math prof. 85%, reading 94%',
    slide_value='as stated',slide_source='croton.news/document/7113',comparison_to='national; NY',
    notes_and_flags='US News proficiency figures differ from NYSED 3-8 figures (US News uses HS assessments). Not a district-computed metric.')
add(meeting_date='2026-08-27',meeting="BOE meeting Aug 27, 2026 (Superintendent's report)",speaker='(slide)',role='Superintendent',
    metric='AP Honor Roll',stated_value='2023 Gold; 2024, 2025 Platinum',slide_value='as stated',slide_source='croton.news/document/7113',
    notes_and_flags='College Board recognition; also shows NYSED statement on AP data.')
add(meeting_date='2022-10-06',meeting="BOE meeting Oct 6, 2022 (Superintendent's report)",speaker='Stephen Walker',role='Superintendent',
    metric='National Blue Ribbon School',stated_value='CHHS recognized 2022 NBR School',slide_value='CHHS Recognized as a 2022 National Blue Ribbon School',
    slide_source="BoardDocs: Superintendent's Report - October 6, 2022 BOE Meeting.pdf, p3",
    notes_and_flags='Only academic-recognition item found in 2022-2023 superintendent report text. NBR "Exemplary High Performing" is based on state test data (verify category).')
add(meeting_date='2024-10-10 / 2025-06-12',meeting="Superintendent's reports",speaker='Stephen Walker',role='Superintendent',
    metric='AP Recognition at CHHS',stated_value='AP School Honor Roll 2024 figures, same as claims 2-4 (Jun 2025 slide)',slide_value='AP Recognition at CHHS',
    slide_source="BoardDocs: Superintendent's Report - October 10, 2024.pdf p9; 2024-25 Year in Review Jun 12, 2025 p7",
    notes_and_flags='Jun 12, 2025 slide read by eye: 88% (105/120), 76% (91/120), 50% (60/120), Platinum. The Oct 10, 2024 slide is image-only and not read. See claim 69 for what was said on Jun 12, 2025.')
add(meeting_date='2025-06-12',meeting='BOE business meeting Jun 12, 2025 (year in review)',speaker='Stephen Walker',role='Superintendent',
    metric='AP School Honor Roll as a sign of academic quality',stated_value='2024 Platinum award: "as good as it gets"',
    exact_quote="among the numerous recognitions that our students receive from an academic perspective, that's as good as it gets. It really is. Uh and I think represents the quality of the system in a number of different ways, not only from an academic perspective, but from an equity perspective",
    video_link='https://www.youtube.com/watch?v=P-88M8ja7EA&t=3541s',
    slide_value='AP School Honor Roll 2024: 88% (105/120), 76% (91/120), 50% (60/120), Platinum',
    slide_source='BoardDocs: 2024-25 Year in Review Jun 12, 2025 p7',
    notes_and_flags="Quote from YouTube automatic captions (croton.news has no transcript). Said about 44 minutes before the board voted on his new term. MISLEADING BY OMISSION, NOT FALSE: Platinum is College Board's top level, but AP covers the high school only, and weaker 2024 results already public were not mentioned.")
# Results of checks against NYSED and College Board data, done after the claims were logged (Dec 22, 2026).
# Verdicts for every claim: trend-adjusted/claims_verdicts.csv
byn={r['#']:r for r in rows}
def fix(n,old,new):
    f=byn[n]['notes_and_flags']; assert old in f,(n,old); byn[n]['notes_and_flags']=f.replace(old,new)
def note(n,t):
    byn[n]['notes_and_flags']=(byn[n]['notes_and_flags']+' | CHECKED Dec 22, 2026: '+t).strip(' |')
fix('47','NY not checkable','above New York in 12 of 18 subjects, from the averages printed on the AP slides')
fix('49','below state in 2026','below state in 2026 (65% vs 73% on the same exam; 66% if the new chemistry exam is counted too)')
fix('54','(chart image, unverified). Check vs NYSED data.','(leads of 16 and 25 points, not increases).')
fix('58','Nov 6, 2025','Nov 5, 2025')
note('19','Croton 70.5% vs state 54.1%, a lead of 16 points, not an increase.')
note('20','Croton 78.6% vs state 54.1%, a lead of 25 points, not an increase.')
note('52','gap vs state 22.6, 19.4, 22.1, 22.7, 21.0 points (2022-2026), so just under 20 in 2023.')
note('53','ELA not proficient 30.9, 32.7, 31.6, 24.1, 31.1% (2022-2026): above 30% in every year but 2025.')
note('54','grades 3-4 ELA lead 16.0, 11.2, 15.3, 20.3, 20.2 points (2022-2026). Holds.')
note('55','math 2025 to 2026: state 55.1 to 55.8%, Croton 72.7 to 70.6%. Holds.')
note('58','direction holds, but the lead over the state grew 9 points from 2023 to 2026.')
note('62','9th, 70.75%. Holds.')
note('63','5th, 73.62%. Holds.')
note('64','7th when grades are summed (72.69%). 6th only on NYSED combined figure, which is blank for Katonah-Lewisboro.')
note('67','on the NYSED list of 20 New York schools for 2022. Holds.')
# Second full check, Dec 22, 2026: every claim rechecked against NYSED counts, the slides, the transcripts and College Board.
note('9','tied for 7th of 17 on NYSED counts. The top third is 1st to 6th. False.')
note('11','course enrollments rose every year, 499 to 719 (2021-2025). Holds when said.')
note('12','AB has been above 4 since 2022 (3.21 in 2021). Holds.')
fix('14','Minor: misleading.','Accurate when said: the average rose every year from 2.00 in 2021 to 3.70 in 2025.')
fix('16','lowest of 3 years.','below 2024 and 2025 but above 2021-2023 (2.87 to 3.09). True when said.')
for n in ('17','24'):
    note(n,'7% is right for the 2024 award (about 7% of nearly 16,000 eligible schools); it was 8% for 2025. "1 of 3 in the region" cannot be checked because the 2024 list was taken down. On the 2025 list Croton is one of two in the region, with John Jay (Katonah-Lewisboro).')
note('21','grade 3 rose each year 2022-2025; grade 4 went 67, 61, 62, 79. Partly right. The lead over the state for grades 3-4 grew 9 points from 2023 to 2025.')
note('22','grades 3-4 combined 59.1% (2023) to 70.8% (2025), above the state every year. Holds from the 2023 low; the lead over the state was larger in 2022 (20.0) than in 2025 (11.6).')
note('32','9th of 18 in 2024-25, the same as 2022 and 2024 (13th in 2023), so not lower than usual.')
note('33','grades 5-8 ranked 4th, 4th, 6th, 5th, 7th and grades 3-8 ranked 4th, 8th, 8th, 7th, 7th (2022-2026, summed counts). "Top six" held for grades 5-8 through 2025 but not for grades 3-8 after 2022.')
note('45','NYSED: 83.6% of PVC test-takers passed in 2026 (98.8% in 2025; state 60.3%), and 84% of the whole grade passed (102 of 121). The 87% cannot be reproduced. "Strong" mostly holds.')
note('48','grade 6 was still 23 points above the state, so the scores were high but not consistent with the year before.')
fix('49','Algebra I 8th to 13th of 18, Earth Sci 7th to 13th of 15;','Algebra I 8th to 13th of 18; Earth Science 8th of 11 on the new exam, not comparable with 2025;')
fix('50','Both fell in 2026: Chem 3.70 to 3.37, APUSH 3.94 to 3.51. Moderate: false.','2021 to 2026: Chemistry 2.00 to 3.37 (+1.37 vs +0.69 worldwide, small groups); US History 3.09 to 3.51 (+0.42 vs +0.77 worldwide). Both fell in 2026 (from 3.70 and 3.94). Minor: partly true.')
byn['55']['exact_quote']=byn['55']['exact_quote'].replace("in '25-'26 you see","in the '25-'26, where you see")
w=csv.DictWriter(open(OUT,'w',newline=''),fieldnames=F); w.writeheader(); w.writerows(rows); print(len(rows))
