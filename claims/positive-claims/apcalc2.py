import json
# Fall 2026 deck: counts of scores 1..5 for 2024,2025,2026
D={
'US History':[[0,5,13,29,9],[0,1,6,19,6],[0,5,20,27,3]],
'World History':[[0,5,15,33,10],[0,13,13,38,6],[0,13,8,28,8]],
'English Language':[[2,8,16,13,12],[1,0,9,20,18],[0,2,18,32,13]],
'English Literature':[[5,4,9,13,9],[0,0,5,14,16],[1,5,8,15,8]],
'Statistics':[[0,2,3,2,3],[0,0,2,4,2],[0,0,2,3,1]],
'Calculus BC':[[0,0,1,1,8],[0,0,0,1,8],[0,0,1,1,8]],
'Calculus AB':[[0,0,0,3,9],[0,1,7,11,16],[0,0,3,6,11]],
'Biology':[[3,13,19,8,0],[1,16,21,13,8],[1,10,24,7,3]],
'Chemistry':[[1,5,10,4,5],[0,0,4,5,1],[0,5,11,7,4]],
'Computer Science A':[[0,0,1,1,0],[1,0,0,9,10],[0,1,0,2,2]],
'Environmental Science':[[6,16,10,10,6],[2,6,28,27,8],[3,5,14,13,4]],
'Physics 1':[[8,14,8,9,2],[0,4,9,9,8],[4,9,15,9,4]],
'Physics C':[[0,3,3,3,2],[0,0,4,5,0],[2,2,6,5,4]],
'2-D Art and Design':[[0,0,1,5,2],[0,0,0,7,3],[0,0,3,7,4]],
'3-D Art and Design':[[0,0,0,0,0],[0,0,0,1,0],[0,0,1,2,0]],
'French':[[0,3,5,0,1],[0,1,3,1,1],[0,3,1,1,0]],
'Spanish':[[0,5,14,4,1],[0,2,5,10,2],[1,3,6,1,1]],
'Macroeconomics':[[14,18,11,8,1],[8,23,19,17,0],[22,23,10,8,2]],
}
out={}
for k,v in D.items():
    out[k]={}
    for y,c in zip([2024,2025,2026],v):
        n=sum(c)
        out[k][y]=dict(n=n,mean=round(sum((i+1)*x for i,x in enumerate(c))/n,2) if n else None,p3=round(100*sum(c[2:])/n,1) if n else None)
    print(f"{k:24s}"+'  '.join(f"{y}: n={d['n']:3d} m={d['mean']} 3+={d['p3']}" for y,d in out[k].items()))
json.dump(out,open(__import__('os').path.join(__import__('os').path.dirname(__file__),'croton_ap.json'),'w'),indent=1)
