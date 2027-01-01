import sys,random,bisect,collections
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
from load import load
random.seed(1)
meta,ev=load()
book=collections.defaultdict(lambda:([],[],[]))
for t,k,s,a,b in ev:
    if k=='b':
        bb=book[s]; bb[0].append(t); bb[1].append(a); bb[2].append(b)
def ci(x):
    if len(x)<5: return None
    m=sum(x)/len(x); bs=sorted(sum(random.choices(x,k=len(x)))/len(x) for _ in range(500))
    return round(m,4),round(bs[25],4),round(bs[475],4),len(x)
for H in (60,300):
  for thr in (0.01,0.02):
    rows=[];last={}
    for t,k,s,p,q in ev:
        if k!='t' or s not in book: continue
        if s in last and t-last[s]<H: continue
        T,B,A=book[s]; i=bisect.bisect_right(T,t)-1
        if i<0 or t-T[i]>5: continue
        bid,ask=B[i],A[i]
        if ask<=bid or not(0.05<=p<=0.95): continue
        mid=(bid+ask)/2; dev=p-mid
        if abs(dev)<thr: continue
        j=bisect.bisect_right(T,t+H)-1
        if j<=i or T[j]<t+H-10: continue
        last[s]=t
        m1=(B[j]+A[j])/2; sg=1 if dev>0 else -1
        # continuation = sg*(m1-mid); taker fee+half spread cost
        cont=sg*(m1-mid)
        cost=(ask-bid)/2*2+0.0695*p*(1-p)*2
        rows.append((t,s,cont,cont-cost))
    rows.sort();c=int(len(rows)*.6)
    for nm,sl in(('train',rows[:c]),('test',rows[c:])):
        print(H,thr,nm,'cont',ci([r[2] for r in sl]),'net_taker',ci([r[3] for r in sl]),'mkts',len({r[1] for r in sl}))
