import re,sys,html,json,subprocess,os,time
rows=[l.rstrip('\n').split('|') for l in open('/tmp/bd/streams.txt')]
out=[]
for r in rows:
    vid,title=r[0],r[1]
    out.append((vid,title))
    if 'January 6, 2022' in title: break
seg_re=re.compile(r'<div id="t=(\d+)".*?text-transform:uppercase">(.*?)</span>(.*?)(?=<div id="t=|</main>|$)',re.S)
idx=[]
for vid,title in out:
    p=f'/tmp/bd/tr/{vid}.html'
    if not os.path.exists(p):
        code=subprocess.run(['curl','-sS','-m','60','-o',p,'-w','%{http_code}',f'https://croton.news/transcript/yt-{vid}'],capture_output=True,text=True).stdout
        time.sleep(0.5)
    else: code='cached'
    s=open(p,encoding='utf-8',errors='replace').read()
    segs=[(int(t),html.unescape(re.sub('<.*?>','',sp)).strip(),' '.join(html.unescape(re.sub('<.*?>',' ',''.join(re.findall(r'<p[^>]*>(.*?)</p>',tx,re.S)))).split())) for t,sp,tx in seg_re.findall(s)]
    m=re.search(r'<title>(.*?)</title>',s,re.S)
    json.dump({'id':vid,'yt_title':title,'page_title':html.unescape(m.group(1)).strip() if m else '','segs':segs},open(f'/tmp/bd/tr/{vid}.json','w'))
    idx.append((vid,title,code,len(segs)))
    print(vid,code,len(segs),title,flush=True)
