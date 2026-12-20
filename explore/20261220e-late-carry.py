import sys;sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
import load,collections,random
meta,ev=load.load()
bk=collections.defaultdict(list)
for t,k,s,a,b in ev:
    if k=='b' and s.startswith('aec'): bk[s].append((t,a,b))
fee=lambda p:0.0695*p*(1-p)
res={}
for s,v in bk.items():
    t,bid,ask=v[-1]
    if bid>=0.94 and ask>=0.95: res[s]=1
    elif ask<=0.06 and bid<=0.05: res[s]=0
def boot(v,n=3000):
    random.seed(1); b=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(n)); return round(b[int(.05*n)],3),round(b[int(.95*n)],3)
mk=sorted(res,key=lambda m:bk[m][0][0]); cut=set(mk[:int(len(mk)*.6)])
for lo,hi in ((.95,.97),(.97,.99),(.95,.99)):
  for slip in (0,.01):
    d={}
    for s,y in res.items():
        seen=set();r=[]
        for t,bid,ask in bk[s]:
            if t<meta.get(s,0): continue
            for side,p in (('Y',ask),('N',1-bid)):
                if lo<=p<hi and side not in seen:
                    seen.add(side);q=p+slip;win=(y==1) if side=='Y' else (y==0)
                    r.append((1.0 if win else 0)-q-fee(q))
        if r:d[s]=sum(r)/len(r)
    v=list(d.values());te=[x for s,x in d.items() if s not in cut]
    print(lo,hi,'slip',slip,'n',len(v),'mean',round(sum(v)/len(v),4),boot(v),'test n',len(te),round(sum(te)/max(1,len(te)),4),'lossgames',sum(1 for x in v if x<-.5))
