import json,sys
vid=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3])
d=json.load(open(f'/tmp/bd/tr/{vid}.json'))
for t,sp,tx in d['segs']:
    if a<=t<=b: print(f'[{t//3600}:{t%3600//60:02d}:{t%60:02d}] {sp}: {tx}\n')
