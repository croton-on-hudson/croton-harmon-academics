"""Charts for the board-claims report. Inputs: ../../croton-data/csv/summary.csv (data thread), data/boces_peers.csv (build_boces_peers.py) and ../../trend-adjusted/algebra-attempt/algebra_adjustment.csv."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
S=pd.read_csv('../../croton-data/csv/summary.csv')
# Pooled results for the 17 other BOCES (PNW) districts, from build_boces_peers.py
S=S.merge(pd.read_csv('data/boces_peers.csv'),on=['metric','year'],how='outer')
OUT='images'
# Colors per Person A (Dec 21): Croton orange, NYS black, comparison groups and schools in other colors
STY={'croton':('Croton-Harmon district','#f47230','o'),'nys':('New York State','#191919','s'),'low_need':('Low-need districts (NY)','#00b894','^'),
     'CET':('CET (grades 3-4)','#257de0','D'),'PVC':('PVC (grades 5-8)','#ee7fac','v'),'CHHS':('CHHS (high school)','#6a4ce2','P'),
     'boces':('Other BOCES districts (17, pooled)','#6a4ce2','X')}  # CHHS is never drawn, so BOCES takes the purple
ERAS=[(2016,2017),(2018,2022),(2023,2026)]
def series(metric,col):
    x=S[S.metric==metric].set_index('year')[col].dropna()
    if metric.startswith('Regents') and '%' in metric:   # drop results with fewer than 20 test takers
        n=S[S.metric==metric.split(':')[0]+': number tested'].set_index('year')[col]
        x=x[n.reindex(x.index).fillna(0)>=20]
    return x
def draw(ax,metric,cols,breaks=True,title=None,ylim=None,eras=None):
    eras=eras or (ERAS if breaks else [(2000,2100)])
    for c in cols:
        lab,colr,mk=STY[c]; y=series(metric,c)
        for a,b in eras:
            seg=y[(y.index>=a)&(y.index<=b)&(y.index!=2021)]
            ax.plot(seg.index,seg.values,color=colr,lw=2,marker=mk,ms=6)
        if 2021 in y.index: ax.plot([2021],[y[2021]],marker=mk,ms=6,mfc='white',mec=colr,ls='none')
    if breaks:
        for b,t in [(2017.5,'2018 new\ntest design'),(2022.5,'2023 new standards\n& cut scores')]:
            ax.axvline(b,color='#999',ls='--',lw=1)
    ax.set_title(title or metric,loc='left',fontsize=10,color='#191919')
    ax.grid(axis='y',color='#e5e5e5'); [ax.spines[s].set_visible(False) for s in ['top','right']]
    ax.set_xticks([2016,2018,2020,2022,2024,2026]); ax.set_xlim(2015.5,2026.5)
    if ylim: ax.set_ylim(*ylim)
def legend(fig,cols,y=-0.02):
    h=[plt.Line2D([],[],color=STY[c][1],marker=STY[c][2],lw=2,label=STY[c][0]) for c in cols]
    fig.legend(handles=h,loc='lower center',ncol=min(len(cols),6),frameon=False,fontsize=9,bbox_to_anchor=(0.5,y))
NOTE='Dashed lines: test changes (results on either side are not directly comparable). Hollow 2021 points: optional testing year. No tests in 2020.'
# F1 grades 3-8 by school
fig,axs=plt.subplots(1,2,figsize=(11,4.3),sharey=True)
for ax,s in zip(axs,['ELA','Math']):
    draw(ax,f'{s} grade 3-8 (grade tests): % proficient (L3-4)',['croton','CET','PVC','boces','low_need','nys'],title=f'{s}, grades 3-8: % proficient',ylim=(20,90))
legend(fig,['croton','CET','PVC','boces','low_need','nys']); fig.text(0.01,-0.08,NOTE,fontsize=8,color='#666')
plt.tight_layout(rect=(0,0.05,1,1)); plt.savefig(f'{OUT}/f1_grades38_by_school.png',dpi=140,bbox_inches='tight'); plt.close()
# F2 gap vs state & low-need, by school
fig,axs=plt.subplots(3,2,figsize=(11,10),sharex=True)
for j,s in enumerate(['ELA','Math']):
    m=f'{s} grade 3-8 (grade tests): % proficient (L3-4)'; x=S[S.metric==m].set_index('year')
    for i,(ref,nm) in enumerate([('nys','New York State'),('low_need','low-need districts'),('boces','other BOCES districts')]):
        ax=axs[i,j]
        for c in ['croton','CET','PVC']:
            lab,colr,mk=STY[c]; y=(x[c]-x[ref]).dropna()
            for a,b in ERAS:
                seg=y[(y.index>=a)&(y.index<=b)&(y.index!=2021)]; ax.plot(seg.index,seg.values,color=colr,lw=2,marker=mk,ms=6)
            if 2021 in y.index: ax.plot([2021],[y[2021]],marker=mk,ms=6,mfc='white',mec=colr,ls='none')
        ax.axhline(0,color='#191919',lw=0.8)
        for b in (2017.5,2022.5): ax.axvline(b,color='#999',ls='--',lw=1)
        ax.set_title(f'{s}: Croton minus {nm} (points)',loc='left',fontsize=10)
        ax.grid(axis='y',color='#e5e5e5'); [ax.spines[k].set_visible(False) for k in ['top','right']]; ax.set_xticks([2016,2018,2020,2022,2024,2026])
legend(fig,['croton','CET','PVC'],y=0.0); fig.text(0.01,-0.03,'Above zero = Croton ahead. '+NOTE,fontsize=8,color='#666')
plt.tight_layout(rect=(0,0.04,1,1)); plt.savefig(f'{OUT}/f2_gap_by_school.png',dpi=140,bbox_inches='tight'); plt.close()
# F3 grade by grade
fig,axs=plt.subplots(2,6,figsize=(15,5.6),sharey=True)
for i,s in enumerate(['ELA','Math']):
    for j,g in enumerate(range(3,9)):
        draw(axs[i,j],f'{s} grade {g}: % proficient (L3-4)',['croton','boces','low_need','nys'],title=f'{s} grade {g}',ylim=(15,95))
        axs[i,j].set_xticks([2016,2019,2023,2026]); axs[i,j].tick_params(labelsize=8)
legend(fig,['croton','boces','low_need','nys'],y=0.0); fig.text(0.01,-0.03,'Grades 3-4 are CET, 5-8 are PVC. Grade 8 math leaves out students elsewhere who took only Algebra I (see the Algebra I section). '+NOTE,fontsize=8,color='#666')
plt.tight_layout(rect=(0,0.05,1,1)); plt.savefig(f'{OUT}/f3_grade_by_grade.png',dpi=140,bbox_inches='tight'); plt.close()
# F4 science
fig,axs=plt.subplots(1,2,figsize=(11,4),sharey=True)
draw(axs[0],'Science grade 4 (to 2022) / grade 5 (from 2024): % proficient',['croton','low_need','nys'],breaks=False,title='Elementary science (grade 4 to 2022, grade 5 from 2024)',ylim=(0,100),eras=[(2016,2023),(2024,2026)])
draw(axs[1],'Science grade 8 (combined w/ Regents): % proficient',['croton','low_need','nys'],breaks=False,title='Grade 8 science (incl. Regents takers)',ylim=(0,100),eras=[(2016,2023),(2024,2026)])
for ax in axs: ax.axvline(2023.5,color='#999',ls='--',lw=1)
legend(fig,['croton','low_need','nys']); fig.text(0.01,-0.08,'Dashed line: new science tests on new standards from 2024 (not comparable with earlier years). No 2020 tests; 2021 and 2023 science results not published for all groups.',fontsize=8,color='#666')
plt.tight_layout(rect=(0,0.05,1,1)); plt.savefig(f'{OUT}/f4_science.png',dpi=140,bbox_inches='tight'); plt.close()
# F5/F6 Regents
ex=['ELA','Global History','US History','Algebra I','Geometry','Algebra II','Biology / Living Environment','Earth Science','Chemistry']
for fn,kind,lab in [('f5_regents_pass','% scoring 65+ (all takers incl. grade 8)','% scoring 65+'),('f6_regents_mastery','% at mastery (85+ math/ELA, top level)','% at mastery (top level)')]:
    fig,axs=plt.subplots(3,3,figsize=(12,10),sharey=True)
    for ax,e in zip(axs.flat,ex):
        cols=['croton','boces','low_need','nys'] if '65+' in kind else ['croton','low_need','nys']
        draw(ax,f'Regents {e}: {kind}',cols,breaks=False,title=f'{e} Regents: {lab}',ylim=(0,100))
        ax.set_xticks([2018,2020,2022,2024,2026]); ax.set_xlim(2017.5,2026.5)
    legend(fig,cols,y=0.0); fig.text(0.01,-0.02,('BOCES districts: 2022-2026 only. ' if 'boces' in cols else '')+'Annual results for all test takers (includes 8th graders and retakes). Several exams changed to new versions in 2024-2026: Algebra I 2024, Geometry 2025, Earth & Space Science and Life Science: Biology 2025, Algebra II, ELA and Global 2026. Most exams waived in 2020-21. Results with fewer than 20 Croton test takers are left out (e.g., Algebra II: 1-2 takers a year).',fontsize=8,color='#666',wrap=True)
    plt.tight_layout(rect=(0,0.04,1,1)); plt.savefig(f'{OUT}/{fn}.png',dpi=140,bbox_inches='tight'); plt.close()
# F7 Algebra adjustment
A=pd.read_csv('../../trend-adjusted/algebra-attempt/algebra_adjustment.csv')
fig,axs=plt.subplots(1,2,figsize=(11,4.2),sharey=True)
for ax,ref,nm in [(axs[0],'NYS','New York State'),(axs[1],'Low-need districts','low-need districts')]:
    for meas,lab,colr,ls in [('grade 8 test only','Grade 8, as reported','#f47230','-'),('grade 8 combined','Grade 8, Algebra I students counted','#f47230','--'),
                             ('3-8 grade tests (as reported)','Grades 3-8, as reported','#8a3b12','-'),('3-8 with Regents takers folded in','Grades 3-8, Algebra I students counted','#8a3b12','--')]:
        r=A[(A.measure==meas)&(A['Croton minus']==ref)].iloc[0]; yrs=[2022,2023,2024,2025,2026]
        ax.plot(yrs,[r[str(y)] for y in yrs],color=colr,ls=ls,lw=2,marker='o',ms=5,label=lab)
    ax.axhline(0,color='#191919',lw=0.8); ax.set_title(f'Math: Croton minus {nm} (points)',loc='left',fontsize=10)
    ax.grid(axis='y',color='#e5e5e5'); [ax.spines[k].set_visible(False) for k in ['top','right']]; ax.set_xticks([2022,2023,2024,2025,2026])
h,l=axs[0].get_legend_handles_labels(); fig.legend(h,l,loc='lower center',ncol=2,frameon=False,fontsize=9,bbox_to_anchor=(0.5,-0.06))
fig.text(0.01,-0.13,'Croton 2023-24 "counted" values are estimates (NYSED hid 2-3 students for privacy; max error about 2.5 points in grade 8).',fontsize=8,color='#666')
plt.tight_layout(rect=(0,0.06,1,1)); plt.savefig(f'{OUT}/f7_algebra_adjustment.png',dpi=140,bbox_inches='tight'); plt.close()
# F8 high school & other outcomes
panels=[('4-year graduation rate (June), by class of','4-year graduation rate (%), by class of',['croton','low_need','nys'],(60,100)),
        ('% Regents diploma with Advanced Designation (4-yr cohort), by class of','Advanced Designation diplomas (% of class)',['croton','boces','low_need','nys'],(0,70)),
        ('% of graduates enrolled in college (fall after graduation), by report year','Graduates enrolled in college (%)',['croton','low_need','nys'],(40,100)),
        ('AP exams scored 3+ (%)','AP exams scored 3+ (%)',['croton','low_need','nys'],(0,100)),
        ('Chronic absenteeism, high school (%)','Chronic absenteeism, high school (%)',['croton','nys'],(0,50)),
        ('ELA grades 3-8: % not tested (opt-out)','Grades 3-8 ELA: % not tested (opt-outs)',['croton','low_need','nys'],(0,60))]
fig,axs=plt.subplots(2,3,figsize=(13,7.5))
for ax,(m,t,cols,yl) in zip(axs.flat,panels):
    draw(ax,m,cols,breaks=False,title=t,ylim=yl); ax.set_xticks([2016,2018,2020,2022,2024,2026])
legend(fig,['croton','boces','low_need','nys'],y=0.0); fig.text(0.01,-0.02,'Other BOCES districts: the 17 other Putnam/Northern Westchester BOCES districts, pooled (shown where data were pulled). Hollow 2021 points: optional-testing year. Advanced Designation needs extra Regents exams (e.g., Algebra II, a second science, a language).',fontsize=8,color='#666')
plt.tight_layout(rect=(0,0.04,1,1)); plt.savefig(f'{OUT}/f8_other_outcomes.png',dpi=140,bbox_inches='tight'); plt.close()
print('done')
