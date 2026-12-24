"""How unusual were Croton's changes? Compare its change on each outcome with every low-need district's change.
Usage: python test_initiatives.py DATA_DIR OUT_DIR   (DATA_DIR = output of build_panel.py)"""
import sys, re
import pandas as pd, numpy as np
D, O = sys.argv[1], sys.argv[2]
CRO, NYS, LOW = '660202030000', '111111111111', '000000000006'
e = pd.read_csv(f'{D}/district_grades_2022_2026.csv.gz', dtype={'cd': str})
WIN = {'2022 to 2026': ([2022], [2026]), '2023 to 2026': ([2023], [2026]), '2022-23 avg to 2025-26 avg': ([2022, 2023], [2025, 2026]), '2024 to 2026': ([2024], [2026]), '2025 to 2026': ([2025], [2026])}
rows, lev = [], []

def rank(t, name, minn):
    """t: index cd, columns year, values pct; minn: smallest yearly n per cd"""
    peers = [c for c in t.index if c not in (CRO, NYS, LOW) and minn.get(c, 0) >= 30]
    for w, (a, b) in WIN.items():
        if not set(a + b) <= set(t.columns): continue
        ch = t[b].mean(axis=1, skipna=False) - t[a].mean(axis=1, skipna=False)
        p = ch[peers].dropna()
        if CRO not in ch or np.isnan(ch[CRO]): continue
        rows.append(dict(outcome=name, window=w, croton_change=ch[CRO], nys_change=ch.get(NYS), low_need_change=ch.get(LOW), vs_nys=ch[CRO] - ch.get(NYS, np.nan), vs_low_need=ch[CRO] - ch.get(LOW, np.nan), pct_of_peers_below=100 * (p < ch[CRO]).mean(), n_peers=len(p), peer_sd=p.std()))
    for c, l in ((CRO, 'Croton'), (NYS, 'NYS'), (LOW, 'Low-need')):
        if c in t.index: lev.append(dict(outcome=name, group=l, **{str(y): t.loc[c, y] for y in t.columns}))

def bygrade(sub, grades, kind):
    x = e[(e.subject == sub) & e.grade.isin(grades) & (e.low_need | e.cd.isin([CRO, NYS, LOW]))].copy()
    x['v'] = {'prof': x.prof, 'l1': x.l1, 'l4': x.l4}[kind]
    x = x.dropna(subset=['n', 'v'])
    g = x.groupby(['cd', 'year']).agg(n=('n', 'sum'), v=('v', 'sum'), k=('grade', 'nunique')).reset_index()
    g = g[g.k == len(grades)]; g['p'] = 100 * g.v / g.n
    return g.pivot(index='cd', columns='year', values='p'), g.groupby('cd').n.min().to_dict()

B = {'Grades 3-4': [3, 4], 'Grade 3': [3], 'Grade 4': [4], 'Grades 5-7': [5, 6, 7], 'Grades 5-8': [5, 6, 7, 8]}
P = {}
for b, gr in B.items():
    for s in ('ELA', 'MATH'):
        # Grades 5-8 math is the headline, as the state reports it. Grades 5-7 math is kept as a sensitivity check: many districts'
        # top 8th graders skip the grade 8 test for the Algebra I Regents (Croton's do not), which makes Croton's grade 8 results look better against other districts than they are.
        for k, l in (('prof', 'proficient'), ('l1', 'at Level 1'), ('l4', 'at Level 4')):
            t, m = bygrade(s, gr, k); P[b, s, k] = (t, m); rank(t, f'{b} {s} % {l}', m)
for b in ('Grades 3-4', 'Grade 3'):                          # literacy-specific effect: ELA change minus math change
    (te, m), (tm, _) = P[b, 'ELA', 'prof'], P[b, 'MATH', 'prof']; rank(te - tm, f'{b} ELA minus math', m)
# same children: grade 4 in year t minus grade 3 in year t-1
for s in ('ELA', 'MATH'):
    t3, t4 = P['Grade 3', s, 'prof'][0], P['Grade 4', s, 'prof'][0]; m = P['Grade 3', s, 'prof'][1]
    c = pd.DataFrame({y: t4[y] - t3[y - 1] for y in range(2023, 2027)})
    pe = [i for i in c.index if i not in (CRO, NYS, LOW) and m.get(i, 0) >= 30]
    for y in c: lev.append(dict(outcome=f'Same class, grade 3 to 4 {s}, spring {y}', group='Croton minus NYS', **{str(y): c.loc[CRO, y] - c.loc[NYS, y]}, pctile=100 * (c.loc[pe, y].dropna() < c.loc[CRO, y]).mean()))

r = pd.read_csv(f'{D}/district_regents_2022_2026.csv.gz', dtype={'ENTITY_CD': str})
num = lambda s: pd.to_numeric(s, errors='coerce')
FAM = {'English': r'English', 'Algebra I': r'Algebra I$|Algebra I\b(?!I)', 'Geometry': 'Geometry', 'Algebra II': 'Algebra II', 'Global History': 'Global', 'US History': 'US Hist', 'Chemistry': 'Chemistry', 'Living Environment/Biology': 'Living|Biology', 'Earth Science': 'Earth', 'Physics': 'Physics'}
r = r[r.low_need | r.ENTITY_CD.isin([CRO, NYS, LOW])]
for f, pat in FAM.items():
    x = r[r.SUBJECT.str.contains(pat, regex=True)].copy()
    x['n'], x['pf'], x['l4'], x['l5'] = num(x.TESTED), num(x.NUM_PROF), num(x.NUM_LEVEL4), num(x.NUM_LEVEL5)
    five = x.SUBJECT.str.contains('Common Core|Framework|NF Global|Algebra|Geometry|English|Life|Biology|Space|Physical|Physics:') | (x.l5.fillna(0) > 0)
    x['ms'] = np.where(five, x.l5, x.l4)
    x = x.dropna(subset=['n', 'pf'])
    g = x.groupby(['ENTITY_CD', 'YEAR'])[['n', 'pf', 'ms']].sum(min_count=1).reset_index().rename(columns={'ENTITY_CD': 'cd', 'YEAR': 'year'})
    m = g.groupby('cd').n.min().to_dict(); 
    for v, l in (('pf', 'pass (65+)'), ('ms', 'top level (5, or 85+ on old exams)')):
        g['p'] = 100 * g[v] / g.n; rank(g.pivot(index='cd', columns='year', values='p'), f'{f} Regents {l}', m)
    lev.append(dict(outcome=f'{f} Regents number tested', group='Croton', **{str(int(y)): n for y, n in g[g.cd == CRO][['year', 'n']].values}))
R, L = pd.DataFrame(rows).round(1), pd.DataFrame(lev).round(2)  # levels keep 2 decimals so gaps can be rounded once
R.to_csv(f'{O}/changes_vs_low_need_districts.csv', index=False); L.to_csv(f'{O}/levels_by_year.csv', index=False)
pd.set_option('display.width', 250, 'display.max_rows', 500, 'display.max_colwidth', 60)
print(L.to_string()); print(R[R.window.isin(list(WIN)[:4])].to_string())
# checks: grades 5-8 math (headline) and grades 5-7 math (sensitivity), Croton minus low-need districts, and the 2022-2026 rank
def gap(o): d = L[L.outcome == o].set_index('group'); return (d.loc['Croton', [str(y) for y in range(2022, 2027)]] - d.loc['Low-need', [str(y) for y in range(2022, 2027)]]).round(1).tolist()
assert gap('Grades 5-8 MATH % proficient') == [4.5, 2.5, -0.3, -0.7, -5.8], gap('Grades 5-8 MATH % proficient')
assert gap('Grades 5-7 MATH % proficient') == [4.5, 1.0, -3.2, -1.2, -6.8], gap('Grades 5-7 MATH % proficient')
q = R[(R.window == '2022 to 2026') & (R.outcome == 'Grades 5-7 MATH % proficient')].iloc[0]
assert (q.vs_low_need, q.pct_of_peers_below, q.n_peers) == (-11.3, 2.7, 111)
q = R[(R.window == '2022 to 2026') & (R.outcome == 'Grades 5-8 MATH % proficient')].iloc[0]
assert (q.vs_low_need, q.pct_of_peers_below, q.n_peers) == (-10.3, 3.8, 105)   # the write-up's "4 of 105" (3.8%)
assert round(q.pct_of_peers_below * q.n_peers / 100) == 4
# The comparison districts are those with at least 30 tested in every year and every grade of the band in both years of a window,
# so a district missing grade 8 in one year drops out only of the windows that use that year: the grades 5-8 pool varies by window
# (grades 5-7 stays at 111). Each rank is out of its own n_peers.
print('Grades 5-8 math, comparison districts by window:', R[R.outcome == 'Grades 5-8 MATH % proficient'].set_index('window').n_peers.to_dict())

# Starting point: districts that start low tend to bounce back, so also compare Croton with the change expected from its own baseline
adj = []
for (b, s, k), (t, m) in P.items():
    if k != 'prof': continue
    pe = [c for c in t.index if c not in (CRO, NYS, LOW) and m.get(c, 0) >= 30]
    for w, (a, z) in list(WIN.items())[:4]:
        x0, ch = t[a].mean(axis=1, skipna=False), t[z].mean(axis=1, skipna=False) - t[a].mean(axis=1, skipna=False)
        o = pd.DataFrame({'x': x0, 'y': ch}).loc[pe].dropna(); q = np.polyfit(o.x, o.y, 1); res = o.y - np.polyval(q, o.x)
        c = ch[CRO] - np.polyval(q, x0[CRO])
        adj.append(dict(outcome=f'{b} {s}', window=w, croton_start=x0[CRO], expected_change=np.polyval(q, x0[CRO]), croton_change=ch[CRO], beyond_expected=c, pct_of_peers_below=100 * (res < c).mean(), n=len(o)))
A = pd.DataFrame(adj).round(1); A.to_csv(f'{O}/changes_adjusted_for_starting_point.csv', index=False); print('ADJ'); print(A.to_string())
