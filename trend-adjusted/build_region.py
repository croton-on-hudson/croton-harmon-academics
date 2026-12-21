"""Extract PNW BOCES districts + Low Need group rows (All Students) from the full NYSED extracts."""
import pandas as pd, sys, glob
FULL=sys.argv[1]; OUT=sys.argv[2]
b=pd.read_csv(f'{FULL}/2023_BOCES_and_N_RC.csv',dtype=str)
pnw=b[b.BOCES_CD=='4890'][['DISTRICT_CD','DISTRICT_NAME','NEEDS_INDEX_DESCRIPTION']].drop_duplicates()
codes=dict(zip(pnw.DISTRICT_CD+'0000',pnw.DISTRICT_NAME))
codes['000000000006']='LOW NEED DISTRICTS (statewide)'; codes['111111111111']='NYS'
rows=[]
for fy in range(2022,2027):
    for tab,key in [('Annual_EM_ELA','ASSESSMENT_NAME'),('Annual_EM_MATH','ASSESSMENT_NAME'),('Annual_Regents_Exams','SUBJECT')]:
        for ch in pd.read_csv(f'{FULL}/{fy}_{tab}.csv',dtype=str,chunksize=200000):
            ch=ch[(ch.SUBGROUP_NAME=='All Students') & ch.ENTITY_CD.isin(codes)]
            for _,r in ch.iterrows():
                n=pd.to_numeric(r.get('NUM_TESTED',r.get('TESTED')),errors='coerce')
                rows.append(dict(file_year=fy,year=int(r.YEAR),table=tab,test=r[key],entity_cd=r.ENTITY_CD,entity=codes[r.ENTITY_CD],
                                 n_tested=n,n_prof=pd.to_numeric(r.NUM_PROF,errors='coerce')))
d=pd.DataFrame(rows).sort_values('file_year').groupby(['year','table','test','entity_cd'],as_index=False).last().drop(columns='file_year')
d=d[d.year>=2022]
d['pct_prof']=100*d.n_prof/d.n_tested
d.to_csv(f'{OUT}/region_tidy.csv',index=False); pnw.to_csv(f'{OUT}/pnw_districts.csv',index=False)
print(len(d), d.entity.nunique())
