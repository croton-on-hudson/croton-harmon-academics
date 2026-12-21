import pandas as pd
t=pd.read_csv('/mnt/project-files/trend-adjusted/data/grades38_tidy.csv')
t=t[t.grade!='3-8']; t['g']=t.grade.astype(int)
p=t[t.entity.isin(['District','NYS'])].pivot_table(index=['subject','year','g'],columns='entity',values='pct_prof')
for s in ['ELA','MATH']:
  print('==',s)
  for g26 in [4,5,6,7,8]:
    # first tested year for cohort
    for y0 in [2022,2023,2024,2025]:
      g0=g26-(2026-y0)
      if g0>=3 and (s,y0,g0) in p.index:
        a=p.loc[(s,y0,g0)]; b=p.loc[(s,2026,g26)]
        print(f'gr{g0} {y0} -> gr{g26} 2026: Croton {a.District:.0f}->{b.District:.0f} ({b.District-a.District:+.0f}); NYS {a.NYS:.0f}->{b.NYS:.0f} ({b.NYS-a.NYS:+.0f}); net {(b.District-a.District)-(b.NYS-a.NYS):+.0f}')
        break
print(p.xs(3,level='g').round(0)); print(p.xs(4,level='g').round(0))
