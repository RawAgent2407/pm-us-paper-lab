import sys,random,bisect,collections
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
from load import load
meta,ev=load()
book=collections.defaultdict(lambda:([],[],[]))  # t,bid,ask
for t,k,s,a,b in ev:
    if k=='b': 
        bb=book[s]; bb[0].append(t); bb[1].append(a); bb[2].append(b)
qs=sorted(e[4] for e in ev if e[1]=='t'); 
res=[]
for H in (30,120):
  for qpct in (0.9,0.97):
    qt=qs[int(len(qs)*qpct)]
    rows=[]; last={}
    for t,k,s,p,q in ev:
        if k!='t' or q<qt or s not in book: continue
        if s in last and t-last[s]<H: continue   # non-overlap per market
        T,B,A=book[s]; i=bisect.bisect_right(T,t)-1
        if i<0 or t-T[i]>5: continue
        bid,ask=B[i],A[i]
        if not(0.05<=p<=0.95) or ask<=bid: continue
        sign=1 if p>=(bid+ask)/2 else -1
        j=bisect.bisect_right(T,t+H)-1
        if j<=i or T[j]<t+H-10: continue
        last[s]=t
        # follow: buy at ask, exit at later bid (taker both) ; fade mirrored
        if sign>0: pnl_follow=B[j]-ask; 
        else: pnl_follow=(1-A[j])-(1-bid)  # sell at bid, cover at later ask
        fee=0.0695*p*(1-p)*2
        mid0=(bid+ask)/2; mid1=(B[j]+A[j])/2
        rows.append((t,s,sign*(mid1-mid0),pnl_follow-fee, -(pnl_follow)-fee))
    rows.sort(); n=len(rows); c=int(n*.6)
    def ci(x):
        if len(x)<5: return None
        m=sum(x)/len(x); bs=sorted(sum(random.choices(x,k=len(x)))/len(x) for _ in range(500))
        return round(m,4),round(bs[25],4),round(bs[475],4),len(x)
    for nm,sl in (('train',rows[:c]),('test',rows[c:])):
        print(H,qpct,qt,nm,'midmove',ci([r[2] for r in sl]),'follow_net',ci([r[3] for r in sl]),'mkts',len({r[1] for r in sl}))
