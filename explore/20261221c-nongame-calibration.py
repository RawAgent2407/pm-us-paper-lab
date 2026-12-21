import sys;sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
import load,collections,random
meta,ev=load.load()
bk=collections.defaultdict(list)
for t,k,s,a,b in ev:
    if k=='b': bk[s].append((t,a,b))
fee=lambda p:0.0695*p*(1-p)
res={}
for s,v in bk.items():
    t,bid,ask=v[-1]
    if bid>=0.94 and ask>=0.95: res[s]=1
    elif ask<=0.06 and bid<=0.05: res[s]=0
typ=lambda s:s.split('-')[0]
print(collections.Counter((typ(s),'res' if s in res else 'unres') for s in bk))
def boot(v,n=3000):
    random.seed(1); b=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(n)); return round(b[int(.05*n)],3),round(b[int(.95*n)],3)
edges=[0.1,0.3,0.5,0.7,0.9]
def rows(types,live=None,slip=0.01):
    out=[]
    for s,y in res.items():
        if typ(s) not in types: continue
        st=meta.get(s,0); seen=set()
        for t,bid,ask in bk[s]:
            if live is not None and (t>=st)!=live: continue
            for side,p in (('Y',ask),('N',1-bid)):
                if p>=0.95 or p<0.1: continue
                i=max(j for j in range(len(edges)) if p>=edges[j])
                if (side,i) in seen: continue
                seen.add((side,i)); win=(y==1) if side=='Y' else (y==0); q=p+slip
                out.append((s,bk[s][0][0],i,(1.0 if win else 0)-q-fee(q),p))
    return out
for types in (['asc'],['tsc'],['aec'],['aqc','tec','apdc','ptc'],None):
    ty=types or sorted(set(typ(s) for s in res))
    for live in (True,False):
        r=rows(ty,live)
        if not r: continue
        ms=sorted(set(x[0] for x in r),key=lambda m:bk[m][0][0]); cut=set(ms[:int(len(ms)*.6)])
        for i in range(len(edges)):
            for lab,f in (('train',lambda x:x[0] in cut),('test',lambda x:x[0] not in cut)):
                d=collections.defaultdict(list)
                for x in r:
                    if x[2]==i and f(x): d[x[0]].append(x[3])
                v=[sum(a)/len(a) for a in d.values()]
                if len(v)>=5: print(ty[:4],'live' if live else 'pre',f'b{edges[i]}',lab,len(v),round(sum(v)/len(v),3),boot(v))
