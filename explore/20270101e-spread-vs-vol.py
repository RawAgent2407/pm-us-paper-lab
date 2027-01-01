import sys,random,bisect,collections
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
from load import load
meta,ev=load()
bk={}; mids=collections.defaultdict(list)  # s -> [(t,mid)]
last={}
for t,k,s,a,b in ev:
    if k=='b':
        bid,ask=a,b
        if bid and ask and ask>bid: 
            last[s]=(t,bid,ask); mids[s].append((t,(bid+ask)/2))
fills=[]
last={}
idx={}
def mid_at(s,t):
    L=mids[s]; i=bisect.bisect_right(idx[s],t)-1
    return L[i][1] if i>=0 else None
for s in mids: idx[s]=[x[0] for x in mids[s]]
last={}
for t,k,s,a,b in ev:
    if k=='b':
        if a and b and b>a: last[s]=(t,a,b)
    elif s in last:
        lt,bid,ask=last[s]
        if t-lt>5: continue
        p=a
        if not(0.05<=p<=0.95): continue
        sp=ask-bid
        if sp<0.01: continue
        side=None
        if p<=bid+1e-9: side='B'
        elif p>=ask-1e-9: side='A'
        else: continue
        m1=mid_at(s,t+300)
        if m1 is None or t+300>idx[s][-1]: continue
        mv=[abs(mids[s][i][1]-mids[s][i-1][1]) for i in range(1,len(mids[s])) if t-600<=mids[s][i][0]<=t]
        rv=sum(mv) if mv else 0.0
        mk=(m1-p) if side=='B' else (p-m1)   # maker edge vs mid5m (excl. fee; maker fee 0)
        fills.append((t,s,side,sp,rv,mk))
fills.sort(); n=len(fills); cut=fills[int(n*.6)][0]
print('fills',n,'mkts',len({f[1] for f in fills}),'cut',cut)
def boot(x,B=400):
    by=collections.defaultdict(list)
    for f in x: by[f[1]].append(f[5])
    ks=list(by); 
    if len(ks)<3: return None
    r=[]
    for _ in range(B):
        tot=c=0
        for _ in ks:
            v=by[random.choice(ks)]; tot+=sum(v); c+=len(v)
        r.append(tot/c)
    r.sort(); return r[int(.05*B)],r[int(.95*B)]
def rep(name,fn):
    for nm,sub in (('train',[f for f in fills if f[0]<cut]),('test',[f for f in fills if f[0]>=cut])):
        x=[f for f in sub if fn(f)]
        if len(x)<30: print(name,nm,'n',len(x)); continue
        m=sum(f[5] for f in x)/len(x); ci=boot(x)
        print(f'{name:28s}{nm:6s} n{len(x):6d} mk{len({f[1] for f in x}):4d} mean {m*100:+.2f}c CI[{ci[0]*100:+.2f},{ci[1]*100:+.2f}]')
rep('all',lambda f:True)
for th in (0.5,1,1.5,2,3):
    rep(f'spread/rv10m>={th}',lambda f,th=th:f[4]>0 and f[3]/f[4]>=th)
    rep(f'spread/rv10m<{th}',lambda f,th=th:f[4]>0 and f[3]/f[4]<th)
rep('rv=0',lambda f:f[4]==0)
for lo,hi in ((0.01,.02),(.02,.03),(.03,.05),(.05,1)):
    rep(f'spread[{lo},{hi})',lambda f,lo=lo,hi=hi:lo<=f[3]<hi)
print('--- control: within spread bucket')
for lo,hi in ((0.01,.02),(.02,.03),(.03,1)):
    for th in (1,2):
        rep(f'sp[{lo},{hi}) ratio>={th}',lambda f,lo=lo,hi=hi,th=th:lo<=f[3]<hi and f[4]>0 and f[3]/f[4]>=th)
        rep(f'sp[{lo},{hi}) ratio<{th}',lambda f,lo=lo,hi=hi,th=th:lo<=f[3]<hi and f[4]>0 and f[3]/f[4]<th)
