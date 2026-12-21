"""Build tidy grade 3-8 and Regents tables for Croton-Harmon (district, CET, PVC, CHHS) and NYS.
Input: CSV extracts made by extract.sh from NYSED SRC databases (2022-2026) and the 2019 3-8 researcher file."""
import pandas as pd, sys, os
RAW = sys.argv[1] if len(sys.argv)>1 else 'data/raw_extracts'
OUT = sys.argv[2] if len(sys.argv)>2 else 'data'
ENT = {'660202030000':'District','660202030001':'CET','660202030002':'PVC','660202030003':'CHHS',
       '111111111111':'NYS','000000000000':'NYS'}
rows=[]
# latest file that contains each year wins (later files carry NYSED revisions)
for fy in range(2022,2027):
    for subj in ['ELA','MATH']:
        d=pd.read_csv(f'{RAW}/{fy}_Annual_EM_{subj}.csv',dtype=str)
        d=d[(d.SUBGROUP_NAME=='All Students') & d.ENTITY_CD.isin(ENT)]
        d=d[d.ASSESSMENT_NAME.str.fullmatch(rf'{subj}[3-8](_8)?')]
        for _,r in d.iterrows():
            a=r.ASSESSMENT_NAME[len(subj):]
            rows.append(dict(file_year=fy,year=int(r.YEAR),subject=subj,grade='3-8' if a=='3_8' else a,
               entity=ENT[r.ENTITY_CD],n_tested=pd.to_numeric(r.NUM_TESTED,errors='coerce'),n_prof=pd.to_numeric(r.NUM_PROF,errors='coerce'),
               pct_prof_reported=pd.to_numeric(r.PER_PROF,errors='coerce'),mean_scale=pd.to_numeric(r.MEAN_SCORE,errors='coerce'),
               pct_tested=pd.to_numeric(r.PCT_TESTED,errors='coerce')))
t=pd.DataFrame(rows)
t=t.sort_values('file_year').groupby(['year','subject','grade','entity'],as_index=False).last()
# 2019 researcher file
d=pd.read_csv(f'{RAW}/2019_3-8.csv',dtype=str)
d=d[(d.SUBGROUP_NAME=='All Students') & d.BEDSCODE.isin(ENT)]
r19=[]
for _,r in d.iterrows():
    subj='ELA' if r.ITEM_SUBJECT_AREA=='ELA' else 'MATH'
    g=r.ITEM_DESC.split()[1]
    if not g.isdigit(): continue
    n=int(r.TOTAL_TESTED); p=int(r.L3_COUNT)+int(r.L4_COUNT)
    r19.append(dict(file_year=2019,year=2019,subject=subj,grade=g,entity=ENT[r.BEDSCODE],n_tested=n,n_prof=p,
        pct_prof_reported=float(r['L3-L4_PCT'].rstrip('%')),mean_scale=pd.to_numeric(r.MEAN_SCALE_SCORE,errors='coerce'),pct_tested=None))
r19=pd.DataFrame(r19)
# build 3-8 aggregates for 2019
agg=r19.groupby(['year','subject','entity'],as_index=False)[['n_tested','n_prof']].sum()
agg['grade']='3-8'; agg['file_year']=2019; agg['pct_prof_reported']=(100*agg.n_prof/agg.n_tested).round()
t=pd.concat([r19,agg,t],ignore_index=True)
t=t[t.year!=2021]  # 2021 testing was optional (~40-50% tested statewide); excluded
# Recompute every grades 3-8 aggregate as the sum of the six grade-level tests, so district and state
# use the same definition (NYSED's own 3-8 rows are suppressed for the district in some years).
t=t[t.grade!='3-8']
a=t.groupby(['year','subject','entity'],as_index=False)[['n_tested','n_prof']].sum(min_count=6)
a['grade']='3-8'
t=pd.concat([t,a],ignore_index=True)
t['pct_prof']=100*t.n_prof/t.n_tested
t['scale_era']=t.year.map(lambda y:'pre-2023 (old cut scores)' if y<2023 else '2023+ (new standards, reset cut scores)')
t=t.drop(columns='file_year').sort_values(['subject','grade','entity','year'])
t.to_csv(f'{OUT}/grades38_tidy.csv',index=False)
# Regents
rg=[]
for fy in range(2022,2027):
    d=pd.read_csv(f'{RAW}/{fy}_Annual_Regents_Exams.csv',dtype=str)
    d=d[(d.SUBGROUP_NAME=='All Students') & d.ENTITY_CD.isin(ENT)]
    for _,r in d.iterrows():
        n=pd.to_numeric(r.TESTED,errors='coerce')
        if pd.isna(n) or n==0: continue
        l=[pd.to_numeric(r[f'NUM_LEVEL{i}'],errors='coerce') for i in range(1,6)]
        rg.append(dict(file_year=fy,year=int(r.YEAR),exam=r.SUBJECT,entity=ENT[r.ENTITY_CD],n_tested=int(n),
             n_prof=pd.to_numeric(r.NUM_PROF,errors='coerce'),n_level1=l[0],
             pct_prof_reported=pd.to_numeric(r.PER_PROF,errors='coerce')))
rg=pd.DataFrame(rg).sort_values('file_year').groupby(['year','exam','entity'],as_index=False).last().drop(columns='file_year')
rg['pct_prof']=100*rg.n_prof/rg.n_tested
rg['pct_level2plus']=100*(rg.n_tested-rg.n_level1)/rg.n_tested
rg.to_csv(f'{OUT}/regents_tidy.csv',index=False)
print(len(t),len(rg))
