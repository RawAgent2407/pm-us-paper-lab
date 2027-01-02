import sys,random,bisect,collections,datetime
sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
from load import load
random.seed(1)
meta,ev=load()
book=collections.defaultdict(lambda:([],[],[]))
for t,k,s,a,b in ev:
    if k=='b':
        bb=book[s]; bb[0].append(t); bb[1].append(a); bb[2].append(b)
rows=[]
for t,k,s,p,q in ev:
    if k!='t' or s not in book: continue
    T,B,A=book[s]; i=bisect.bisect_right(T,t)-1
    if i<0 or t-T[i]>5: continue
    bid,ask=B[i],A[i]
    if ask<=bid or not(0.05<=p<=0.95) or ask-bid<0.01-1e-9: continue
    if p<=bid+1e-9: side=1
    elif p>=ask-1e-9: side=-1
    else: continue
    j=bisect.bisect_right(T,t+300)-1
    if j<=i or T[j]<t+290: continue
    m1=(B[j]+A[j])/2
    parts=s.split('-'); pre=parts[0]; sport=parts[1] if len(parts)>1 else '?'
    live=t>=meta.get(s,1e18)
    rows.append((t,s,side*(m1-p),pre,sport,live,p,q))
rows.sort(); c=int(len(rows)*.6)
def ci(x):
    if len(x)<30: return None
    # cluster bootstrap by market
    g=collections.defaultdict(list)
    for s,v in x: g[s].append(v)
    ks=list(g); ms=[]
    for _ in range(300):
        tot=0;n=0
        for s in random.choices(ks,k=len(ks)): tot+=sum(g[s]);n+=len(g[s])
        ms.append(tot/n)
    ms.sort(); m=sum(v for s,v in x)/len(x)
    return f'{100*m:+.2f}c [{100*ms[15]:+.2f},{100*ms[285]:+.2f}] n{len(x)} mk{len(ks)}'
def rep(name,f):
    out=[]
    for lab,sl in (('tr',rows[:c]),('te',rows[c:])):
        out.append(lab+' '+str(ci([(r[1],r[2]) for r in sl if f(r)])))
    print(f'{name:22s}',' | '.join(out))
rep('all',lambda r:1)
for a,b in ((.05,.2),(.2,.35),(.35,.5),(.5,.65),(.65,.8),(.8,.95)): rep(f'price {a}-{b}',lambda r,a=a,b=b:a<=r[6]<b)
import statistics
qs=sorted(r[7] for r in rows); print('q quartiles',[qs[int(len(qs)*f)] for f in (.25,.5,.75,.9)])
qq=[qs[int(len(qs)*f)] for f in (.25,.5,.75,.9)]
rep('size<=q25',lambda r:r[7]<=qq[0]); rep('size q25-75',lambda r:qq[0]<r[7]<=qq[2]); rep('size q75-90',lambda r:qq[2]<r[7]<=qq[3]); rep('size>q90',lambda r:r[7]>qq[3])
rep('live price .35-.65',lambda r:r[5] and .35<=r[6]<.65); rep('pre price .35-.65',lambda r:(not r[5]) and .35<=r[6]<.65)
