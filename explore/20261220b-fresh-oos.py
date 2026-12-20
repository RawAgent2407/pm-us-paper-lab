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
CUT=1797727143-3*3600  # data after previous pass snapshot ~ 2026-12-19 21:40 (calibration used files up to 1797707016 + partial)
def boot(v,n=3000):
    random.seed(1); b=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(n)); return round(b[int(.05*n)],3),round(b[int(.95*n)],3)
def games(lo,hi,slip=0.01,live=True):
    out={}
    for s,y in res.items():
        seen=set();r=[]
        for t,bid,ask in bk[s]:
            if live and t<meta.get(s,0): continue
            for side,p in (('Y',ask),('N',1-bid)):
                if lo<=p<hi and side not in seen:
                    seen.add(side); win=(y==1) if side=='Y' else (y==0); q=p+slip
                    r.append((1.0 if win else 0)-q-fee(q))
        if r: out[s]=(bk[s][0][0],sum(r)/len(r),s.split('-')[1])
    return out
for lo,hi in((0.7,0.8),(0.8,0.9),(0.7,0.9),(0.9,0.95)):
    g=games(lo,hi); L=sorted(g.values())
    n=len(L); old=[x[1] for x in L[:n//2]]; new=[x[1] for x in L[n//2:]]
    print(lo,hi,'n',n,'older half',round(sum(old)/len(old),3),boot(old),'newer half',round(sum(new)/len(new),3),boot(new))
    # by sport
    sp=collections.defaultdict(list)
    for x in L: sp[x[2]].append(x[1])
    print('  ',{k:(len(v),round(sum(v)/len(v),3)) for k,v in sp.items()})
# last-N games chronologically for 0.7-0.9
g=sorted(games(0.7,0.9).values()); print('last 12 games 0.7-0.9',round(sum(x[1] for x in g[-12:])/12,3),boot([x[1] for x in g[-12:]]))
# loss concentration: games where fav lost
g2=games(0.7,0.9); print('losing games',sorted((round(v[1],2),k) for k,v in g2.items() if v[1]<-0.3))
# ex-CFB
x=[v[1] for v in g2.values() if v[2]!='cfb']; print('ex-CFB',len(x),round(sum(x)/len(x),3),boot(x))
