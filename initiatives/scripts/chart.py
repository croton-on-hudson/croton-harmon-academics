"""Draw images/gap_to_low_need_districts.png. Usage: python chart.py DATA_DIR OUT_PNG"""
import sys
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'DejaVu Sans'  # bundled with matplotlib, so re-runs match on any machine
plt.rcParams['font.size'] = 11  # at least 11 pt, so text stays legible when GitHub shows the image at about 830 px

L = pd.read_csv(f'{sys.argv[1]}/levels_by_year.csv')
YEARS = ['2022', '2023', '2024', '2025', '2026']
SERIES = [('Grades 3-4 MATH % proficient', 'Grades 3-4 math', '#257de0', ':'), ('Grades 5-8 MATH % proficient', 'Grades 5-8 math', '#ee7fac', '--'), ('Grades 3-4 ELA % proficient', 'Grades 3-4 reading', '#257de0', '-')]
fmt = lambda v: f'{v:+.1f}'.replace('-', '\u2212')
fig, ax = plt.subplots(figsize=(10, 5.2))
ax.axhline(0, color='#191919', lw=0.8); ax.text(4.1, 0.3, 'Even with low-need districts', color='#666', va='bottom', fontsize=11)
for name, label, color, ls in SERIES:
    d = L[L.outcome == name].set_index('group')[YEARS]
    g = (d.loc['Croton'] - d.loc['Low-need']).round(1)
    mk = 'P' if name.startswith('Grades 5-8') else 'D'  # PVC pink with plus markers, CET blue with diamonds, as in the report's Chart 2
    ax.plot([0], [g.iloc[0]], color=color, marker=mk, ms=7, ls='none')  # 2022 stands alone: no line across the 2023 test change
    ax.plot(range(1, 5), g.iloc[1:], color=color, lw=2.5, marker=mk, ms=7, ls=ls)
    ax.text(4.1, g.iloc[-1] - (0.5 if name.startswith('Grades 3-4 MATH') else 0), f'{fmt(g.iloc[-1])}  {label}', va='center')
    ax.text(-0.12, g.iloc[0] + {'Grades 3-4 math': 0.3, 'Grades 3-4 reading': -0.4}.get(label, 0), f'{label[7:]}  {fmt(g.iloc[0])}', ha='right', va='center')  # 2022 points stand alone, so name them
    if label == 'Grades 3-4 math': ax.text(1, g.iloc[1] - 1.2, fmt(g.iloc[1]), ha='center', va='center')
    print(label, g.tolist())
ax.axvline(0.5, color='#999999', ls='--', lw=1); ax.text(0.55, 7.5, 'new state tests from 2023', fontsize=11, color='#666', va='top')
ax.set_xticks(range(5), YEARS); ax.set_xlim(-1.45, 5.75); ax.set_ylim(-19, 8)
ax.set_yticks([-15, -10, -5, 5], [fmt(v)[:-2] for v in (-15, -10, -5, 5)]); ax.grid(axis='y', color='#ececec'); ax.set_axisbelow(True)  # light scale for reading values
ax.tick_params(length=0); ax.tick_params(axis='y', labelsize=11, labelcolor='#555')
for s in ax.spines.values(): s.set_visible(False)
fig.suptitle('Grades 3-4 reading passed low-need districts, grades 3-4 math recovered,\nand grades 5-8 math fell behind', x=0.03, ha='left', fontsize=13)
fig.text(0.03, 0.865, "Croton's percent proficient minus that of New York's low-need districts, in percentage points", color='#555')
fig.subplots_adjust(left=0.05, right=0.99, top=0.84, bottom=0.07)
fig.savefig(sys.argv[2], dpi=160)
