import json, pandas as pd
c=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'croton_ap.json')))
# global % 5,4,3,2,1 from College Board score distributions pages
G={
'US History':{2024:[12.8,33.3,26.0,19.4,8.4],2025:[14.2,36.2,23.3,18.4,8.0],2026:[13.6,36.4,23.4,18.7,8.0]},
'World History':{2024:[11.9,32.3,19.6,27.4,8.8],2025:[13.9,33.4,17.0,26.5,9.2],2026:[13.6,36.1,16.0,26.0,8.2]},
'English Language':{2024:[9.8,21.4,23.5,28.8,16.6],2025:[13.4,28.0,32.8,16.1,9.7],2026:[14.7,27.1,32.6,15.7,9.9]},
'English Literature':{2024:[13.7,26.9,31.8,16.5,11.1],2025:[16.2,26.9,31.0,15.9,10.0],2026:[15.9,26.3,30.5,16.6,10.6]},
'Statistics':{2024:[17.5,21.8,22.5,15.9,22.3],2025:[17.0,21.4,21.9,15.9,23.7],2026:[18.0,23.0,22.2,15.9,20.8]},
'Calculus BC':{2024:[47.7,21.1,12.1,13.9,5.2],2025:[44.0,21.9,12.8,15.2,6.2],2026:[47.1,21.4,12.8,13.7,5.0]},
'Calculus AB':{2024:[21.4,27.8,15.3,22.7,12.9],2025:[20.3,28.9,15.0,22.8,13.0],2026:[21.2,28.6,16.0,22.7,11.5]},
'Biology':{2024:[16.8,23.1,28.4,21.7,10.0],2025:[18.9,24.1,27.4,21.0,8.6],2026:[15.4,25.2,30.5,20.7,8.1]},
'Chemistry':{2024:[17.9,27.4,30.3,16.9,7.5],2025:[17.9,28.6,31.4,15.9,6.2],2026:[16.7,30.4,29.7,17.0,6.1]},
'Computer Science A':{2024:[25.6,21.4,20.1,10.8,22.0],2025:[25.6,21.8,19.8,10.9,22.0],2026:[25.8,26.2,15.7,11.3,21.0]},
'Environmental Science':{2024:[9.2,27.5,17.4,25.8,20.1],2025:[12.6,27.8,28.8,15.0,15.8],2026:[14.3,29.5,26.7,14.4,15.1]},
'Physics 1':{2024:[10.2,17.9,19.2,26.1,26.6],2025:[19.8,24.7,22.9,13.4,19.2],2026:[20.5,24.8,24.0,13.8,16.9]},
'Physics C':{2024:[28.5,26.8,20.9,13.2,10.5],2025:[21.7,24.0,27.5,16.0,10.8],2026:[22.1,24.9,27.1,15.4,10.5]},
'2-D Art and Design':{2024:[11.2,28.8,42.8,14.0,3.2],2025:[11.9,29.3,41.8,13.7,3.3],2026:[11.9,29.8,42.7,12.7,2.9]},
'French':{2024:[14.5,24.9,32.9,21.7,6.0],2025:[14.0,25.0,34.5,20.2,6.3],2026:[15.6,23.5,32.9,21.8,6.1]},
'Spanish':{2024:[21.2,31.4,30.4,14.0,3.0],2025:[21.9,31.9,31.1,12.5,2.6],2026:[21.5,30.5,30.6,14.3,3.2]},
'Macroeconomics':{2024:[20.7,20.7,23.8,20.8,14.1],2025:[20.4,22.9,24.0,21.4,11.3],2026:[22.1,22.2,24.2,18.8,12.7]},
}
rows=[]
for s,g in G.items():
    for y,p in g.items():
        gm=sum((5-i)*x for i,x in enumerate(p))/sum(p); g3=sum(p[:3])
        d=c[s][str(y)]
        rows.append(dict(subject=s,year=y,n=d['n'],croton_mean=d['mean'],global_mean=round(gm,2),croton_3plus=d['p3'],global_3plus=round(g3,1)))
df=pd.DataFrame(rows); df['mean_gap']=(df.croton_mean-df.global_mean).round(2)
df.to_csv(__import__('os').path.join(__import__('os').path.dirname(__file__),'ap_vs_global.csv'),index=False)
print(df.pivot_table(index='subject',columns='year',values='mean_gap').to_string())
print(df.pivot_table(index='subject',columns='year',values='n').to_string())
for y in [2024,2025,2026]:
    x=df[df.year==y]; print(y,'above global mean:',(x.mean_gap>0).sum(),'of',len(x), ' weighted croton mean',round((x.croton_mean*x.n).sum()/x.n.sum(),2),'weighted global',round((x.global_mean*x.n).sum()/x.n.sum(),2))
# change 2024->2026 and 2024->2025
p=df.pivot_table(index='subject',columns='year',values=['croton_mean','global_mean'])
for a,b in [(2024,2025),(2025,2026),(2024,2026)]:
    print(f'\n{a}->{b} change (croton, global, net)')
    print(pd.DataFrame({'croton':p['croton_mean'][b]-p['croton_mean'][a],'global':p['global_mean'][b]-p['global_mean'][a]}).assign(net=lambda d:d.croton-d['global']).round(2).to_string())
