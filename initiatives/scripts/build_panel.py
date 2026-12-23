"""Build district-by-grade panels (2022-2026) from NYSED School Report Card tables.
Usage: python build_panel.py FULL_EXTRACTS_DIR OUT_DIR
FULL_EXTRACTS_DIR holds mdb-export CSVs of 'Annual EM ELA', 'Annual EM MATH', 'BOCES and N/RC' and
'Annual Regents Exams' from SRC2023, SRC2025 and SRC2026 (each file also carries the prior year)."""
import sys, csv, re
from concurrent.futures import ProcessPoolExecutor
import pandas as pd
FULL, OUT = sys.argv[1], sys.argv[2]
KEEP = {'2023': (2022, 2023), '2025': (2024, 2025), '2026': (2026,)}
num = lambda x: float(x) if x.replace('.', '', 1).isdigit() else None

def em(a):
    y, t = a; out = []
    with open(f'{FULL}/{y}_Annual_EM_{t}.csv', newline='') as f:
        for r in csv.DictReader(f):
            cd = r['ENTITY_CD']
            if int(r['YEAR']) not in KEEP[y] or r['SUBGROUP_NAME'] != 'All Students': continue
            if not (cd.endswith('0000') or cd in ('111111111111', '000000000006')): continue
            m = re.fullmatch(r'(?:ELA|MATH)(\d)', r['ASSESSMENT_NAME'])
            if not m: continue
            L = lambda k: num(r[f'LEVEL{k}_COUNT'])
            out.append((int(r['YEAR']), cd, r['ENTITY_NAME'], t, int(m[1]), num(r.get('NUM_TESTED') or r.get('TESTED')), num(r['NUM_PROF']), L(1), L(2), L(3), L(4)))
    return pd.DataFrame(out, columns='year cd name subject grade n prof l1 l2 l3 l4'.split())

def reg(y):
    out = []
    # same file names as ../trend-adjusted/build_data.ipynb writes, so either step's extracts can be used
    with open(f'{FULL}/{y}_Annual_Regents_Exams.csv', newline='') as f:
        for r in csv.DictReader(f):
            cd = r['ENTITY_CD']
            if int(r['YEAR']) not in KEEP[y] or r['SUBGROUP_NAME'] != 'All Students': continue
            if not (cd.endswith('0000') or cd in ('111111111111', '000000000006')): continue
            out.append(dict(r))
    return pd.DataFrame(out)

if __name__ == '__main__':
    with ProcessPoolExecutor(3) as ex:
        E = list(ex.map(em, [(y, t) for y in KEEP for t in ('ELA', 'MATH')])); R = list(ex.map(reg, KEEP))
    nrc = pd.read_csv(f'{FULL}/2025_BOCES_and_N_RC.csv', dtype=str)
    low = {c + '0000' if len(c) == 8 else c for c in nrc[nrc.NEEDS_INDEX == '6'].DISTRICT_CD}
    d = pd.concat(E); d['low_need'] = d.cd.isin(low); d.to_csv(f'{OUT}/district_grades_2022_2026.csv.gz', index=False)
    g = pd.concat(R); g['low_need'] = g.ENTITY_CD.isin(low); g.to_csv(f'{OUT}/district_regents_2022_2026.csv.gz', index=False)
    print(d.shape, d[d.low_need].cd.nunique(), g.shape, g.columns.tolist())
