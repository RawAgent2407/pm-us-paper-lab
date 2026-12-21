import json,sys,subprocess
R=json.load(open(sys.argv[1])); fs=sorted(R); h=len(fs)//2; T=fs[h:]
a="pk0.85_0.7_0.85"
pm={}
for f in T:
    for m,v in R[f][a]['per'].items(): pm[(f,m)]=v
tot=sum(pm.values()); print("TEST units",len(pm),"pnl",round(tot,2),"wins",sum(v>0 for v in pm.values()),"losses",sum(v<0 for v in pm.values()))
print("worst market",sorted(pm.values())[:3],"best",sorted(pm.values())[-3:])
print("LOMO min (drop best market)",round(tot-max(pm.values()),2),"drop best 3",round(tot-sum(sorted(pm.values())[-3:]),2))
import collections
byf=collections.defaultdict(float)
for (f,m),v in pm.items(): byf[f]+=v
print("LOFO min",round(tot-max(byf.values()),2),"files",len(byf))
fa=[(f,R[f][a]['pnl']) for f in fs]; print("files positive/neg/zero",sum(p>0 for _,p in fa),sum(p<0 for _,p in fa),sum(p==0 for _,p in fa))
