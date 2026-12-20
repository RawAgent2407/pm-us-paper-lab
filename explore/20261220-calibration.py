import sys;sys.path.insert(0,'/home/user/pm-us-paper-lab/databranch/explore')
import load,collections,random
meta,ev=load.load()
bk=collections.defaultdict(list)
for t,k,s,a,b in ev:
    if k=='b' and s.startswith('aec'): bk[s].append((t,a,b))   # a=bid,b=ask
fee=lambda p:0.0695*p*(1-p)
res={}
for s,v in bk.items():
    t,bid,ask=v[-1]
    if bid>=0.94 and ask>=0.95: res[s]=1
    elif ask<=0.06 and bid<=0.05: res[s]=0
print('aec mkts',len(bk),'resolved',len(res),'YES',sum(res.values()))
# first-passage entries: buy YES at ask when ask first in bucket; buy NO at 1-bid when 1-bid first in bucket (price<0.97 to skip decided)
edges=[0.5,0.6,0.7,0.8,0.9,0.95]
rows=[] # (market, t0, side, bucket, price, payoff)
for s,y in res.items():
    seen=set()
    for t,bid,ask in bk[s]:
        for side,p in (('Y',ask),('N',1-bid)):
            if p>=0.97 or p<0.5: continue
            for i in range(len(edges)-1):
                if edges[i]<=p<edges[i+1] and (side,i) not in seen:
                    seen.add((side,i)); win=(y==1) if side=='Y' else (y==0)
                    rows.append((s,bk[s][0][0],side,i,p,(1.0 if win else 0)-p-fee(p)))
rows.sort(key=lambda r:r[1]); 
mk=sorted(set(r[0] for r in rows),key=lambda m:bk[m][0][0]); cut=set(mk[:int(len(mk)*.6)])
def boot(v,n=3000):
    random.seed(1); b=sorted(sum(random.choice(v) for _ in v)/len(v) for _ in range(n)); return round(b[int(.05*n)],3),round(b[int(.95*n)],3)
for i in range(len(edges)-1):
    for lab,sel in (('train',lambda r:r[0] in cut),('test',lambda r:r[0] not in cut),('all',lambda r:True)):
        # cluster by game: average per market first
        d=collections.defaultdict(list)
        for r in rows:
            if r[3]==i and sel(r): d[r[0]].append(r[5])
        v=[sum(x)/len(x) for x in d.values()]
        if v: print(f'bucket {edges[i]}-{edges[i+1]} {lab:5s} units={len(v):3d} mean net/share={sum(v)/len(v):+.3f} CI90={boot(v)}')
print('--- audit')
unres=[s for s in bk if s not in res]
for s in unres: 
    v=bk[s]; print('UNRES',s,'n',len(v),'last',v[-1][1:],'max bid',max(x[1] for x in v),'min ask',min(x[2] for x in v))
c=collections.Counter()
for r in rows: c[(r[3],r[5]>0)]+=1
print('rows win/loss by bucket',sorted(c.items()))
print('--- live/pregame + slippage sensitivity, bucket 0.7-0.9 pooled (first-passage per market,side)')
def run(slip,filt,lo=0.7,hi=0.9):
    d=collections.defaultdict(list)
    for s,y in res.items():
        st=meta.get(s,0); seen=set()
        for t,bid,ask in bk[s]:
            for side,p in (('Y',ask),('N',1-bid)):
                if lo<=p<hi and side not in seen:
                    seen.add(side); live=t>=st
                    if not filt(live): continue
                    win=(y==1) if side=='Y' else (y==0); q=p+slip
                    d[s].append((1.0 if win else 0)-q-fee(q))
    v=[sum(x)/len(x) for x in d.values()]
    tr=[sum(x)/len(x) for s,x in d.items() if s in cut]; te=[sum(x)/len(x) for s,x in d.items() if s not in cut]
    return len(v),round(sum(v)/len(v),3),boot(v),'train',len(tr),round(sum(tr)/max(1,len(tr)),3),'test',len(te),round(sum(te)/max(1,len(te)),3),boot(te)
for lab,f in (('live',lambda l:l),('pregame',lambda l:not l),('both',lambda l:True)):
    for slip in (0,0.01,0.02): print(lab,slip,run(slip,f))
print('0.6-0.7 live +1c',run(0.01,lambda l:l,0.6,0.7))
print('0.9-0.95 live +1c',run(0.01,lambda l:l,0.9,0.95))
print('by sport 0.7-0.95 live')
sp=collections.defaultdict(list)
for s,y in res.items():
    seen=set()
    for t,bid,ask in bk[s]:
        for side,p in (('Y',ask),('N',1-bid)):
            if 0.7<=p<0.95 and side not in seen and t>=meta.get(s,0):
                seen.add(side); win=(y==1) if side=='Y' else (y==0); sp[s.split('-')[1]].append((1.0 if win else 0)-p-0.01-fee(p+.01))
for k,v in sp.items(): print(k,len(v),round(sum(v)/len(v),3))
