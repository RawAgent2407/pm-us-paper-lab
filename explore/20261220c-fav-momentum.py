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
def boot(v,n=3000):
    random.seed(1); b=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(n)); return round(b[int(.05*n)],3),round(b[int(.95*n)],3)
# first entry per game/side in 0.70-0.90 (live), momentum = mid change over prior 600s (>=0 rising / <0 falling)
rows=[]
for s,y in res.items():
    seen=set()
    v=bk[s]
    for i,(t,bid,ask) in enumerate(v):
        if t<meta.get(s,0): continue
        for side,p,mid_f in (('Y',ask,lambda b,a:(a+b)/2),('N',1-bid,lambda b,a:1-(a+b)/2)):
            if .7<=p<.9 and side not in seen:
                seen.add(side)
                j=i
                while j>0 and v[j][0]>t-600: j-=1
                if t-v[j][0]<300: continue
                m0=mid_f(v[j][2],v[j][1]); m1=mid_f(bid,ask)
                win=(y==1) if side=='Y' else (y==0); q=p+.01
                rows.append((t,s,m1-m0,(1.0 if win else 0)-q-fee(q)))
rows.sort()
print('n entries',len(rows),'games',len({r[1] for r in rows}))
def rep(name,sel):
    for lab,part in (('train',rows[:int(.6*len(rows))]),('test',rows[int(.6*len(rows)):])):
        x=[r[3] for r in part if sel(r)]
        if len(x)>3: print(name,lab,len(x),round(sum(x)/len(x),3),boot(x))
rep('all',lambda r:True)
rep('rising>=+0.01',lambda r:r[2]>=.01)
rep('flat',lambda r:abs(r[2])<.01)
rep('falling<=-0.01',lambda r:r[2]<=-.01)
