import pandas as pd, re
r=pd.read_csv('/mnt/project-files/trend-adjusted/data/region_tidy.csv',dtype={'entity_cd':str})
r=r[r.table=='Annual_Regents_Exams'].copy()
def fam(s):
    s=s.lower()
    for k,v in [('algebra ii','Algebra II'),('algebra i','Algebra I'),('english','English'),('geometry','Geometry'),('living|biology','Biology/LE'),('global','Global'),('us history','US History'),('chemistry','Chemistry'),('earth','Earth Sci'),('physics','Physics')]:
        if re.search(k,s): return v
r['fam']=r.test.map(fam)
d=r[~r.entity_cd.isin(['111111111111','000000000006'])]
d=d.groupby(['year','fam','entity_cd','entity'],as_index=False)[['n_tested','n_prof']].sum()
d=d[d.n_tested>=10]
d['pct']=100*d.n_prof/d.n_tested
d['rank']=d.groupby(['year','fam']).pct.rank(ascending=False,method='min')
d['N']=d.groupby(['year','fam']).pct.transform('size')
c=d[d.entity_cd=='660202030000']
out=c.pivot_table(index='fam',columns='year',values='rank').astype('Int64').astype(str)+' of '+c.pivot_table(index='fam',columns='year',values='N').astype('Int64').astype(str)
print(out.to_string())
print(c.pivot_table(index='fam',columns='year',values='pct').round(1).to_string())
