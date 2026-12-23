"""Draw images/gap_to_similar_districts.png. Usage: python chart.py DATA_DIR OUT_PNG"""
import sys
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'DejaVu Sans'  # bundled with matplotlib, so re-runs match on any machine

L = pd.read_csv(f'{sys.argv[1]}/levels_by_year.csv')
YEARS = ['2022', '2023', '2024', '2025', '2026']
SERIES = [('Grades 3-4 MATH % proficient', 'Grades 3-4 math', '#257de0', '--'), ('Grades 5-7 MATH % proficient', 'Grades 5-7 math', '#555555', '-'), ('Grades 3-4 ELA % proficient', 'Grades 3-4 reading', '#257de0', '-')]
fmt = lambda v: f'{v:+.1f}'.replace('-', '\u2212')
fig, ax = plt.subplots(figsize=(10, 5.2))
ax.axhline(0, color='#8a8a8a', lw=1, ls='--'); ax.text(4.1, 0.3, 'Even with low-need districts', color='#666', va='bottom', fontsize=9)
for name, label, color, ls in SERIES:
    d = L[L.outcome == name].set_index('group')[YEARS]
    g = (d.loc['Croton'] - d.loc['Low-need']).round(1)
    ax.plot(range(5), g, color=color, lw=2.5, marker='o', ls=ls)
    ax.text(4.1, g.iloc[-1] - (0.5 if name.startswith('Grades 3-4 MATH') else 0), f'{fmt(g.iloc[-1])}  {label}', va='center')
    ax.text(-0.1, g.iloc[0] + {'Grades 3-4 math': 0.3, 'Grades 3-4 reading': -0.4}.get(label, 0), fmt(g.iloc[0]), ha='right', va='center')
    if label == 'Grades 3-4 math': ax.text(1, g.iloc[1] - 1.2, fmt(g.iloc[1]), ha='center', va='center')
    print(label, g.tolist())
ax.axvline(0.5, color='#999999', ls=':', lw=1); ax.text(0.55, 7.5, 'new state tests from 2023', fontsize=8, color='#666', va='top')
ax.set_xticks(range(5), YEARS); ax.set_xlim(-0.5, 5.5); ax.set_ylim(-19, 8); ax.set_yticks([])
ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
fig.suptitle('Elementary reading passed low-need districts while middle school math fell behind them', x=0.03, ha='left', fontsize=13, fontweight='bold')
fig.text(0.03, 0.9, "Croton's percent proficient minus that of New York's low-need districts, in percentage points", color='#555')
fig.subplots_adjust(left=0.03, right=0.99, top=0.88, bottom=0.07)
fig.savefig(sys.argv[2], dpi=160)
