import json, urllib.request, csv, sys
states="AL,AK,AZ,AR,CA,CO,CT,DE,DC,FL,GA,HI,ID,IL,IN,IA,KS,KY,LA,ME,MD,MA,MI,MN,MS,MO,MT,NE,NV,NH,NJ,NM,NY,NC,ND,OH,OK,OR,PA,RI,SC,SD,TN,TX,UT,VT,VA,WA,WV,WI,WY,NP"
subj={'mathematics':'MRPCM','reading':'RRPCM'}
rows=[]
for s,sc in subj.items():
  for g in (4,8):
    for st in ('MN:MN','ALC:AP'):
      url=f"https://www.nationsreportcard.gov/DataService/GetAdhocData.aspx?type=data&subject={s}&grade={g}&subscale={sc}&variable=TOTAL&jurisdiction={states}&stattype={st}&Year=2013,2015,2017,2019,2022,2024,2026"
      try:
        d=json.load(urllib.request.urlopen(url,timeout=60))
      except Exception as e:
        print('ERR',s,g,st,e,file=sys.stderr); continue
      for r in d['result']:
        rows.append(dict(subject=s,grade=g,stat=st,year=r['year'],jur=r['jurisdiction'],label=r['jurisLabel'],value=r['value']))
out=sys.argv[1]
with open(out,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print(len(rows))
