from load import *
import random
THETA,SLIP,STAKE=0.0695,0.005,5.0
meta,ev=load()
bs=collections.defaultdict(list)
for e in ev:
    if e[1]=='b': bs[e[2]].append((e[0],e[3],e[4]))
t0,t1=ev[0][0],ev[-1][0]; cut=(t0+t1)/2
def fee(q,p): return THETA*q*p*(1-p)
def at(l,t):
    j=None
    for i,x in enumerate(l):
        if x[0]<=t: j=i
        else: break
    return j
def run(H,X,spmax,adv=0.0,fav=True,exclude=None):
    out=[]
    for s,l in bs.items():
        if not s.startswith('aec-'): continue
        st=meta.get(s)
        if not st: continue
        # entry H hours before start, exit X hours after start (X=0: at start)
        te,tx=st-H*3600,st+X*3600
        if l[0][0]>te+1800 or l[-1][0]<tx-1800: continue
        i=at(l,te); j=at(l,tx)
        if i is None or j is None or te-l[i][0]>1800 or tx-l[j][0]>1800: continue
        _,b,a=l[i]
        if a-b>spmax or a<=0 or b<=0: continue
        side='Y' if (b+a)/2>=0.5 else 'N'
        if not fav: side='N' if side=='Y' else 'Y'
        p=(a if side=='Y' else 1-b)+SLIP+adv
        if p>=0.99: continue
        q=STAKE/p; cost=q*p+fee(q,p)
        _,bb,aa=l[j]; ex=(bb if side=='Y' else 1-aa)-SLIP-adv
        out.append((te,s,round(q*ex-fee(q,ex)-cost,4)))
    return out
def S(o): return len(o),round(sum(v for *_,v in o),2)
def boot(v,B=2000):
    r=random.Random(1);m=sorted(sum(r.choice(v) for _ in v) for _ in range(B)); return round(m[int(.05*B)],2),round(m[int(.95*B)],2)
n=0
for H in (1,3,6,12):
  for X in (0,0.5,1):
    for sp in (0.03,0.08):
      for fav in (True,False):
        o=run(H,X,sp,fav=fav); a=[x for x in o if x[0]<cut]; b=[x for x in o if x[0]>=cut]
        print(f'H{H}h X{X}h spread<={sp} {"fav" if fav else "dog"} ALL {S(o)} TRAIN {S(a)} TEST {S(b)}')
