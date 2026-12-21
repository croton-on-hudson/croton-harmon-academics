"""Pooled results for the 17 other Putnam/Northern Westchester BOCES districts (BOCES code 4890), excluding Croton.
Inputs: ../../trend-adjusted/data/region_tidy.csv (SRC 2022-2026, see ../../trend-adjusted/build_region.py) and NYSED
graduation researcher files GRAD2016-GRAD2025 (URLs in ../../croton-data/download_manifest.csv), exported with
mdb-export to /tmp/gradall/GRADyyyy.csv. Output: data/boces_peers.csv with metric names matching summary.csv.
Pooled = sum of proficient / sum of tested across the 17 districts (larger districts weigh more)."""
import pandas as pd, re, glob, os
R=pd.read_csv('../../trend-adjusted/data/region_tidy.csv',dtype={'entity_cd':str})
R=R[R.entity_cd.str.endswith('0000')&~R.entity_cd.str.startswith('660202')]
rows=[]
def pool(d): return 100*d.n_prof.sum()/d.n_tested.sum()
for subj,tab in [('ELA','Annual_EM_ELA'),('Math','Annual_EM_MATH')]:
    t=R[R.table==tab]
    for y,g in t.groupby('year'):
        grades=g[g.test.isin([f'{subj.upper()}{k}' for k in range(3,9)])].dropna(subset=['n_prof'])
        rows.append((f'{subj} grade 3-8 (grade tests): % proficient (L3-4)',y,pool(grades)))
        for k in range(3,9):
            gg=g[g.test==f'{subj.upper()}{k}'].dropna(subset=['n_prof'])
            rows.append((f'{subj} grade {k}: % proficient (L3-4)',y,pool(gg)))
fam={'Algebra I':r'Algebra I$|Algebra I(?!I)','Algebra II':r'Algebra II','Geometry':'Geometry','ELA':r'Regents (?:Common Core )?ELA|English','Global History':'Global',
     'US History':r'U\.?S\.? History','Biology / Living Environment':'Living Environment|Biology','Earth Science':'Earth','Chemistry':'Chemistry','Physics':'Physics'}
t=R[R.table=='Annual_Regents_Exams'].dropna(subset=['n_prof'])
for f,pat in fam.items():
    for y,g in t[t.test.str.contains(pat,regex=True)].groupby('year'):
        rows.append((f'Regents {f}: % scoring 65+ (all takers incl. grade 8)',y,pool(g)))
        rows.append((f'Regents {f}: number tested',y,g.n_tested.sum()))
for p in sorted(glob.glob('/tmp/gradall/GRAD20*.csv')):
    ry=int(re.search(r'GRAD(\d{4})',p).group(1))
    d=pd.read_csv(p,dtype=str,low_memory=False); d.columns=[c.lower() for c in d.columns]
    d=d[(d.boces_code=='4890')&d.aggregation_type.str.contains('District')&(d.subgroup_name=='All Students')
        &(d.membership_desc==f'{ry-4} Total Cohort - 4 Year Outcome')&~d.aggregation_code.astype(str).str.startswith('660202')]
    e=pd.to_numeric(d.enroll_cnt,errors='coerce'); a=pd.to_numeric(d.reg_adv_cnt,errors='coerce')
    ok=e.notna()&a.notna()
    rows.append(('% Regents diploma with Advanced Designation (4-yr cohort), by class of',ry,100*a[ok].sum()/e[ok].sum()))
out=pd.DataFrame(rows,columns=['metric','year','boces'])
os.makedirs('data',exist_ok=True); out.to_csv('data/boces_peers.csv',index=False); print(out.pivot_table(index='metric',columns='year',values='boces').round(1).to_string())
