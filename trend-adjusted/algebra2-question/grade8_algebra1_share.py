import pandas as pd
pnw=pd.read_csv('/mnt/project-files/trend-adjusted/data/pnw_districts.csv',dtype=str)
codes=set(pnw.DISTRICT_CD.str[:6]); names=dict(zip(pnw.DISTRICT_CD.str[:6],pnw.DISTRICT_NAME))
codes.add('660202'); names['660202']='CROTON-HARMON UFSD'
out={}; raw=[]
for y in [2023,2024,2025,2026]:
    r=pd.read_csv(f'/tmp/reg{y}.csv',dtype=str,usecols=['ENTITY_CD','ENTITY_NAME','YEAR','SUBJECT','SUBGROUP_NAME','TESTED']); r=r[r.YEAR==str(y)]
    m=pd.read_csv(f'/tmp/math{y}.csv',dtype=str,usecols=['ENTITY_CD','YEAR','ASSESSMENT_NAME','SUBGROUP_NAME','NUM_TESTED']); m=m[m.YEAR==str(y)]
    r=r[(r.SUBGROUP_NAME=='All Students')&r.SUBJECT.str.contains('Algebra I',regex=False)&~r.SUBJECT.str.contains('Algebra II')]
    r=r[r.ENTITY_CD.str[:6].isin(codes)&~r.ENTITY_CD.str.endswith('0000')]
    hs=r.ENTITY_NAME.str.upper().str.contains(r'HIGH SCHOOL|SR HIGH|\bHS\b|SENIOR',regex=True)&~r.ENTITY_NAME.str.upper().str.contains('MIDDLE|JR|JUNIOR')
    r=r[~hs].copy(); r['t']=pd.to_numeric(r.TESTED,errors='coerce')
    for _,x in r.iterrows(): raw.append((y,x.ENTITY_CD,x.ENTITY_NAME,x.SUBJECT,x.TESTED))
    ms=r.groupby(r.ENTITY_CD.str[:6]).t.sum()
    m=m[(m.SUBGROUP_NAME=='All Students')&(m.ASSESSMENT_NAME=='Combined8Math')&m.ENTITY_CD.str.endswith('0000')&m.ENTITY_CD.str[:6].isin(codes)]
    g8=pd.to_numeric(m.set_index(m.ENTITY_CD.str[:6]).NUM_TESTED,errors="coerce"); g8=g8[~g8.index.duplicated()]
    out[y]=(ms.reindex(g8.index).fillna(0)/g8*100).round(0)
t=pd.DataFrame(out); t.index=[names[i] for i in t.index]
t.sort_values(2026).to_csv('/mnt/project-files/trend-adjusted/algebra2-question/grade8_algebra1_share_pnw.csv')
pd.DataFrame(raw,columns=['year','entity_cd','school','subject','tested']).to_csv('/mnt/project-files/trend-adjusted/algebra2-question/middle_school_algebra1_takers.csv',index=False)
print(t.sort_values(2026).to_string())
