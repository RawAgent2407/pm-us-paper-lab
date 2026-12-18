from load import *
import random, statistics
THETA,SLIP,STAKE=0.0695,0.005,5.0
meta,ev=load()
bk={}; last={}
bs=collections.defaultdict(list)
for e in ev:
    if e[1]=='b': bs[e[2]].append((e[0],e[3],e[4]))
t0,t1=ev[0][0],ev[-1][0]; cut=(t0+t1)/2
def fee(q,p): return THETA*q*p*(1-p)
def run(lo,hi,hold_h,mindays=14,cat_nongame=True,adv=0.0,sides=('Y','N')):
    out=[]
    for s,l in bs.items():
        if s.startswith('aec-') or s.startswith('asc-'): continue
        st=meta.get(s)
        if st and abs(st-l[0][0])<mindays*86400 and st>l[0][0]: continue   # near-dated: skip
        done=False
        for i,(t,b,a) in enumerate(l):
            if done: break
            for side,p in (('Y',a+SLIP+adv),('N',1-b+SLIP+adv)):
                if side in sides and lo<=p<=hi:
                    q=STAKE/p; cost=q*p+fee(q,p)
                    # exit: bid at t+hold (or last obs), taker fee
                    tx=t+hold_h*3600; j=i
                    while j+1<len(l) and l[j+1][0]<=tx: j+=1
                    if l[j][0]<tx-6*3600 and j==len(l)-1 and hold_h<9999: pass
                    _,bb,aa=l[j]; ex=(bb if side=='Y' else 1-aa)-SLIP-adv
                    val=q*ex-fee(q,ex)
                    out.append((t,s,round(val-cost,4))); done=True; break
    return out
def summ(o):
    n=len(o); x=sum(v for _,_,v in o); return n,round(x,2)
def boot(vals,B=2000):
    r=random.Random(1); m=[]
    for _ in range(B):
        m.append(sum(r.choice(vals) for _ in vals))
    m.sort(); return round(m[int(.05*B)],2),round(m[int(.95*B)],2)
for lo,hi in ((0.80,0.90),(0.88,0.97),(0.90,0.985),(0.03,0.12),(0.1,0.3)):
  for hold in (6,24,9999):
    o=run(lo,hi,hold); a=[x for x in o if x[0]<cut]; b=[x for x in o if x[0]>=cut]
    print(f'band {lo}-{hi} hold {hold}h ALL {summ(o)} TRAIN {summ(a)} TEST {summ(b)}')
