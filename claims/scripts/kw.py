import json,glob,re,collections
kw=re.compile(r'\b(regents?|ELA|state average|state assessment|state test|proficien\w*|percentile|AP (?:exam|score)|AP scores|graduation rate|NAEP|i-?Ready|test scores?|level (?:3|4|three|four)|mastery|passing rate|top (?:third|ten|10|five)|ranked|second (?:highest|in the region)|county average|national average|outperform\w*|achievement gap|chronic(?:ally)? absent\w*|SAT|college credit|dual enrollment|Honor Roll|niche|U\.?S\.? News|grades? 3.?8|3-8)\b',re.I)
cnt=collections.Counter()
for f in sorted(glob.glob('/tmp/bd/tr/*.json')):
    d=json.load(open(f))
    for t,sp,tx in d['segs']:
        n=len(kw.findall(tx))
        if n: cnt[(d['yt_title'][-25:],d['id'],sp)]+=n
for k,v in sorted(cnt.items(),key=lambda x:-x[1])[:80]: print(v,k)
