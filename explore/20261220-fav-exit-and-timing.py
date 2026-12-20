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
mk=sorted(res,key=lambda m:bk[m][0][0]); cut=set(mk[:int(len(mk)*.6)])
def boot(v,n=3000):
    random.seed(1); b=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(n)); return (round(b[int(.05*n)],3),round(b[int(.95*n)],3))
def entry(s,lo,hi,slip,minlive=True):
    st=meta.get(s,0); seen=set(); out=[]
    v=bk[s]
    for i,(t,bid,ask) in enumerate(v):
        for side,p in (('Y',ask),('N',1-bid)):
            if lo<=p<hi and side not in seen and (t>=st or not minlive):
                seen.add(side); out.append((i,side,p+slip,t))
    return out
def pay(s,side): y=res[s]; return 1.0 if ((y==1)==(side=='Y')) else 0.0
def sim(lo,hi,slip,stop=None,delay=0,tmax=None,tmin=None):
    d=collections.defaultdict(list)
    for s in res:
        v=bk[s]; st=meta.get(s,0)
        for i,side,q,t in entry(s,lo,hi,slip):
            # delay: require still in band after `delay` seconds
            if delay:
                j=i
                while j<len(v) and v[j][0]<t+delay: j+=1
                if j>=len(v): continue
                bid,ask=v[j][1],v[j][2]; p=ask if side=='Y' else 1-bid
                if not(lo<=p<hi+0.05): continue
                q=p+slip; i=j
            el=(v[i][0]-st)/3600.0
            if tmax is not None and el>tmax: continue
            if tmin is not None and el<tmin: continue
            r=None
            if stop is not None:
                for k in range(i+1,len(v)):
                    bid,ask=v[k][1],v[k][2]; sb=bid if side=='Y' else 1-ask  # sell price
                    if sb<=q-stop:
                        r=sb-q-fee(q)-fee(sb); break
            if r is None: r=pay(s,side)-q-fee(q)
            d[s].append(r)
    return d
def rep(lab,d):
    v=[sum(x)/len(x) for x in d.values()]; tr=[sum(x)/len(x) for s,x in d.items() if s in cut]; te=[sum(x)/len(x) for s,x in d.items() if s not in cut]
    if not v: print(lab,'none');return
    print(f'{lab:34s} n={len(v):3d} all {sum(v)/len(v):+.3f} {boot(v)} | train n={len(tr)} {sum(tr)/max(1,len(tr)):+.3f} | test n={len(te)} {sum(te)/max(1,len(te)):+.3f} {boot(te) if te else ""}')
print('resolved',len(res),'meta start known',sum(1 for s in res if s in meta))
for lo,hi in ((0.7,0.9),(0.8,0.9),(0.7,0.8)):
    print('=== band',lo,hi,'live, slip 1c')
    rep('hold',sim(lo,hi,.01))
    for st in (.10,.15,.20,.30): rep(f'stop {st}',sim(lo,hi,.01,stop=st))
    for dl in (60,300): rep(f'delay {dl}s',sim(lo,hi,.01,delay=dl))
    for a,b in ((None,0.5),(0.5,1.0),(1.0,1.5),(1.5,2.0),(2.0,None)): rep(f'elapsed h {a}-{b}',sim(lo,hi,.01,tmin=a,tmax=b))
