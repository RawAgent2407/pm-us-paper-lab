import sys,collections,bisect,random
sys.path.insert(0,'explore')
from load import load
meta,ev=load()
T1=ev[-1][0]
book=collections.defaultdict(list)
for t,k,s,a,b in ev:
    if k=='b': book[s].append((t,a,b))
def fee(p): return 0.0695*p*(1-p)
units=[]
for s,l in book.items():
    m=meta.get(s)
    if l[-1][0]>T1-1800: continue
    m=l[-1][0]
    lt,lb,la=l[-1]
    if lb>=0.97: won=1
    elif la<=0.03: won=0
    else: continue
    if lt<m-6*3600: pass
    units.append((s,m,won,l))
print('settled units',len(units))
def run(D,lo,hi,pref=None,H=None):
    out=[]
    for s,m,won,l in units:
        if pref and not s.startswith(pref): continue
        if not pref is None and False: pass
        t=m-D*3600
        ts=[x[0] for x in l]
        i=bisect.bisect_right(ts,t)-1
        if i<0  or False: continue
        _,b,a=l[i]
        if a-b>0.03 : continue
        if not(lo<=a<=hi): continue
        p=a+0.005
        pnl=(won-p)-fee(p)
        out.append((m,s,pnl))
    return out
def rep(o):
    if not o: return 'n=0'
    o.sort(); h=len(o)//2
    f=lambda x:(len(x),round(sum(y[2] for y in x),3),round(sum(y[2] for y in x)/max(1,len(x)),4))
    return 'all',f(o),'train',f(o[:h]),'test',f(o[h:])
for D in (6,24,72,168):
  for lo,hi in ((0.90,0.97),(0.95,0.985),(0.85,0.95),(0.97,0.99)):
    print(D,lo,hi,rep(run(D,lo,hi)))
