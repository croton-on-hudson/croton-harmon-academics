import json,glob,re,sys
sys.path=[p for p in sys.path if p]
exec(open('/tmp/scripts/kw.py').read().split('cnt=')[0])
skip={'-GtY1hmZU3s'}
for f in sorted(glob.glob('/tmp/bd/tr/*.json')):
    d=json.load(open(f))
    if d['id'] in skip: continue
    hits=[]
    for t,sp,tx in d['segs']:
        for m in kw.finditer(tx):
            a=max(0,m.start()-350);b=min(len(tx),m.end()+350)
            hits.append((t,sp,tx[a:b]))
    if not hits: continue
    print('\n#####',d['yt_title'],d['id'])
    last=None
    for t,sp,sn in hits:
        if last and last[0]==t and sn[:80] in last[1]: continue
        print(f'[{t//3600}:{t%3600//60:02d}:{t%60:02d}] {sp}: ...{sn}...')
        last=(t,sn)
