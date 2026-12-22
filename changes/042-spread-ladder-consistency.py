# 042: same-game spread-ladder monotonicity arb scan. needs /tmp/ser.pk from 037-scan.py (run from repo root with rec/ path edited)
import pickle,collections,re,bisect
meta,ser=pickle.load(open('/tmp/ser.pk','rb'))
g=collections.defaultdict(dict)
for k in ser:
    m=re.match(r'asc-(.+?-\d{4}-\d\d-\d\d)-(pos|neg)-(\d+)pt(\d)',k)
    if m: g[(m[1],m[2])][int(m[3])+int(m[4])/10]=k
for (game,sg),d in g.items():
    ls=sorted(d)
    for i in range(len(ls)):
      for j in range(i+1,len(ls)):
        lo,hi=ls[i],ls[j]
        easy,hard=(d[hi],d[lo]) if sg=='pos' else (d[lo],d[hi])
        E=ser[easy];H=ser[hard];ts=[x[0] for x in E];v=0;mx=0;n=0
        for t,hb,ha in H:
            k=bisect.bisect(ts,t)-1
            if k<0 or t-ts[k]>20: continue
            n+=1; gap=hb-E[k][2]
            if gap>0: v+=1;mx=max(mx,gap)
        if n: print(game,sg,lo,hi,n,v,round(mx,3))
