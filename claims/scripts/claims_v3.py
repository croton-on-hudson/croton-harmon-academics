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
    metric='AP Recognition at CHHS',stated_value='(slide title only; content is an image)',slide_value='AP Recognition at CHHS',
    slide_source="BoardDocs: Superintendent's Report - October 10, 2024.pdf p9; 2024-25 Year in Review Jun 12, 2025 p7",
    notes_and_flags='Image-only slide; values not read (needs OCR or visual check).')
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
w=csv.DictWriter(open(OUT,'w',newline=''),fieldnames=F); w.writeheader(); w.writerows(rows); print(len(rows))
