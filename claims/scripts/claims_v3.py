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
note('32','9th of 18 in 2024-25, the same as 2022 and 2024 (13th in 2023), so not lower than usual. Grades 3-4 math was never in the top six from 2022 to 2025 (7th in 2026). Misleading: a usual rank presented as a dip below a higher norm.')
note('33','grades 5-8 ranked 4th, 4th, 6th, 5th, 7th and grades 3-8 ranked 4th, 9th, 8th, 7th, 7th (2022-2026, pooled counts; 2023 is 8th of 17 if Garrison, whose grade 8 result was suppressed, is left out). Without grade 8: grades 5-7 ranked 4th, 3rd, 6th, 5th, 8th and grades 3-7 6th, 9th, 8th, 7th, 7th. "Top six" held for grades 5-8 through 2025 but not for grades 3-8 after 2022, with or without grade 8. Region data start in 2022, so "years and years" cannot be checked further back. | Same turn (about 21:35): "that\'s typically where our our students have landed", the source of the report\'s "typically".')
# Row 45's first note (from v2) gives the district's own figures; label them so they aren't read as checked facts
OLD45='Pass rate among test-takers fell 100% to 98% to 87% as participation rose 55% to 75% to 98%; share of whole class proficient rose 55% to 74% to 86%.'
assert OLD45 in byn['45']['notes_and_flags']
byn['45']['notes_and_flags']=byn['45']['notes_and_flags'].replace(OLD45,"District's figures (Fall 2026 report), not NYSED's: pass rate among test-takers fell 100% to 98% to 87% as participation rose 55% to 75% to 98%; share of whole class proficient rose 55% to 74% to 86% (NYSED: 83.6% of takers, 102 of 122; 84% of the grade).")
note('45','NYSED: 83.6% of PVC test-takers passed in 2026 (98.8% in 2025; state 60.3%), and 84% of the whole grade passed (102 of 121). The 87% cannot be reproduced. "Strong" holds only in part (verdict: Partly true).')
note('48','grade 6 was still 23 points above the state, so the scores were high but not consistent with the year before.')
fix('49','Algebra I 8th to 13th of 18, Earth Sci 7th to 13th of 15;','Algebra I 8th to 13th of 18; Earth Science 8th of 11 on the new exam, not comparable with 2025;')
fix('50','Both fell in 2026: Chem 3.70 to 3.37, APUSH 3.94 to 3.51. Moderate: false.','2021 to 2026: Chemistry 2.00 to 3.37 (+1.37 vs +0.69 worldwide, small groups); US History 3.09 to 3.51 (+0.42 vs +0.77 worldwide). Both fell in 2026 (from 3.70 and 3.94). Minor: partly true.')
byn['55']['exact_quote']=byn['55']['exact_quote'].replace("in '25-'26 you see","in the '25-'26, where you see")
# From YouTube captions of the 2022-2025 meetings that croton.news has no transcript for (see reappointment/search_captions.py).
YT='https://www.youtube.com/watch?v='
add(meeting_date='2022-11-03',meeting='BOE business meeting Nov 3, 2022',speaker='Administrator, not named in the captions',role='Probably John Griffiths, Asst. Supt.; unconfirmed',
    metric='Spring 2022 state test results, grades 3-8, vs PNW BOCES districts',stated_value='"very very favorable"; no figures given',
    exact_quote='very very favorable ... especially in the comparative analysis that I viewed against other component districts',comparison_to='PNW BOCES districts',video_link=YT+'UKXeJTgTzl8&t=6732s',
    notes_and_flags='Answer to a trustee asking when the annual performance report would come. Quote from YouTube automatic captions. CHECKED Dec 22, 2026: 5th of 18 in ELA (69.1%) and 4th of 18 in math (64.5%). Holds. No figures or date for a report were given. Grade 3 ELA was 13th of 18 (52.3%).',slide_source='none (spoken only)')
add(meeting_date='2025-11-06',meeting='BOE business meeting Nov 6, 2025 (CET data)',speaker='Presenter, not named in the captions',role='Probably Stephen Walker, Superintendent; unconfirmed',
    metric='Grade 3 to grade 4 ELA cohort growth',stated_value='every third-grade cohort improved by fourth grade',
    exact_quote='those cohorts proficiency percentages get better between third and fourth grade every year',comparison_to='own cohorts',video_link=YT+'OCB-OCObhIA&t=1218s',
    notes_and_flags='Presented as "evidence of a system that is improving". Quote from YouTube automatic captions. CHECKED Dec 22, 2026: Croton cohorts rose 8.3, 6.5 and 20.6 points (2022-23, 2023-24, 2024-25). The same cohorts rose 2.5, 2.1 and 11.5 statewide. Holds, and Croton gained more each time. Each grade takes a different test.')
add(meeting_date='2025-11-06',meeting='BOE business meeting Nov 6, 2025 (CET data)',speaker='Presenter, not named in the captions',role='Probably Stephen Walker, Superintendent; unconfirmed',
    metric='Grades 3 and 4 ELA regional rank 2024-25',stated_value='6th in grade 4, 7th in grade 3; "better than it\'s been in several years"',
    exact_quote='better than it\'s been in several years',comparison_to='18 PNW BOCES districts',video_link=YT+'OCB-OCObhIA&t=1261s',
    notes_and_flags='Quote from YouTube automatic captions. CHECKED Dec 22, 2026: NYSED counts give 6th in grade 4 and 8th in grade 3, both better than 2023 (9th, 9th) and 2024 (9th, 10th). Grade 4 was 5th in 2022. Mostly holds.')
add(meeting_date='2025-11-20',meeting='BOE work session Nov 20, 2025',speaker='Special education presenter, not named in the captions',role='Administrator; unconfirmed',
    metric='Students with disabilities, ELA grades 3-8',stated_value='19% to 33% proficient, 2023-24 to 2024-25; 6th in the region',
    exact_quote='a pretty remarkable increase from 19%',comparison_to='own history; PNW BOCES districts',video_link=YT+'gAnoJissRaQ&t=5730s',
    notes_and_flags='Quote from YouTube automatic captions. On Dec 4, 2025 the group was described as fifth in the region (eUDigHQncn8, 6232s). CHECKED Dec 22, 2026: NYSED counts give 20.9% (18 of 86) to 32.5% (27 of 83); the state rose 17.3 to 22.6%. The rise holds when said. It fell back to 21.2% (18 of 85) in 2026. Regional rank not checked: the project has no subgroup data for the other districts.')
# The CET data deck was presented Nov 6, 2025 (BoardDocs meeting list and the opening of the video), not Nov 5.
for r in rows:
    if r['meeting_date']=='2025-11-05': r['meeting_date']='2025-11-06'
# Rows 39-42 were logged from slides. The captions show the same claims were also said aloud.
for n,v,t in (('39','OCB-OCObhIA',1325),('40','OCB-OCObhIA',1303),('41','eUDigHQncn8',5591),('42','eUDigHQncn8',5695)):
    assert not byn[n]['video_link']; byn[n]['video_link']=YT+f'{v}&t={t}s'
# Corrections from the Dec 22, 2026 fact-check of every claim.
byn={r['#']:r for r in rows}
def fix(n, **k):
    r = byn[n]
    for col, (old, new) in k.items():
        if old is None: r[col] = new
        else:
            assert old in r[col], (n, col, old); r[col] = r[col].replace(old, new)
fix('5', slide_source=('p.~20', 'p.18'))
for n in ('26', '27'):
    fix(n, transcript_vs_slide=(None, 'MATCHES SLIDE (see claims 60 and 61)'), slide_source=(None, 'https://croton.news/document/8519'))
fix('41', slide_source=('p.4,12', 'p.7,11'))
fix('42', slide_source=('p.7-8', 'p.9-11'))
fix('48', meeting=(None, "Superintendent's Report: PVC data (slides)"), slide_source=(None, 'PVC deck, Dec 4, 2025, p.11'))
fix('16', notes_and_flags=('College Board changed APUSH/AP scoring in 2025; national score distributions shifted. Worth checking against national 2025 APUSH results.', 'AP US History was not among the nine subjects College Board rescored in 2025.'))
fix('11', notes_and_flags=('Holds when said.', 'Holds when said. The "719" quote is at t=3189.'))
fix('1', notes_and_flags=(None, 'CHECKED Dec 22, 2026: College Board\'s 2024 national Honor Roll report lists Croton-Harmon High School as "Platinum with Access".'))
for n in ('17', '24'):
    fix(n, notes_and_flags=('"1 of 3 in the region" cannot be checked because the 2024 list was taken down.', '"1 of 3 in the region" is confirmed by College Board\'s 2024 national report: Croton, John Jay (Katonah-Lewisboro) and North Salem.'))
for n in ('52', '54'):
    fix(n, speaker=(None, 'Stephen Walker'), role=(None, 'Superintendent (transcript label "Speaker 6"; attributed from context, not confirmed on video)'))
fix('58', meeting=('BOE meeting Nov 19, 2026', 'BOE work session Nov 19, 2026'))
fix('64', notes_and_flags=('6th only on NYSED combined figure, which is blank for Katonah-Lewisboro.', '6th only on the deck\'s unweighted average of the six grade rates, which puts Garrison (90 students) below Croton.'))
fix('71', notes_and_flags=('rose 8.3, 6.5 and 20.6 points', 'rose 8.2, 6.6 and 20.6 points'))
fix('71', notes_and_flags=('rose 2.5, 2.1 and 11.5 statewide', 'rose 2.5, 2.2 and 11.5 statewide'))
# December 23, 2026 review: the January 8 version of the AP Environmental Science claim holds when said; slide quotes for 48-51.
fix('15', notes_and_flags=('Moderate: misleading.', 'Accurate when said, missing context; the Fall 2026 version [51] is misleading.'))
fix('48', role=(None, 'Slide deck'), exact_quote=(None, '"Consistently strong proficiency across all grade levels in 2024-25." (slide text, PVC deck, Dec 4, 2025, p.11)'))
fix('49', exact_quote=(None, '"Regents proficiency ranks steadily in the PNW BOCES and full region." (slide text, Fall 2026 data report, p.20)'))
fix('50', exact_quote=(None, '"Excellent growth in AP Chemistry, AP US History." (slide text, Fall 2026 data report, p.20)'))
fix('51', exact_quote=(None, '"Significant growth in AP Environmental Science with Project-based curriculum." (slide text, Fall 2026 data report, p.20)'))
fix('26', video_link=('t=9186s', 't=9501s'), transcript_link=('#t=9186', '#t=9501'))  # 9186 is where the speaker's turn starts; the quote is at 9501
fix('22', role=('CET assistant principal (guess)', 'CET assistant principal'))
fix('59', video_link=(None, 'https://www.youtube.com/watch?v=2-4Ns3qUSeA&t=2983s'), transcript_link=(None, 'https://croton.news/transcript/boarddocs-DYTJ4B4B5594#t=2983'))
# Transcript timestamps for the October 15, 2026 quotes (checked December 23, 2026 against boarddocs-DY7L7Q5535C6)
for n, t in (('52', 3812), ('53', 3878), ('54', 4020), ('55', 5234), ('56', 6234), ('57', 6288)):
    fix(n, transcript_link=('DY7L7Q5535C6', f'DY7L7Q5535C6#t={t}'))
# December 24, 2026: claims found in a second search of the YouTube captions of the 2024-2025 meetings.
add(meeting_date='2025-09-18',meeting='BOE work session Sep 18, 2025 (building goals)',speaker='High school administrator, not named in the captions',role='Administrator; unconfirmed',
    metric='Students in interdisciplinary courses, CHHS, 2025-26',stated_value='about 250 students, more than half the school',
    exact_quote='we now have approximately 250 of our students enrolled in one or more interdisciplinary classes this year ... more than half of our students are taking one or more of these classes',
    comparison_to='own enrollment',video_link=YT+'uSlP_QSKds0&t=6400s',
    notes_and_flags='Quote from YouTube automatic captions. CHECKED Dec 24, 2026: the count is not public. It is consistent with the school profile\'s enrollment of 484 for 2025-26 (250 is 52%). At the March 27, 2025 budget presentation the high school had projected "almost 300 discrete students" of about 500 for 2025-26 (awSTEKQyTaU, 6725s). On Sep 19, 2024 it said about 60% of 9th graders took at least one such course (v0IqVG732zQ, 3491s).',
    slide_source='none (spoken only)')
add(meeting_date='2025-11-06',meeting='BOE business meeting Nov 6, 2025 (CET data)',speaker='Administrator, not named in the captions',role='Unconfirmed; refers to the superintendent in the third person',
    metric='CET ELA results on non-fiction questions vs demographically similar schools',stated_value='outscored many similar schools in the region by more than 15% on ELA non-fiction questions',
    exact_quote='specifically in the area of um ELA questions around non-fiction text, we had outscored many of the similar schools by more than 15%',
    comparison_to='demographically similar PNW BOCES schools',video_link=YT+'OCB-OCObhIA&t=2053s',
    notes_and_flags='Quote from YouTube automatic captions. CHECKED Dec 24, 2026: cannot be verified. Results by question type come from a regional data tool, not from NYSED\'s public files, and the comparison schools were not named.',
    slide_source='none (spoken only)')
# December 24, 2026: claims in the positive-claims catalog that had no row here (slide takeaways and two spoken statements).
CET='https://resources.finalsite.net/images/v1768418291/chufsdorg/ugj17zszsmhayq4vdgpl/SuperintendentsReport-CETDataPresentationNovember6th2025.pdf'
JAN='https://resources.finalsite.net/images/v1770059307/chufsdorg/qv7yy6srkklwmydl4a5d/SuperintendentReport-January8th2026.pdf'
FALL='https://resources.finalsite.net/images/v1793037278/chufsdorg/bmql97skcorxt8q2dhfv/CHUFSDDataReport-Fall2026_v10262026.pdf'
OCTV=YT+'KowD7MxfTaw'
add(meeting_date='2025-11-06',meeting="Superintendent's Report: CET data (slides)",speaker='Stephen Walker / CET (deck)',role="Superintendent's report deck",
    metric='Grades 3-4 ELA proficiency trend, 2023-2025',stated_value='"Trend of increased proficiency in Grades 3 & 4 over the past 3 years"',
    exact_quote='Takeaway: "Trend of increased proficiency in Grades 3 & 4 over the past 3 years." (slide text, CET deck, Nov 6, 2025, p.10)',
    comparison_to='None',video_link=YT+'OCB-OCObhIA&t=1345s',
    slide_value='as stated',transcript_vs_slide='MATCHES SLIDE (spoken: "we see a trend clearly of increased proficiency in grades three and four over the past 3 years", YouTube automatic captions)',
    slide_source=CET+' p.10',
    notes_and_flags='CHECKED Dec 24, 2026: grades 3-4 ELA rose 58% to 60% to 74% (2023-2025), and the lead over the state grew from 11 to 20 points. Holds. The Apr 9, 2026 spoken version (claim 21, "steady increase" in both grades) is partly true because grade 4 was not steady.')
add(meeting_date='2026-01-08',meeting="Superintendent's Report: CHHS data (slides)",speaker='Stephen Walker / CHHS (deck)',role="Superintendent's report deck",
    metric='AP scores, general trend',stated_value='"General trend of consistently strong performance on many AP exams and increasing average performance on many AP exams"',
    exact_quote='Takeaway: "General trend of consistently strong performance on many AP exams and increasing average performance on many AP exams." (slide text, CHHS deck, Jan 8, 2026, p.18)',
    comparison_to='None',video_link=YT+'TzciddgWZcE&t=3289s',transcript_link='https://croton.news/transcript/yt-TzciddgWZcE#t=3289',
    slide_value='as stated',transcript_vs_slide='MATCHES SLIDE (spoken by Dr. Laura Dubak: "We have a general trend of consistently strong performance on many of our AP exams and increasing average performance on many other AP exams. So, we\'re on a strong upward trend.")',
    slide_source=JAN+' p.18',
    notes_and_flags='CHECKED Dec 24, 2026: in 2025, 15 of 17 subjects gained ground on the worldwide average and 15 of 17 were above it. Holds when said. In 2026, 16 of 17 lost ground (positive_claims_checks.ipynb).')
add(meeting_date='2026-04-09',meeting='Work Session (budget)',speaker='Laura Dubak',role='HS principal',
    metric='Vision and budget as the cause of results',stated_value='vision and budget "translating into measurable results"',
    exact_quote='"So this slide highlights how our vision and the supporting budget is translating into measurable results for our students. So we have always believed that the instructional practices and programs that have sprung from our vision would naturally lead to these excellent results."',
    comparison_to='None',video_link=YT+'Y_KIyzHCnbs&t=8635s',transcript_link='https://croton.news/transcript/yt-Y_KIyzHCnbs#t=8635',
    transcript_vs_slide='SPOKEN; introduces the slide with the English Regents rank (claim 23) and AP Platinum (claim 24)',
    notes_and_flags='Quote from the croton.news AI transcript (her turn starts at t=8630). CHECKED Dec 24, 2026: cannot be verified. No public data could show that the vision and budget caused these results; the English Regents rank and AP Platinum she cited show levels, not a cause.')
add(meeting_date='2026-10-15',meeting='BOE meeting Oct 15, 2026 (Fall 2026 data report)',speaker='District (deck)',role='District data report',
    metric='Grades 3-8 ELA cohort growth from grade 3 to 2026',stated_value='"each cohort demonstrates an increase in proficiency"',
    exact_quote='"Consistent growth in cohorts\' achievement - each cohort demonstrates an increase in proficiency from first time testing in 3rd grade to their Spring 2026 test results." (slide text, Fall 2026 data report, p.3)',
    comparison_to='own cohorts',video_link=OCTV+'&t=3837s',transcript_link=OCT+'#t=3837',
    transcript_vs_slide='MATCHES SLIDE (spoken by Stephen Walker, transcript label "Speaker 6": "each cohort\'s proficiency increased from the time they first took the New York State ELA assessment in grade three up through spring of twenty twenty six")',
    slide_source=FALL+' p.3',
    notes_and_flags='CHECKED Dec 24, 2026: every cohort rose. Against the same cohort statewide, 4 of 5 gained 2 to 17 points more; the grade 8 cohort (from grade 4 in 2022) matched the state (-1). Holds. Each grade takes a different test (positive_claims_checks.ipynb).')
add(meeting_date='2026-10-15',meeting='BOE meeting Oct 15, 2026 (Fall 2026 data report)',speaker='District (deck)',role='District data report',
    metric='Grades 3-8 math cohort growth from grade 3 to 2026',stated_value='cohorts "remained the same or slightly better"',
    exact_quote='"Cohorts remained the same or slightly better from their first time testing in 3rd grade to their Spring 2026 test results." (slide text, Fall 2026 data report, p.11)',
    comparison_to='own cohorts',video_link=OCTV+'&t=5050s',transcript_link=OCT+'#t=5050',
    transcript_vs_slide='MATCHES SLIDE (spoken by Dr. Laura Dubak: "each cohort remained the same or slightly better from their first time testing in third grade to their spring twenty twenty six test results")',
    slide_source=FALL+' p.11',
    notes_and_flags='CHECKED Dec 24, 2026: true in raw numbers (changes of 10, 0, 24, 0 and 3 points). Against the state, the 2026 7th graders lost 11 points of ground; the 2026 6th graders gained 25, from an unusually low start (47% in 2023). In grade 8 the state figure leaves out the 38% of its 8th graders who took only the Algebra I Regents. Partly true.')
add(meeting_date='2026-10-15',meeting='BOE meeting Oct 15, 2026 (Fall 2026 data report)',speaker='District (deck)',role='District data report',
    metric='Grades 3-4 math proficiency',stated_value='"Grades 3-4 math proficiency has increased"',
    exact_quote='"Grades 3-4 math proficiency has increased." (slide text, Fall 2026 data report, p.11)',
    comparison_to='None',video_link=OCTV+'&t=5085s',transcript_link=OCT+'#t=5085',
    transcript_vs_slide='MATCHES SLIDE (spoken by Dr. Laura Dubak: "grades three to four math proficiency has increased")',
    slide_source=FALL+' p.11',
    notes_and_flags='CHECKED Dec 24, 2026: 67.6% (2024) to 75.5% (2026), while the state went from 56.0% to 59.8%, so about half the rise was statewide. Holds.')
add(meeting_date='2026-10-15',meeting='BOE meeting Oct 15, 2026 (Fall 2026 data report)',speaker='District (deck)',role='District data report',
    metric='AP English, Math and Art scores',stated_value='"Consistently strong AP English, Math, and Art scores"',
    exact_quote='"Consistently strong AP English, Math, and, Art scores." (slide text, Fall 2026 data report, p.20)',
    comparison_to='None',video_link=OCTV+'&t=6297s',transcript_link=OCT+'#t=6297',
    transcript_vs_slide='MATCHES SLIDE (spoken by Dr. Laura Dubak: "very consistently high AP English, math, and art scores")',
    slide_source=FALL+' p.20',
    notes_and_flags='CHECKED Dec 24, 2026: English Language, English Literature, Calculus AB, Calculus BC, Statistics and 2-D Art and Design were above the worldwide average in each year, 2024-2026 (positive_claims_checks.ipynb). Holds.')
add(meeting_date='2026-10-15',meeting='BOE meeting Oct 15, 2026 (Fall 2026 data report)',speaker='Stephen Walker',role='Superintendent',
    metric='Added intervention and support staffing, ELA vs math',stated_value='less of the added staffing has gone to math than to ELA',
    exact_quote='The the majority of that staffing has gone in the direction of English language arts intervention and support, Less of it, by percentage and by FTE has gone toward math intervention and support. So as we get into the budget cycle, I think that\'s something that we\'ll wanna take a look at.',
    comparison_to='ELA staffing',video_link=OCTV+'&t=5986s',transcript_link=OCT+'#t=5986',
    transcript_vs_slide='SPOKEN ONLY ("I just wanna add one other consideration that we didn\'t put on a slide")',
    notes_and_flags='Quote from the croton.news AI transcript (his turn starts at t=5955). Fact F-DIST-OTHR-01. Not a claim of good results: offered as one possible factor behind weaker math, to be weighed in the next budget. CHECKED Dec 24, 2026: cannot be verified. Public staffing data do not split the added intervention staff by subject.')
# December 24, 2026: the May 2026 budget newsletter's credit to the Vision Map (Vision Map chapter). A district
# publication mailed to residents, not a claim made to the board.
BUDGET='https://resources.finalsite.net/images/v1778611108/chufsdorg/vat2icnugtc8ja5ymbmu/_ProposedBudgetStatement2026-27.pdf'
add(meeting_date='2026-05-12',meeting='Proposed budget statement 2026-27 (budget newsletter, May 2026)',speaker='District (newsletter)',role='District publication',
    metric='Grades 3-8 ELA proficiency credited to the Vision Map',stated_value='"sustained growth in student performance"; 76% in 2024-25, "highest in over a decade"',
    exact_quote='"Croton-Harmon\'s ELA success is rooted in the district\'s Vision Map, which has guided teaching and learning for the past three years through its focus on an innovative professional culture, genuine interdisciplinary learning, and faculty-to-faculty collaboration. ... The result is sustained growth in student performance, evidence of a system where collaboration, creativity, and coherence drive meaningful achievement." Chart beside it: "76% ELA proficiency (Grades 3-8), highest in over a decade." (newsletter p.3, PDF p.6)',
    comparison_to="own past",slide_value='67% (2018-19), 69% (2021-22), 67% (2022-23), 68% (2023-24), 76% (2024-25)',
    transcript_vs_slide='PRINTED ONLY (district newsletter; PDF uploaded May 12, 2026)',slide_source=BUDGET+' p.6',
    notes_and_flags='CHECKED Dec 24, 2026: grades 3-8 ELA 75.9% in 2025; the lead over the state was 22.7 points, the same as in 2022 (22.6), so the rise was statewide. In 2026 it fell to 68.9% (lead 21.0). The "decade" comparison crosses the 2023 test change. Misleading. Same 2025 high as claims 31, 39 and 43.')
w=csv.DictWriter(open(OUT,'w',newline=''),fieldnames=F); w.writeheader(); w.writerows(rows); print(len(rows))
