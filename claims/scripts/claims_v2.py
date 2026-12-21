import csv
J8='https://resources.finalsite.net/images/v1770059307/chufsdorg/qv7yy6srkklwmydl4a5d/SuperintendentReport-January8th2026.pdf'
CET='https://resources.finalsite.net/images/v1768418291/chufsdorg/ugj17zszsmhayq4vdgpl/SuperintendentsReport-CETDataPresentationNovember6th2025.pdf'
PVC='https://resources.finalsite.net/images/v1768418291/chufsdorg/yhxbb1fqmbrnninoay9g/SuperintendentsReport-PVCDataPresentationDecember4th2025.pdf'
F26='https://resources.finalsite.net/images/v1793037278/chufsdorg/bmql97skcorxt8q2dhfv/CHUFSDDataReport-Fall2026_v10262026.pdf'
NA=('','NO SLIDE FOUND','Deck not public outside BoardDocs (blocked)')
# idx -> (slide_value, slide_check, slide_source)
U={
1:('Jan 8 deck p.16: 2024 AP Honor Roll Platinum + AP Access Award certificate','MATCHES',J8+' p.16'),
6:('','NO SLIDE FOUND','Jan 8 deck has no grade-level Algebra I data; Fall 2026 report p.~20 gives Algebra I: 2024 55% of 8th graders took it, 100% passed; 2025 75% took, 98% passed'),
7:('English Regents vs NYS: 18-19 97.8% vs 84%; 21-22 97.9% vs 81%; 22-23 91.4% vs 77%; 23-24 93.5% vs 79%; 24-25 94.6% vs 75%','MATCHES WHAT HE SAID, BUT OMITS CONTEXT: 2024-25 district +1.1 pts while state -4 pts, as stated. Earlier years: 22-23 district -6.5 vs state -4; 23-24 district +2.1 vs state +2. District is still below its 2018-19 (97.8) and 2021-22 (97.9) levels; gap to state widened mainly because the state fell (13.8 to 19.6 pts).',J8+' p.3'),
8:('English Regents 2024-25 regional table: District 1 96%, Croton-Harmon 95%, District 3 95% (17 rows shown for 18 listed districts)','PARTLY: tied with District 3 at 95% (rounded); slide shows 17 ranked rows although 18 PNW districts are listed.',J8+' p.4'),
9:('Global Regents vs NYS: 18-19 93.2% vs 79%; 21-22 92.6% vs 80%; 22-23 88.3% vs 74%; 23-24 90.6% vs 77%; 24-25 92.3% vs 76%','MATCHES: 2024-25 district +1.7 vs state -1. District still below 2018-19 (93.2).',J8+' p.5'),
10:('Global Regents 2024-25 regional table: Croton-Harmon 92%, 6th of 17 rows (tied with Districts 7 and 8 at 92%)','BORDERLINE: 6th of 17 is 35th percentile, just outside a strict top third (5.7 of 17); "solidly" overstates.',J8+' p.6'),
11:('AP exams offered: 2021 22, 2022 23, 2023 21, 2024 23, 2025 26','MATCHES',J8+' p.7'),
12:('AP enrollment: 2021 499, 2022 525, 2023 550, 2024 612, 2025 719','MATCHES (719; +17% 2024 to 2025)',J8+' p.8'),
13:('Calc AB avg: 2021 3.21, 2022 4.74, 2023 4.23, 2024 4.75, 2025 4.20. Calc BC avg: 4.89, 5.00, 4.75, 4.70, 4.89','MOSTLY: above 4 in 2022-2025 but AB was 3.21 in 2021, and AB fell 4.75 to 4.20 in 2025 (not mentioned). Fall 2026 report shows small n: BC 10 students/yr; AB 12 (2024), 35 (2025), 20 (2026).',J8+' p.10; '+F26),
14:('Eng Lang avg: 3.78, 3.81, 3.54, 3.49, 4.13; Eng Lit avg: 2.89, 4.13, 3.79, 3.43, 4.31 (2021-2025)','MATCHES (2025 high for both)',J8+' p.9'),
15:('Chemistry avg: 2.00, 2.08, 2.47, 3.28, 3.70 (2021-2025)','MATCHES; n is small (Fall 2026 report: 25 students 2024, 10 in 2025)',J8+' p.12; '+F26),
16:('Env Sci avg: 2.95, 2.76, 2.80, 2.88, 3.46 (2021-2025)','MATCHES (2.88 to 3.46 in pilot year; n 48 to 71)',J8+' p.12; '+F26),
17:('APUSH avg: 3.09, 2.87, 2.95, 3.75, 3.94 (2021-2025)','MATCHES (3.75 to 3.94) but n fell from 56 (2024) to 32 (2025) per Fall 2026 report; most of the gain came in 2024.',J8+' p.15; '+F26),
18:('"CHHS is 1 of only 3 PNW high schools to earn the Platinum Award"; takeaway "7% nationwide and Canada"','MATCHES SLIDE (rarity figure itself not sourced on slide)',J8+' p.17-18'),
19:('Takeaway: "English Regents Proficiency is the 2nd highest in the region"','MATCHES SLIDE (tied, see #7)',J8+' p.18'),
20:('CET deck: grade 3 ELA 71% in 2024-25. No state average shown anywhere in the CET deck.','CANNOT CONFIRM FROM SLIDES: no state comparison on CET slides; the Apr 9 budget deck is not public.',CET),
21:('CET deck: grade 4 ELA 79% in 2024-25. No state average shown.','CANNOT CONFIRM FROM SLIDES',CET),
22:('CET deck: gr3 ELA 52%, 55%, 58%, 71%; gr4 67%, 61%, 62%, 79% (2021-22 to 2024-25); chart back to 2012-13','PARTLY: grade 3 rose 3 straight years, but grade 4 fell in 2022-23. Chart runs 2012-2025 across NY test changes (2013, 2023 new tests/cut scores) that NYSED says are not comparable.',CET+' p.3-7'),
23:('Fall 2026 report: grade 3 math 47% (22-23), 67%, 69% (24-25); grade 4 72%, 69%, 72%','PARTLY: grade 3 up; grade 4 flat. No state values on slide for 2024-25.',F26),
24:('Jan 8 deck takeaway table: English Regents 95%','MATCHES (94.6% on p.3)',J8+' p.18'),
25:('Jan 8 deck p.16-17: 2024 AP School Honor Roll Platinum','MATCHES',J8),
26:NA,27:NA,
29:('Fall 2026 report math table (grade 3/4): 2018-19 77/71; 21-22 66/64; 22-23 47/72; 23-24 67/69; 24-25 69/72','MATCHES (22-23 grade 3 at 47% is the outlier he mentioned)',F26),
30:('Fall 2026 report: 3-8 math avg 70% (18-19), 65%, 70%, 71%, 73% (24-25)','MATCHES "generally up" only modestly: +3 pts over 6 years; 2025-26 then fell to 71%.',F26),
31:('3-8 ELA avg 2024-25 76% (highest in table); 3-8 math avg 73% (highest in table)','MATCHES ON SLIDES. But the Fall 2026 report itself says ELA "Trajectory mirrors Statewide patterns over the last three years", and 2025-26 fell to ELA 69%, math 71%.',F26+'; '+CET),
32:('Fall 2026 report: CET grade 3 and 4 math rank 7th of 18 in 2025-26 (2024-25 rank chart not in text layer)','NOT CHECKED for 2024-25',F26),
33:('Fall 2026 report: 3-8 math 8th of 18 PNW districts in 2025-26 (70.45%); grades 5-8 tied 7th-9th','2024-25 rank chart not in text layer. A year later (2025-26) CH was 8th of 18, below "top six or so"; Fall 2026 report itself says "Overall Math 5-8 proficiency is declining when compared to the region."',F26),
34:('3-8 ELA avg: 67%, 69%, 67%, 68%, 76%, then 69% in 2025-26; math 70%, 65%, 70%, 71%, 73%, 71%','PARTLY: flat 2018-2024 then one-year rise in 2024-25, reversed in 2025-26. District\'s own Fall 2026 report: ELA trajectory "mirrors Statewide patterns".',F26),
35:NA,36:NA,37:NA,38:NA,
}
M={1:1,6:5,**{k:k-1 for k in range(7,26)},29:29,30:30,31:31,32:32,33:33,34:34}
U2={M[k]:v for k,v in U.items() if k in M}
for k in (2,3,4,25,26,27,35,36,37,38): U2[k]=NA
U=U2
rows=list(csv.reader(open('/mnt/project-files/claims/claims_v1.csv')))
hdr=rows[0]+['slide_value','transcript_vs_slide','slide_source']
out=[hdr]
for r in rows[1:]:
    i=int(r[0]); out.append(r+list(U.get(i,('','','')))) 
# new claims that appear only on slides
NEW=[
('2025-11-05','Superintendent\'s Report: CET data (slides)','Stephen Walker / CET (deck)','Superintendent\'s report deck','Grade 3-4 and 3-8 ELA proficiency, long run','"highest in well over a decade"','Takeaway: "ELA Proficiency for 3rd and 4th Grade, and 3rd through 8th Grade, is highest in well over a decade."','None','','','Compares across 2013 and 2023 NY test/cut-score changes; NYSED says 2023+ results are not comparable to earlier years.','gr3-4 avg 75% (2024-25) vs 71% (2017-18) on chart','SLIDE CLAIM','%s p.10'%CET),
('2025-11-05','Superintendent\'s Report: CET data (slides)','Stephen Walker / CET (deck)','Superintendent\'s report deck','Grade 3-4 ELA proficiency gain, regional rank','2nd highest gain in region (29.1 pts aggregate, 2023-24 to 2024-25)','Takeaway: "Increase in student proficiency in grades 3 & 4 was the second highest in the region last year."','Regional (17 districts, anonymized A-P)','','','KEY FOR TREND CHECK: statewide grade 3-4 ELA also rose in 2025; the "aggregate improvement" adds two grades\' point changes.','Croton-Harmon 29.1% vs District A 36.9%','SLIDE CLAIM','%s p.9'%CET),
('2025-12-04','Superintendent\'s Report: PVC data (slides)','Stephen Walker / PVC (deck)','Superintendent\'s report deck','Grade 5-8 ELA average proficiency','"highest in well over a decade"; 76% in 2024-25','Takeaway: "Average ELA Proficiency for 5th through 8th Grade, is highest in well over a decade."','None','','','Same test-comparability issue. Grade 6 fell 79 to 73 and grade 8 78 to 76 in 2024-25 while called "consistently strong".','5-8 avg 68, 73, 72, 72, 76 (2018-19 to 2024-25)','SLIDE CLAIM','%s p.4,12'%PVC),
('2025-12-04','Superintendent\'s Report: PVC data (slides)','Stephen Walker / PVC (deck)','Superintendent\'s report deck','Grade 6-8 ELA regional rank 2024-25','"top third"; grade 7 third','Takeaway: "Student proficiency in grades 6-8 remains in the top third in across the region last year. Grade 7 is third in the region."','Regional (18) and NYS shown','','','Slides: gr6 6th of 18 (73.5%), gr7 3rd (82.9%), gr8 5th, tied with 6th (76.1%). Grade 5 (8th of 18) left out of the takeaway. State 2024-25: gr5 57%, gr6-8 52%.','see note','SLIDE CLAIM: MATCHES TABLES','%s p.7-8'%PVC),
('2026-01-08','Superintendent\'s Report: CHHS data (slides)','Stephen Walker / CHHS (deck)','Superintendent\'s report deck','ELA scores grades 3-12','"highest ever in 2024-2025"; district-wide average 78.51%','Takeaway: "Consistently strong ELA scores 3-12, highest ever in 2024-2025."','None','','','CONTRADICTS same deck p.3: English Regents 94.6% in 2024-25 is below 97.8% (2018-19) and 97.9% (2021-22). "Highest ever" holds only for the blended 3-12 average.','78.51% blended','SLIDE CLAIM: INTERNALLY INCONSISTENT','%s p.18'%J8),
('2026-11 (Fall 2026 report)','CHUFSD Student Achievement Data Report, Fall 2026 (slides)','District (deck)','District data report','Grades 3-8 ELA trajectory','"Trajectory mirrors Statewide patterns over the last three years."','Takeaway quoted','State','','','District\'s OWN admission that ELA gains track the state. Relevant to Walker/CET/PVC claims of vision-map-driven gains (#22, #34). 2025-26: 3-8 ELA fell 76% to 69%; gr3 71 to 59, gr7 83 to 66.','','SLIDE CLAIM','%s'%F26),
('2026-11 (Fall 2026 report)','CHUFSD Student Achievement Data Report, Fall 2026 (slides)','District (deck)','District data report','Algebra I Regents, grade 8 (Algebra for All year 1)','"results are strong"; 98% of 8th graders took it, 87% passed, 86% of whole class proficient','Takeaway: "Algebra 1 Regents results are strong after year 1 of Algebra for All."','None','','','Pass rate among test-takers fell 100% to 98% to 87% as participation rose 55% to 75% to 98%; share of whole class proficient rose 55% to 74% to 86%.','see value','SLIDE CLAIM','%s'%F26),
('2026-11 (Fall 2026 report)','CHUFSD Student Achievement Data Report, Fall 2026 (slides)','District (deck)','District data report','Grades 5-8 math vs region','"declining when compared to the region"','Takeaway: "Overall Math 5-8 proficiency is declining when compared to the region."','Regional','','','Admission; contrasts with Jun 11 "where we typically reside".','','SLIDE CLAIM','%s'%F26),
('2026-11 (Fall 2026 report)','CHUFSD Student Achievement Data Report, Fall 2026 (slides)','District (deck)','District data report','AP scores vs NY and global','"above NY and Global performance for most courses last year"','Takeaway quoted','NY and global AP averages','','','Comparison charts not in the text layer; per-score counts are given for 2024-2026.','','SLIDE CLAIM','%s'%F26),
]
n=len(out)-1
for k,c in enumerate(NEW,1):
    d,mt,sp,role,metric,val,q,cmp,vl,tl,notes,sv,chk,src=c
    out.append([n+k,d,mt,sp,role,metric,val,q,cmp,vl,tl,notes,sv,chk,src])
w=csv.writer(open('/mnt/project-files/claims/claims_v2.csv','w',newline=''))
w.writerows(out); print(len(out)-1)
