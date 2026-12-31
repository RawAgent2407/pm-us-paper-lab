import sys,collections,bisect,random
sys.path.insert(0,'explore')
from load import load
meta,ev=load()
book=collections.defaultdict(list)
for t,k,s,a,b in ev:
    if k=='b': book[s].append((t,a,b))   # NOTE tuple order (t,ask?,bid?) check below
fee=lambda p:0.0695*p*(1-p)
def at(l,ts,t):
    i=bisect.bisect_right(ts,t)-1
    return l[i] if i>=0 else None
units=[]
for s,l in book.items():
    if not s.startswith('aec-'): continue
    g=meta.get(s)
    if not g: continue
    ts=[x[0] for x in l]
    units.append((s,g,l,ts))
print('aec units',len(units), 'sample',units[0][2][:2] if units else None)
def run(H,lo,hi,hold=0,side='buy'):
    out=[]
    for s,g,l,ts in units:
        e=at(l,ts,g-H*3600); x=at(l,ts,g+hold*3600)
        if not e or not x or ts[0]>g-H*3600 or ts[-1]<g+hold*3600: continue
        _,b1,a1=e
        _,b2,a2=x
        if a1-b1>0.03 or not lo<=a1<=hi: continue
        p=a1+0.005; q=b2-0.005
        out.append((g,s,q-p-fee(p)-fee(q)))
    return out
def rep(o):
    if not o: return 'n=0'
    o.sort();h=len(o)//2
    f=lambda x:(len(x),round(sum(y[2] for y in x),3),round(sum(y[2] for y in x)/max(1,len(x)),4))
    return f(o),'train',f(o[:h]),'test',f(o[h:])
for H in (1,3,6,12):
  for lo,hi in ((0.05,0.4),(0.4,0.6),(0.6,0.85),(0.85,0.99)):
    for hold in (0,):
        print(H,lo,hi,rep(run(H,lo,hi,hold)))
